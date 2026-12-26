import traceback
import joblib
import pandas as pd
from flask import Flask, request, jsonify

# Initialize the Flask application framework - Explicitly named 'app'
app = Flask(__name__)

# Load the verified, end-to-end champion pipeline (Preprocessor + Tuned Random Forest)
try:
    model = joblib.load('superkart_model.joblib')
    print("Production Champion Pipeline successfully loaded into API memory.")
except Exception as e:
    print(f"❌ Critical Error loading serialization artifact: {e}")

@app.route('/', methods=['GET'])
def home():
    """
    Health check gateway to verify container server status.
    """
    return jsonify({
        "status": "online",
        "message": "SuperKart Sales Prediction Production API is operational."
    })

@app.route('/v1/predict', methods=['POST'])
def predict():
    """
    Inference endpoint. Ingests raw JSON features, maps them to a structured DataFrame,
    and returns the optimized point-of-sale revenue forecast.
    """
    try:
        # Parse incoming JSON payload from request client
        data = request.get_json()
        
        # Convert JSON structure directly into a Pandas DataFrame
        df_input = pd.DataFrame([data])
        
        # Generate prediction via the self-contained pipeline object
        prediction = model.predict(df_input)
        
        # Return inference output mapped cleanly to a standard float format
        return jsonify({
            'status': 'success',
            'predicted_sales': float(prediction[0])
        })
        
    except Exception as e:
        # Trace and surface runtime errors safely without crashing the server thread
        return jsonify({
            'status': 'error',
            'error': str(e), 
            'trace': traceback.format_exc()
        }), 500

if __name__ == '__main__':
    # Run on 0.0.0.0 to enable internal Docker network binding
    # Bound to Port 7860 as strictly mandated by Hugging Face Spaces
    app.run(host='0.0.0.0', port=7860)
