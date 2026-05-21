"""
View 계층.

원칙
  · ORM 을 직접 다루지 않는다.
  · 비즈니스 로직은 service 함수에 위임한다.
  · 도메인 예외만 catch 하여 HTTP 응답으로 변환한다.
"""
from django.shortcuts import render
from django.http import HttpResponseNotFound

from library.services import book_service
from library.exceptions import BookNotFound, BookHasNoBorrowHistory


def book_list(request):
    """전체 책 목록."""
    books = book_service.get_all_books()
    return render(request, 'library/book_list.html', {'books': books})


def book_history(request, book_id):
    """특정 책의 대출 이력."""
    try:
        book = book_service.get_book_by_id(book_id)
        histories = book_service.get_borrow_history_for_book(book)

    except BookNotFound as e:
        # 책 자체가 없는 경우 → 404
        return HttpResponseNotFound(str(e))

    except BookHasNoBorrowHistory as e:
        # 책은 있는데 이력만 없는 경우 → 별도 페이지 (200)
        return render(request, 'library/no_history.html', {
            'book': book,
            'message': str(e),
        })

    return render(request, 'library/book_history.html', {
        'book': book,
        'histories': histories,
    })
