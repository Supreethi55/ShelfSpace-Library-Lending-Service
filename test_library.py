

import pytest # type: ignore
from datetime import date, timedelta

from models import BOOK, COPY
from store import BookRepository, LoanRepository
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError
)


@pytest.fixture
def library():

    book_repo = BookRepository()
    loan_repo = LoanRepository()

    book = BOOK(
        title="Python Programming",
        author="John Smith",
        isbn="ISBN001"
    )

    copy = COPY(
        copy_id="COPY001",
        book=book
    )

    book_repo.add(book)
    book_repo.add_copy(copy)

    service = LibraryService(book_repo, loan_repo)

    return service, copy


def test_successful_checkout(library: tuple[LibraryService, COPY]):

    service, copy = library

    loan = service.checkout("ISBN001", "Supreethi")

    assert loan.borrower_name == "Supreethi"
    assert loan.copy == copy
    assert copy.is_available is False
    assert loan.returned is False


def test_checkout_without_available_copies(library: tuple[LibraryService, COPY]):

    service, copy = library

    service.checkout("ISBN001", "Supreethi")

    with pytest.raises(NoCopyAvailableError):
        service.checkout("ISBN001", "Ravi")


def test_successful_return(library: tuple[LibraryService, COPY]):

    service, copy = library

    loan = service.checkout("ISBN001", "Supreethi")

    returned_loan = service.return_copy(loan.loan_id)

    assert returned_loan.returned is True
    assert copy.is_available is True


def test_returning_already_returned_loan(library: tuple[LibraryService, COPY]):

    service, copy = library

    loan = service.checkout("ISBN001", "Supreethi")

    service.return_copy(loan.loan_id)

    with pytest.raises(LoanNotFoundError):
        service.return_copy(loan.loan_id)


def test_invalid_loan_id(library: tuple[LibraryService, COPY]):

    service, copy = library

    with pytest.raises(LoanNotFoundError):
        service.return_copy("INVALID001")

def test_loan_due_date_is_14_days(library: tuple[LibraryService, COPY]):
    service, copy = library

    loan = service.checkout("ISBN001", "Supreethi")

    expected_due_date = date.today() + timedelta(days=14)

    assert loan.due_date == expected_due_date