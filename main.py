import sys
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
import transformers.utils.import_utils
from huggingface_hub import HfApi, login

if not hasattr(torch, "float8_e8m0fnu"):
    setattr(torch, "float8_e8m0fnu", torch.float32)
transformers.utils.import_utils.check_torch_load_is_safe = lambda: None

app = FastAPI(
    title="Inference API Engine",
    description="High-performance embedding categorization backend utilizing local hardware acceleration."
)
import numpy as np
import joblib
from sentence_transformers import SentenceTransformer



embedding_model = None
classifier_model = None
MODEL_ARTIFACTS_DIR = "./models"

@app.on_event("startup")
def load_and_pin_local_models():
    global embedding_model, classifier_model
    
    local_transformer_path = os.path.join(MODEL_ARTIFACTS_DIR, "roberta_encoder")
    local_classifier_path = os.path.join(MODEL_ARTIFACTS_DIR, "best_model.joblib")
    
    if not os.path.exists(local_transformer_path) or not os.path.exists(local_classifier_path):
        raise RuntimeError(
            f"CRITICAL ERROR: Model components missing from '{MODEL_ARTIFACTS_DIR}'. "
            "Please run your notebook export cell to generate your model files first!"
        )
        
    embedding_model = SentenceTransformer(local_transformer_path)
    embedding_model.max_seq_length = 512
    
    if torch.cuda.is_available():
        embedding_model = embedding_model.to('cuda')
    classifier_model = joblib.load(local_classifier_path)

class PredictionRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    text: str
    prediction: str
    confidence_score: float
    
@app.post("/predict", response_model=PredictionResponse)
async def execute_inference(payload: PredictionRequest):
    if not payload.text or not payload.text.strip():
        raise HTTPException(status_code=400, detail="Input query string parameter cannot be empty.")
        
    try:
        with torch.no_grad():
            embeddings = embedding_model.encode([payload.text], batch_size=1, show_progress_bar=False)
            predicted_class_idx = classifier_model.predict(embeddings)[0]
            
            probabilities = classifier_model.predict_proba(embeddings)[0]
            max_confidence = float(np.max(probabilities))
            
            class_mapping = {0: "Negative", 1: "Positive"}
        prediction_label = class_mapping.get(int(predicted_class_idx), f"Class_{predicted_class_idx}")
        
        return PredictionResponse(
            text=payload.text,
            prediction=prediction_label,
            confidence_score=max_confidence
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference Engine Internal Exception: {str(e)}")
    
@app.get("/health")
def verify_system_health():
    return {
        "status": "operational",
        "cuda_active": torch.cuda.is_available(),
        "python_runtime": sys.version.split()[0]
    }
    
login()

api = HfApi()

api.upload_folder(
    folder_path="models/roberta_encoder",
    repo_id="rinmdfa/anime-comments-sentiment-predictor",
    repo_type="model"
)
print("Upload complete!")