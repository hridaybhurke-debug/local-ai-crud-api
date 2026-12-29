
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


# CREATE a note
@router.post("/", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    new_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# READ all notes
@router.get("/", response_model=list[schemas.NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


# READ one note
@router.get("/{note_id}", response_model=schemas.NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# UPDATE a note
@router.put("/{note_id}", response_model=schemas.NoteResponse)
def update_note(
    note_id: int,
    updated_data: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    note.title = updated_data.title
    note.content = updated_data.content

    db.commit()
    db.refresh(note)

    return note


# DELETE a note
@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully"
    }
