"""
도메인 예외 (Custom Exceptions).

ORM 예외(Book.DoesNotExist)를 그대로 View 까지 흘려보내면
View 가 ORM 내부 사정을 알게 되어 결합도가 높아진다.
서비스 계층에서 도메인 의미를 가진 예외로 변환하여 다시 던진다.
"""


class BookNotFound(Exception):
    """요청한 ID 의 책이 데이터베이스에 존재하지 않을 경우."""
    pass


class BookHasNoBorrowHistory(Exception):
    """책은 존재하지만 대출 이력이 한 건도 없을 경우."""
    pass
