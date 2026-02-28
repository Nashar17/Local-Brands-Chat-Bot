from fastapi import FastAPI
from pydantic import BaseModel

from src.services.recommendation_service import RecommendationService


# ---------------- FastAPI App ----------------
app = FastAPI(title="GoNative AI Recommendation API")


# ---------------- Request Model ----------------
class QueryRequest(BaseModel):
    query: str


# ---------------- Service Instance ----------------
recommendation_service = RecommendationService()


# ---------------- API Endpoint ----------------
@app.post("/recommend")
def recommend(request: QueryRequest):
    return recommendation_service.recommend(request.query)
