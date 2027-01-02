
import pytest
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_checkout_success():
    response = client.post(
        "/checkout",
        json={
            "isbn": "ISBN002",
            "borrower_name": "Test User"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Book checked out successfully"


def test_checkout_no_copies():
    first_response = client.post(
        "/checkout",
        json={
            "isbn": "ISBN001",
            "borrower_name": "Test User"
        }
    )

    second_response = client.post(
        "/checkout",
        json={
            "isbn": "ISBN001",
            "borrower_name": "Another User"
        }
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 409


def test_unknown_loan():
    response = client.get("/loans/unknown-id")

    assert response.status_code == 404


def test_search_books():
    response = client.get("/books/search", params={"q": "Python"})

    assert response.status_code == 200

    books = response.json()

    assert len(books) > 0
    assert books[0]["title"] == "Python Basics"
