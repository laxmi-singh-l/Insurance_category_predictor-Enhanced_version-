from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output , MODEL_VERSION, model
from schema.user_input import UserInput
from schema.prediction_score import PredictionResponse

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

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):
    user_input ={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    try:
        prediction = predict_output(user_input)

        return PredictionResponse(
            predicted_category=prediction['predicted_category'],
            confidence=prediction['confidence'],
            class_probabilities=prediction['class_probabilities']
        )
    except Exception as e:

        return JSONResponse(status_code=500, content={'error': str(e)})
    
