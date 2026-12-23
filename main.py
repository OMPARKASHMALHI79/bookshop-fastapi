from fastapi import FastAPI, Depends, HTTPException  # pyright: ignore[reportMissingImports]
from sqlalchemy.orm import Session

import models
from database import engine, get_db
from schemas import BookCreate, BookResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bookshop API",
    description="Bookshop CRUD application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to Bookshop API"}


# CREATE BOOK
@app.post("/books/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = models.Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


# GET ALL BOOKS
@app.get("/books/", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return db.query(models.Book).all()


# GET ONE BOOK
@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


# UPDATE BOOK
@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    data: BookCreate,
    db: Session = Depends(get_db)
):
    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    for key, value in data.model_dump().items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)
    return book


# DELETE BOOK
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(book)
    db.commit()

    return {"message": "Book deleted successfully"}