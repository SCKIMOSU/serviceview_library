"""
서비스 함수 단위 테스트.

Given / When / Then 으로 의도를 분명히 한다.

실행:
    pytest                                 # 전체
    pytest library/tests/test_services.py  # 이 파일만
"""
import pytest

from django.contrib.auth.models import User

from library.models import Book, BorrowHistory
from library.services.book_service import (
    get_book_by_id,
    get_borrow_history_for_book,
)
from library.exceptions import BookNotFound, BookHasNoBorrowHistory


# ──────────────────────────────────────────────────────────────
# get_book_by_id
# ──────────────────────────────────────────────────────────────
@pytest.mark.django_db
def test_get_book_by_id_success():
    # Given — 책 1 권을 미리 생성
    book = Book.objects.create(
        title='Test Book', author='Tester', isbn='1234567890123',
    )
    # When — 서비스 함수 호출
    result = get_book_by_id(book.id)
    # Then — 동일 객체, 동일 속성
    assert result == book
    assert result.title == 'Test Book'


@pytest.mark.django_db
def test_get_book_by_id_not_found():
    # When & Then — 존재하지 않는 ID 는 BookNotFound
    with pytest.raises(BookNotFound) as exc_info:
        get_book_by_id(9999)
    assert 'ID 9999 에 해당하는 책이 없습니다.' in str(exc_info.value)


# ──────────────────────────────────────────────────────────────
# get_borrow_history_for_book
# ──────────────────────────────────────────────────────────────
@pytest.mark.django_db
def test_get_borrow_history_for_book_success():
    # Given — 책 + 사용자 + 대출 이력 1 건
    user = User.objects.create(username='testuser')
    book = Book.objects.create(
        title='Test Book', author='Tester', isbn='1234567890123',
    )
    BorrowHistory.objects.create(book=book, user=user)

    # When
    histories = get_borrow_history_for_book(book)

    # Then
    assert histories.count() == 1
    assert histories.first().user == user


@pytest.mark.django_db
def test_get_borrow_history_for_book_no_history():
    # Given — 이력이 없는 책
    book = Book.objects.create(
        title='Empty Book', author='Nobody', isbn='9999999999999',
    )
    # When & Then — BookHasNoBorrowHistory
    with pytest.raises(BookHasNoBorrowHistory) as exc_info:
        get_borrow_history_for_book(book)
    assert '도서에는 대출 이력이 없습니다.' in str(exc_info.value)
