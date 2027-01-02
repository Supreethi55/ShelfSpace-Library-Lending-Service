
# ShelfSpace - Library Lending Service

ShelfSpace is a library lending service built using Python and FastAPI. It allows users to search books, check out books, return books, and view loan details.

## Internship

This project was built during my remote [SDE Internship](https://www.skill-me-intern.in/internships/software-engineering) at [SkillMe](https://www.skill-me-intern.in/).

My Week 1 milestone, **ShelfSpace: Library Lending Service**, was reviewed and officially approved by the SkillMe team.

[![SkillMe SDE Internship](https://img.shields.io/static/v1?label=SkillMe&message=Week%201%20Approved&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3133)

**Verified Proof of Work:**  
https://www.skill-me-intern.in/portfolio.html?student_id=3133

## Features

- View available books.
- Search books by title and author.
- Rank search results based on relevance.
- Check out available books.
- Return borrowed books.
- View loan details.
- Handle errors for unavailable books and unknown loans.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Pytest
- HTTPX

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /books | View all books |
| GET | /books/search?q=Python | Search books |
| POST | /checkout | Check out a book |
| POST | /return/{loan_id} | Return a book |
| GET | /loans/{loan_id} | View loan details |

## Error Handling

- 409 Conflict: No copies available for checkout.
- 404 Not Found: Loan does not exist.

## Run the Project

Install dependencies:

```bash
python -m pip install fastapi uvicorn pytest httpx
```

Start the API:

```bash
python -m uvicorn app:app --reload
```

Open API documentation:

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest -v
```

## Project Status

- Week 1: Core Domain Model and In-Memory Service completed and approved.
- Week 2: Search, Ranking and REST API implemented and tested.
