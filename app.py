from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
import pickle
import pandas as pd
from pathlib import Path



    
# 2. Setup your paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / 'model' / 'predict_model.pkl'

# 3. Load the model safely now that scikit-learn is patched
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"  

app = FastAPI()

@app.get('/')
def read_root():    
    return {"message": "Welcome to the Insurance Premium Predictor API. Use the /predict endpoint to get predictions."}

@app.get('/health')
def health_check():
    return {
        "status": "healthy",
        "model_version": MODEL_VERSION,
        "model_status": "loaded successfully" if model is not None else "not loaded",
    }

@app.post('/predict')
def predict_premium(data: UserInput):
    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])

    prediction = model.predict(input_df)[0]
    
    # Safe conversion of numpy data types to Python standard data types
    if hasattr(prediction, "item"):
        prediction = prediction.item()

    return JSONResponse(status_code=200, content={'predicted_category': prediction})
