"""
무작위 책 30 권을 생성한다.

사용 예
    python manage.py seed_books
    python manage.py seed_books --total 50
"""
from django.core.management.base import BaseCommand
from faker import Faker

from library.models import Book


class Command(BaseCommand):
    help = '무작위 책 데이터를 생성합니다.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--total', type=int, default=30,
            help='생성할 책의 개수 (기본 30)',
        )

    def handle(self, *args, **opts):
        total = opts['total']
        fake = Faker()

        created = 0
        for i in range(total):
            # ISBN 중복을 피하려고 인덱스를 prefix 로 사용
            isbn = f'{i:04d}{fake.random_number(digits=9, fix_len=True)}'
            Book.objects.create(
                title=f'{fake.word().title()} Programming {i + 1}',
                author=fake.name(),
                isbn=isbn,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(
            f'✅ 책 {created} 권을 생성했습니다.'
        ))
