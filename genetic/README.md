# Genomic Cancer Prediction System

An end-to-end full-stack machine learning system that predicts cancer probability (Tumor / No Tumor) based on genetic mutation features extracted from VCF (Variant Call Format) data.

## Project Structure
- `backend/`: Flask API, Scikit-Learn Model (Random Forest), and Data Parsers
- `frontend/`: Glassmorphism-styled web UI with Chart.js visualization
- `data/`: Sample VCF file and generated training datasets

## Setup & Running Locally

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Real/Mock Training Data
If you do not have actual clinical VCF datasets, generate a robust mock dataset:
```bash
python backend/generate_mock_data.py
```

### 3. Train the Model
Extracts features and trains the Random Forest classifier:
```bash
python backend/train.py
```
This produces `backend/saved_model.pkl`.

### 4. Run the Backend API
Start the Flask server:
```bash
python backend/app.py
```
The API will listen on `http://127.0.0.1:5000/predict`.

### 5. Run the Frontend
You can open `frontend/index.html` directly in your browser, or start a static server:
```bash
python -m http.server 8000 --directory frontend
```
Navigate to `http://localhost:8000` to interact with the visual dashboard.

## Example API Request
You can test the prediction endpoint directly via `curl` or Postman:
```bash
curl -X POST -F "file=@data/sample.vcf" http://127.0.0.1:5000/predict
```

Example JSON Response:
```json
{
  "prediction": "Tumor",
  "confidence": 0.85,
  "features_extracted": {
    "mutation_count": 5,
    "avg_quality": 65.16,
    "variant_density": 0.05,
    "snp_count": 3,
    "ins_count": 1,
    "del_count": 1
  }
}
```
