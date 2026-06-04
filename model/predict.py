import pickle
import pandas as pd
from pathlib import Path   
# 2. Setup your paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / 'predict_model.pkl'

# 3. Load the model safely now that scikit-learn is patched
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"  

# get class labels from the model if available
class_labels = model.classes_.tolist()  #if hasattr(model, 'classes_') else None

def predict_output(user_input: dict):
    input_df = pd.DataFrame([user_input])
    output = model.predict(input_df)[0]

    # get predicted class label if class labels are available
    probability = model.predict_proba(input_df)[0] 
    confidence = max(probability)  # confidence score for the predicted class
    # create a response dictionary
    class_probs = dict(zip(class_labels, map(lambda x: round(x, 4), probability))) 

    return {
        'predicted_category': output,
        'confidence': round(confidence, 4),
        'class_probabilities': class_probs
    }
