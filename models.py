from dataclasses import dataclass
from datetime import date

@dataclass
class BOOK:
    title: str
    author: str
    isbn: str

@dataclass
class COPY:
    copy_id: str
    book: BOOK
    is_available: bool = True

@dataclass
class LOAN:
    loan_id: str
    copy: COPY
    borrower_name: str
    due_date: date
    returned: bool = False