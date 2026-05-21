"""
도서 도메인 서비스 함수.

규칙
  · ORM 호출은 모두 이 계층에 모은다.
  · ORM 예외는 도메인 예외로 변환하여 다시 던진다.
  · View 는 이 함수들만 호출하면 된다.
"""
from typing import Iterable

from library.models import Book, BorrowHistory
from library.exceptions import BookNotFound, BookHasNoBorrowHistory


# ──────────────────────────────────────────────────────────────
# Read
# ──────────────────────────────────────────────────────────────
def get_all_books() -> Iterable[Book]:
    """전체 도서 QuerySet 반환."""
    return Book.objects.all()


def get_book_by_id(book_id: int) -> Book:
    """
    ID 로 책 한 권 조회.

    Raises
    ------
    BookNotFound
        해당 ID 의 책이 없을 때.
    """
    try:
        return Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        raise BookNotFound(f'ID {book_id} 에 해당하는 책이 없습니다.')


def get_borrow_history_for_book(book: Book) -> Iterable[BorrowHistory]:
    """
    특정 책의 대출 이력을 최신순으로 반환.

    Raises
    ------
    BookHasNoBorrowHistory
        해당 책의 대출 이력이 한 건도 없을 때.
    """
    histories = book.borrow_history.order_by('-borrowed_at')
    if not histories.exists():
        raise BookHasNoBorrowHistory(
            f"'{book.title}' 도서에는 대출 이력이 없습니다."
        )
    return histories
