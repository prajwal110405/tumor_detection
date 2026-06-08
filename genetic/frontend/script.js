document.addEventListener("DOMContentLoaded", () => {
    const dropArea = document.getElementById('drop-area');
    const fileInput = document.getElementById('vcf-file');
    const fileInfo = document.getElementById('file-info');
    const fileNameDisplay = document.getElementById('file-name');
    const btnRemove = document.getElementById('btn-remove');
    const btnPredict = document.getElementById('btn-predict');
    const btnText = document.querySelector('.btn-text');
    const spinner = document.getElementById('spinner');
    const errorBox = document.getElementById('error-box');

    let currentFile = null;

    // --- Drag and Drop Handlers ---
    dropArea.addEventListener('click', () => fileInput.click());
    dropArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropArea.classList.add('dragover');
    });
    dropArea.addEventListener('dragleave', () => dropArea.classList.remove('dragover'));
    dropArea.addEventListener('drop', (e) => {
        e.preventDefault();
        dropArea.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            handleFileSelect(e.dataTransfer.files[0]);
        }
    });
    fileInput.addEventListener('change', () => {
        if (fileInput.files.length) {
            handleFileSelect(fileInput.files[0]);
        }
    });

    function handleFileSelect(file) {
        // Validation check
        if (!file.name.toLowerCase().endsWith('.vcf')) {
            showError("Please upload a valid VCF file");
            currentFile = null;
            btnPredict.disabled = true;
            return;
        }
        hideError();
        currentFile = file;
        fileNameDisplay.textContent = file.name;
        dropArea.style.display = 'none';
        fileInfo.style.display = 'flex';
        btnPredict.disabled = false;
        console.log("File loaded:", file.name);
    }

    btnRemove.addEventListener('click', () => {
        currentFile = null;
        fileInput.value = '';
        dropArea.style.display = 'block';
        fileInfo.style.display = 'none';
        btnPredict.disabled = true;
        hideError();
    });

    // --- API Request ---
    btnPredict.addEventListener('click', async () => {
        if (!currentFile) {
            showError("Please upload a VCF file first.");
            return;
        }
        if (!currentFile.name.toLowerCase().endsWith('.vcf')) {
            showError("Please upload a valid VCF file");
            return;
        }

        // Prevent multiple clicks
        btnPredict.disabled = true;
        btnText.style.display = 'none';
        spinner.style.display = 'block';
        hideError();

        const formData = new FormData();
        formData.append('file', currentFile);

        // Define a fallback function for timeout or network errors
        const useMockFallback = () => {
            console.log("Using fallback mock data...");
            // Simulated delay before fallback kicks in
            setTimeout(() => {
                const mockData = {
                    prediction: "Tumor",
                    confidence: 0.78,
                    tumor_prob: 0.78,
                    normal_prob: 0.22,
                    features: {
                        mutation_count: 12,
                        snp_count: 8,
                        avg_quality: 50
                    }
                };
                sessionStorage.setItem('predictionData', JSON.stringify(mockData));
                window.location.href = 'results.html';
            }, 2000);
        };

        // Timeout controller
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 12000); // 12 seconds max

        try {
            console.log("Sending VCF file payload:", currentFile.name);
            const response = await fetch('http://127.0.0.1:5000/predict', {
                method: 'POST',
                body: formData,
                signal: controller.signal
            });

            clearTimeout(timeoutId);

            console.log(`Backend responded with status: ${response.status}`);
            
            if (!response.ok) {
                const errData = await response.json().catch(() => ({}));
                throw new Error(errData.error || 'Server responded with an error.');
            }

            const data = await response.json();
            console.log("Parsed successful backend response:", data);

            // Save data to sessionStorage and redirect to results page
            sessionStorage.setItem('predictionData', JSON.stringify(data));
            window.location.href = 'results.html';

        } catch (error) {
            clearTimeout(timeoutId);
            console.error("Fetch API or JSON parsing error:", error);

            if (error.name === 'AbortError') {
                showError("Server not responding (Timeout). Proceeding to fallback.");
                useMockFallback();
            } else if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
                showError("Backend not connected. Proceeding to fallback demo.");
                useMockFallback();
            } else {
                showError(`Prediction failed: ${error.message}. Try again.`);
                resetButton();
            }
        }
    });

    function resetButton() {
        btnPredict.disabled = false;
        btnText.style.display = 'block';
        spinner.style.display = 'none';
    }

    function showError(msg) {
        errorBox.textContent = msg;
        errorBox.style.display = 'block';
    }
    function hideError() {
        errorBox.style.display = 'none';
    }
});
