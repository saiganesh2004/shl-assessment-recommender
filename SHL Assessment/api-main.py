from fastapi import FastAPI
from pydantic import BaseModel
from recommender.engine import recommend
from recommender.balance import balance_results

app = FastAPI()

class Query(BaseModel):
    query: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/recommend")
def recommend_api(q: Query):
    results = recommend(q.query)
    results = balance_results(results)

    return {
        "recommended_assessments": [
            {
                "name": r["name"],
                "url": r["url"],
                "description": r["description"],
                "test_type": [r["test_type"]],
                "adaptive_support": "No",
                "remote_support": "Yes",
                "duration": 60
            } for r in results
        ]
    }
