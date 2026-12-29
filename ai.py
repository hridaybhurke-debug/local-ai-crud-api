
import requests
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

import models
from database import get_db

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

class AIRequest(BaseModel):
    question: str

@router.post("/ask")
def ask_ai(
    request: AIRequest,
    db: Session = Depends(get_db)
):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:3b",
                "prompt": request.question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        result = response.json()

        answer = result["response"]

        history = models.AIHistory(
            question=request.question,
            answer=answer
        )

        db.add(history)
        db.commit()
        db.refresh(history)

        return {
            "id": history.id,
            "question": history.question,
            "answer": history.answer,
            "created_at": history.created_at
        }

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail=f"Could not connect to Ollama: {str(error)}"
        )

@router.get("/history")
def get_ai_history(db: Session = Depends(get_db)):
    history = db.query(models.AIHistory).order_by(
        models.AIHistory.id.desc()
    ).all()

    return history

@router.delete("/history/{history_id}")
def delete_ai_history(
    history_id: int,
    db: Session = Depends(get_db)
):
    history = db.query(models.AIHistory).filter(
        models.AIHistory.id == history_id
    ).first()

    if history is None:
        raise HTTPException(
            status_code=404,
            detail="AI history not found"
        )

    db.delete(history)
    db.commit()

    return {
        "message": "AI history deleted successfully"
    }

class AIHistoryUpdate(BaseModel):
    question: str
    answer: str


@router.put("/history/{history_id}")
def update_ai_history(
    history_id: int,
    updated_data: AIHistoryUpdate,
    db: Session = Depends(get_db)
):
    history = db.query(models.AIHistory).filter(
        models.AIHistory.id == history_id
    ).first()

    if history is None:
        raise HTTPException(
            status_code=404,
            detail="AI history not found"
        )

    history.question = updated_data.question
    history.answer = updated_data.answer

    db.commit()
    db.refresh(history)

    return {
        "message": "AI history updated successfully",
        "id": history.id,
        "question": history.question,
        "answer": history.answer,
        "created_at": history.created_at
    }
