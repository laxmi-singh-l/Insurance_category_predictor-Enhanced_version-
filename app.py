from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output , MODEL_VERSION, model
from schema.user_input import UserInput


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

        return JSONResponse(status_code=200, content={'predicted_category': prediction})
    except Exception as e:

        return JSONResponse(status_code=500, content={'error': str(e)})
    
# # Safe conversion of numpy data types to Python standard data types
#     if hasattr(prediction, "item"):
#         prediction = prediction.item()

#     return JSONResponse(status_code=200, content={'predicted_category': prediction})
