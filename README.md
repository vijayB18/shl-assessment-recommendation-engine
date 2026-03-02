# SHL Assessment Recommendation Engine

## Overview

This project implements a content-based Assessment Recommendation Engine.

The system recommends relevant SHL-style assessments based on:

- Job Role
- Skills
- Industry
- Experience Level

The engine uses a deterministic weighted scoring model to ensure explainability and consistent ranking.

---

## API Endpoints

### GET /
Service status endpoint.

### GET /health
Returns:
{
  "status": "ok"
}

### POST /recommend

Example Request:
{
  "job_role": "Data Scientist",
  "skills": ["Python", "Machine Learning"],
  "industry": "Technology",
  "experience_level": "Mid"
}

Returns ranked assessment recommendations.

---

## Run Locally

1. Create virtual environment
2. Install dependencies:
   pip install -r requirements.txt
3. Start server:
   uvicorn app.main:app --reload
4. Open:
   http://127.0.0.1:8000/docs

---

## Run Tests

pytest

---

## Docker

Build:
docker build -t shl-recommendation-engine .

Run:
docker run -p 8000:8000 shl-recommendation-engine

---

## Design Approach

- Rule-based weighted scoring
- Deterministic ranking
- Clean API design
- Fully unit-tested
- Dockerized for portability

---

## Author
Vijay