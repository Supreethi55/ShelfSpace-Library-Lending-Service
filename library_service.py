
from datetime import date, timedelta
from uuid import uuid4

from models import LOAN


class NoCopyAvailableError(Exception):
    pass


class LoanNotFoundError(Exception):
    pass


class LibraryService:

    def __init__(self, book_repository, loan_repository):
        self.book_repository = book_repository
        self.loan_repository = loan_repository

    def checkout(self, isbn, borrower_name):

        book = self.book_repository.get(isbn)

        if book is None:
            raise NoCopyAvailableError(
                "Book not found or no copies available"
            )

        copies = self.book_repository.list_copies(isbn)

        available_copy = None

        for copy in copies:
            if copy.is_available:
                available_copy = copy
                break

        if available_copy is None:
            raise NoCopyAvailableError(
                "No copies available for checkout"
            )

        available_copy.is_available = False

        loan = LOAN(
            loan_id=str(uuid4()),
            copy=available_copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14)
        )

        self.loan_repository.add(loan)

        return loan

    def return_copy(self, loan_id):

        loan = self.loan_repository.get(loan_id)

        if loan is None:
            raise LoanNotFoundError("Loan not found")

        if loan.returned:
            raise LoanNotFoundError(
                "This loan has already been returned"
            )

        loan.returned = True
        loan.copy.is_available = True

        return loan

    def search_books(self, query):

        query = query.strip().lower()

        if not query:
            return []

        results = []

        for book in self.book_repository.list():

            score = 0

            if book.title.lower() == query:
                score += 10

            elif query in book.title.lower():
                score += 5

            if query in book.author.lower():
                score += 3

            if score > 0:
                results.append((score, book))

        results.sort(key=lambda item: item[0], reverse=True)

        return [book for score, book in results[:10]]
