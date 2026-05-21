"""
도서 대출 시스템 — 모델 정의

Book        : 도서 마스터 (제목/저자/ISBN/생성일)
BorrowHistory : 대출 이력 (Book FK · User FK · 대출일 · 반납일 nullable)

관계:
  Book   1 ─── N BorrowHistory   (related_name='borrow_history')
  User   1 ─── N BorrowHistory
"""
from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.title


class BorrowHistory(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrow_history',   # 역참조: book.borrow_history.all()
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    borrowed_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField(null=True, blank=True)   # 미반납이면 None

    class Meta:
        ordering = ['-borrowed_at']
        verbose_name = '대출 이력'
        verbose_name_plural = '대출 이력'

    def __str__(self):
        return f'{self.user.username} - {self.book.title}'
