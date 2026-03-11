from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI(title="Brompton Deal Hunter API", version="1.0.0")

class ListingPayload(BaseModel):
    platform: str
    platform_id: str
    url: str
    title: str
    raw_price: float
    images: list[str]

@app.post("/api/v1/analyze")
async def analyze_listing(payload: ListingPayload, background_tasks: BackgroundTasks):
    task_id = str(uuid.uuid4())
    # TODO: ここで Celery ワーカーやパイプラインマネージャーにタスクを渡す
    # background_tasks.add_task(run_pipeline, task_id, payload.dict())
    return {"message": "Analysis queued", "task_id": task_id}

@app.get("/api/v1/listings")
async def get_listings(model: str = None, min_buy_score: int = 80):
    # TODO: DBからフィルタリングして結果を返すロジック
    return {"message": "Listings fetched successfully"}
