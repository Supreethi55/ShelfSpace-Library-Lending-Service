
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from store import BookRepository, LoanRepository
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError
)

app = FastAPI(title="ShelfSpace Library API")

# Create repositories and service
book_repository = BookRepository()
loan_repository = LoanRepository()

library_service = LibraryService(
    book_repository,
    loan_repository
)


# Request model for checkout
class CheckoutRequest(BaseModel):
    isbn: str
    borrower_name: str


# Seed sample books
def seed_books():
    books = [
        ("Python Basics", "John Smith", "ISBN001"),
        ("Advanced Python", "David Miller", "ISBN002"),
        ("Python Programming", "John Smith", "ISBN003"),
        ("Java Basics", "James Wilson", "ISBN004"),
        ("Advanced Java", "Robert Brown", "ISBN005"),
        ("Java Programming", "James Wilson", "ISBN006"),
        ("Data Structures", "Mark Allen", "ISBN007"),
        ("Algorithms", "Thomas Cormen", "ISBN008"),
        ("Database Systems", "Raghu Ramakrishnan", "ISBN009"),
        ("SQL Fundamentals", "John Smith", "ISBN010"),
        ("Web Development", "David Miller", "ISBN011"),
        ("HTML and CSS", "Jon Duckett", "ISBN012"),
        ("Machine Learning", "Tom Mitchell", "ISBN013"),
        ("Artificial Intelligence", "Stuart Russell", "ISBN014"),
        ("Computer Networks", "Andrew Tanenbaum", "ISBN015"),
        ("Operating Systems", "Abraham Silberschatz", "ISBN016"),
        ("Cloud Computing", "Thomas Erl", "ISBN017"),
        ("Software Engineering", "Ian Sommerville", "ISBN018"),
        ("Java for Beginners", "Robert Brown", "ISBN019"),
        ("Python for Beginners", "David Miller", "ISBN020")
    ]

    from models import BOOK, COPY

    for title, author, isbn in books:
        book = BOOK(title=title, author=author, isbn=isbn)
        book_repository.add(book)

        copy = COPY(copy_id=f"COPY-{isbn}", book=book)
        book_repository.add_copy(copy)


seed_books()


# GET all books
@app.get("/books")
def get_books():
    result = []

    for book in book_repository.list():
        copies = book_repository.list_copies(book.isbn)
        available = sum(1 for copy in copies if copy.is_available)

        result.append({
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn,
            "available_copies": available
        })

    return result


# POST checkout
@app.post("/checkout")
def checkout_book(request: CheckoutRequest):
    try:
        loan = library_service.checkout(
            request.isbn,
            request.borrower_name
        )

        return {
            "message": "Book checked out successfully",
            "loan_id": loan.loan_id,
            "due_date": loan.due_date
        }

    except NoCopyAvailableError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


# POST return
@app.post("/return/{loan_id}")
def return_book(loan_id: str):
    try:
        loan = library_service.return_copy(loan_id)

        return {
            "message": "Book returned successfully",
            "loan_id": loan.loan_id
        }

    except LoanNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


# GET loan details
@app.get("/loans/{loan_id}")
def get_loan(loan_id: str):
    loan = loan_repository.get(loan_id)

    if loan is None:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    return {
        "loan_id": loan.loan_id,
        "book_title": loan.copy.book.title,
        "borrower_name": loan.borrower_name,
        "due_date": loan.due_date,
        "returned": loan.returned
    }


# GET search books
@app.get("/books/search")
def search_books(q: str):

    results = library_service.search_books(q)

    return [
        {
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn
        }
        for book in results
    ]