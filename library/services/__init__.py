"""
서비스 패키지 진입점.

book_service 모듈의 함수들을 패키지 수준으로 노출하여
`from library.services import book_service`  과
`from library.services.book_service import get_book_by_id` 둘 다 동작하게 한다.
"""
from . import book_service  # noqa: F401
from .book_service import (   # noqa: F401
    get_all_books,
    get_book_by_id,
    get_borrow_history_for_book,
)
