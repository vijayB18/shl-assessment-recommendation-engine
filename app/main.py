from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import logging
from app.recommender import RecommendationEngine

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="SHL Assessment Recommendation Engine",
    version="1.0.0"
)


class RecommendationRequest(BaseModel):
    job_role: str
    skills: List[str]
    industry: str
    experience_level: str


@app.get("/")
def root():
    return {
        "message": "SHL Assessment Recommendation Engine is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/recommend")
def recommend(req: RecommendationRequest):

    engine = RecommendationEngine("data/product_catalogue.csv")

    results = engine.recommend(
        req.job_role,
        req.skills,
        req.industry,
        req.experience_level
    )

    return {"recommendations": results}