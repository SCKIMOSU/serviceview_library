"""
무작위 대출 이력을 생성한다.

전제 조건
    · 책이 이미 1 권 이상 존재  (seed_books 먼저 실행)
    · User 가 1 명 이상 존재     (없으면 demo 유저들을 자동 생성)

사용 예
    python manage.py seed_borrow
    python manage.py seed_borrow --total 100
"""
import random
from datetime import timedelta, timezone as dt_timezone

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from faker import Faker

from library.models import Book, BorrowHistory


DEMO_USERNAMES = ['admin', 'yuna', 'sungho', 'jihoon', 'minji']


class Command(BaseCommand):
    help = '무작위 대출 이력을 생성합니다.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--total', type=int, default=50,
            help='생성할 대출 이력 개수 (기본 50)',
        )

    def handle(self, *args, **opts):
        total = opts['total']
        fake = Faker()

        # ── 책이 없으면 종료
        books = list(Book.objects.all())
        if not books:
            self.stdout.write(self.style.ERROR(
                '❌ 책이 없습니다. 먼저 `python manage.py seed_books` 를 실행하세요.'
            ))
            return

        # ── 유저가 없으면 demo 유저 자동 생성
        if not User.objects.exists():
            for name in DEMO_USERNAMES:
                User.objects.create_user(
                    username=name, password='demo1234',
                    email=f'{name}@example.com',
                )
            self.stdout.write(self.style.WARNING(
                f'⚠  demo 유저 {len(DEMO_USERNAMES)} 명을 자동 생성했습니다.'
            ))
        users = list(User.objects.all())

        # ── 이력 생성
        now = timezone.now()
        created = 0
        for _ in range(total):
            borrowed_at = fake.date_time_between(
                start_date='-1y', end_date='now', tzinfo=dt_timezone.utc,
            )
            returned = random.choice([True, True, False])  # 반납:미반납 = 2:1
            returned_at = (
                borrowed_at + timedelta(days=random.randint(1, 30))
                if returned else None
            )
            BorrowHistory.objects.create(
                book=random.choice(books),
                user=random.choice(users),
                borrowed_at=borrowed_at,
                returned_at=returned_at,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(
            f'✅ 대출 이력 {created} 건을 생성했습니다.'
        ))
