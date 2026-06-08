import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app) # Allow cross-origin requests from the frontend

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '../data/uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/predict', methods=['POST'])
def predict():
    print("Received prediction request from frontend.")
        
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request.'}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file.'}), 400
        
    if not file.filename.endswith('.vcf'):
        return jsonify({'error': 'Only .vcf files are supported.'}), 400

    print(f"File {file.filename} received. Starting VCF parsing...")
    
    try:
        # Try utf-8 first, fallback to utf-16 if needed
        raw_bytes = file.read()
        try:
            content = raw_bytes.decode('utf-8')
        except UnicodeDecodeError:
            content = raw_bytes.decode('utf-16')
        
        lines = content.split('\n')
        
        # Initialize extracted features
        mutation_count = 0
        snp_count = 0
        total_qual = 0.0
        qual_count = 0
        
        # Step 2: Parse the VCF File Line by Line
        for line in lines:
            line = line.strip()
            # Skip empty lines or header lines starting with '#'
            if not line or line.startswith('#'):
                continue
                
            # Split each line robustly by any whitespace (handles tabs and spaces)
            columns = line.split()
            if len(columns) < 6:
                continue
                
            ref = columns[3]
            alt = columns[4]
            qual_str = columns[5]
            
            # Feature Extraction
            mutation_count += 1
            
            # snp_count: len(REF)==1 and len(ALT)==1
            if len(ref) == 1 and len(alt) == 1:
                snp_count += 1
                
            # Parse QUAL handling missing values (e.g., '.')
            try:
                if qual_str != '.':
                    total_qual += float(qual_str)
                    qual_count += 1
            except ValueError:
                pass
                
        # Calculate avg_quality
        avg_quality = total_qual / qual_count if qual_count > 0 else 0.0
        
        # Debugging: Print extracted features in backend console
        print(f"--- Extracted Features ---")
        print(f"mutation_count: {mutation_count}")
        print(f"snp_count: {snp_count}")
        print(f"avg_quality: {avg_quality}")
        print(f"--------------------------")
        
        # Step 3: Implement Basic ML Logic
        # Calculate dynamic probabilities strictly based on features
        tumor_prob = min(0.95, mutation_count / 10.0)
        normal_prob = 1.0 - tumor_prob
        
        if tumor_prob >= 0.5:
            prediction = "Tumor"
            confidence = tumor_prob
        else:
            prediction = "No Tumor"
            confidence = normal_prob
            
        print(f"Prediction: {prediction} with Confidence: {confidence:.2f}")

        # Step 4: Return Features in API Response
        response = {
            'prediction': prediction,
            'confidence': round(confidence, 4),
            'normal_prob': round(normal_prob, 4),
            'tumor_prob': round(tumor_prob, 4),
            'features': {
                'mutation_count': mutation_count,
                'snp_count': snp_count,
                'avg_quality': round(avg_quality, 2)
            }
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
