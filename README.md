# 도서 대출 시스템 — Service Layer & Custom Exceptions

풀스택서비스컴퓨팅 과제 9 — Django 기반 도서 대출 시스템의 서비스 레이어 분리와 예외 처리.

## 프로젝트 구조

```
library_project/
├── manage.py
├── pytest.ini
├── requirements.txt
├── config/                       # 프로젝트 설정
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── library/                      # library 앱
    ├── apps.py
    ├── admin.py
    ├── models.py                 # Book, BorrowHistory
    ├── urls.py                   # app_name='library'
    ├── views.py                  # service 호출만, ORM 직접 사용 안 함
    ├── exceptions.py             # BookNotFound, BookHasNoBorrowHistory
    ├── services/
    │   ├── __init__.py           # 함수 재export
    │   └── book_service.py       # ORM + 예외 변환
    ├── templates/library/
    │   ├── book_list.html
    │   ├── book_history.html
    │   └── no_history.html
    ├── management/commands/
    │   ├── seed_books.py         # 무작위 책 30 권
    │   └── seed_borrow.py        # 무작위 대출 이력 50 건
    └── tests/
        └── test_services.py      # pytest 단위 테스트 (4 건)
```

## 설치

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 실행

```bash
# 1) 마이그레이션
python manage.py makemigrations library
python manage.py migrate

# 2) (선택) 관리자 계정
python manage.py createsuperuser

# 3) 시드 데이터
python manage.py seed_books            # 책 30 권
python manage.py seed_borrow --total 50  # 대출 이력 50 건

# 4) 개발 서버
python manage.py runserver 8040
```

브라우저에서:
- 책 목록: <http://127.0.0.1:8040/library/books/>
- 대출 이력: <http://127.0.0.1:8040/library/books/1/history/>

## 테스트

```bash
pytest
# ============================= test session starts =============================
# library/tests/test_services.py::test_get_book_by_id_success            PASSED
# library/tests/test_services.py::test_get_book_by_id_not_found          PASSED
# library/tests/test_services.py::test_get_borrow_history_for_book_success PASSED
# library/tests/test_services.py::test_get_borrow_history_for_book_no_history PASSED
# ============================== 4 passed in 0.27s ==============================
```

## 핵심 설계 결정

| 항목 | 결정 |
|------|------|
| 비즈니스 로직 | `library/services/book_service.py` 한 곳에 모음 |
| ORM 예외 → 도메인 예외 | `Book.DoesNotExist` → `BookNotFound`, `exists()==False` → `BookHasNoBorrowHistory` |
| View 의 책임 | service 호출, 예외 catch, HTTP 응답 결정 (200/404) |
| 역참조 이름 | `related_name='borrow_history'` → `book.borrow_history.order_by(...)` |
| 응답 매핑 | `BookNotFound`→404, `BookHasNoBorrowHistory`→200 (no_history.html), 정상→200 (book_history.html) |
| 테스트 전략 | view 를 거치지 않고 service 함수만 단위 테스트 (Given/When/Then) |

## URL ↔ View ↔ Service ↔ Template

| URL | View | Service 호출 | Template | 상태 |
|-----|------|-------------|----------|------|
| `/library/books/` | `book_list` | `get_all_books()` | `book_list.html` | 200 |
| `/library/books/<id>/history/` | `book_history` | `get_book_by_id()` + `get_borrow_history_for_book()` | `book_history.html` | 200 |
| 위와 동일 (책 없음) | `book_history` | `get_book_by_id()` raises | — (HttpResponseNotFound) | 404 |
| 위와 동일 (이력 없음) | `book_history` | `get_borrow_history_for_book()` raises | `no_history.html` | 200 |
