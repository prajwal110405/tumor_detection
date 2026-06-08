document.addEventListener("DOMContentLoaded", () => {
    // Result elements
    const predictionText = document.getElementById('prediction-text');
    const confidenceText = document.getElementById('confidence-text');
    const mutationText = document.getElementById('mutation-text');
    const snpText = document.getElementById('snp-text');

    let chartInstance = null;
    let featureChartInstance = null;

    // Load data from session storage
    const storageData = sessionStorage.getItem('predictionData');
    if (!storageData) {
        // If no data, probably accessed directly. Redirect to home.
        window.location.href = 'index.html';
        return;
    }

    const data = JSON.parse(storageData);
    displayResults(data);

    function displayResults(data) {
        predictionText.textContent = data.prediction;
        confidenceText.textContent = `${(data.confidence * 100).toFixed(1)}%`;
        mutationText.textContent = data.features.mutation_count;
        snpText.textContent = data.features.snp_count;
        
        // Status styling
        if (data.prediction === "Tumor") {
            predictionText.className = "text-danger";
        } else {
            predictionText.className = "text-success";
        }

        renderChart(data.tumor_prob, data.normal_prob);
        renderFeatureChart(data.features);
    }

    function renderChart(probTumor, probNormal) {
        // --- 1. Probability Bar Chart ---
        const ctxBar = document.getElementById('probabilityChart').getContext('2d');
        if (chartInstance) chartInstance.destroy();

        chartInstance = new Chart(ctxBar, {
            type: 'bar',
            data: {
                labels: ['Normal', 'Tumor'],
                datasets: [{
                    label: 'Probability (%)',
                    data: [probNormal * 100, probTumor * 100],
                    backgroundColor: [
                        'rgba(96, 165, 250, 0.7)',  // Soft Blue
                        'rgba(248, 113, 113, 0.7)'  // Soft Red
                    ],
                    borderColor: [
                        '#60a5fa',  // 100% blue
                        '#f87171'   // 100% red 
                    ],
                    borderWidth: 1,
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: {
                    duration: 1200,
                    easing: 'easeOutQuart'
                },
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        callbacks: { label: (ctx) => `${ctx.raw.toFixed(1)}%` }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        grid: { color: 'rgba(0,0,0,0.05)' },
                        ticks: { color: '#475569', callback: (val) => val + '%' }
                    },
                    x: {
                        grid: { display: false },
                        ticks: { color: '#1e3a8a', font: { weight: 'bold' } }
                    }
                }
            }
        });
    }

    function renderFeatureChart(features) {
        // --- 2. Extracted Features Bar Chart ---
        const ctxFeat = document.getElementById('featureChart').getContext('2d');
        if (featureChartInstance) featureChartInstance.destroy();

        featureChartInstance = new Chart(ctxFeat, {
            type: 'bar',
            data: {
                labels: ['Mutation Count', 'SNP Count', 'Avg Quality'],
                datasets: [{
                    label: 'Extracted Values',
                    data: [features.mutation_count, features.snp_count, features.avg_quality],
                    backgroundColor: [
                        'rgba(167, 139, 250, 0.7)',
                        'rgba(167, 139, 250, 0.7)',
                        'rgba(167, 139, 250, 0.7)'
                    ],
                    borderColor: [
                        '#a78bfa',
                        '#a78bfa',
                        '#a78bfa'
                    ],
                    borderWidth: 1,
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: {
                    duration: 1200,
                    easing: 'easeOutQuart'
                },
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: { color: 'rgba(0,0,0,0.05)' },
                        ticks: { color: '#475569' }
                    },
                    x: {
                        grid: { display: false },
                        ticks: { color: '#1e3a8a', font: { weight: 'bold' } }
                    }
                }
            }
        });
    }
});
