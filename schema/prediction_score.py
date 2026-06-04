from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(..., 
                                    description="The predicted insurance premium category", 
                                    example="High Premium"
                                    )
    confidence: float = Field(..., 
                            description="Confidence score for the predicted category, between 0 and 1",
                            example=0.95)
    class_probabilities: Dict[str, float] = Field(..., 
                            description="A dictionary containing the probabilities for each insurance premium category",
                            example={"Low": 0.1, "Medium": 0.6, "High": 0.3})
