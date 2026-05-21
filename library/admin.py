from django.contrib import admin

from .models import Book, BorrowHistory


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'isbn', 'created_at')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('created_at',)


@admin.register(BorrowHistory)
class BorrowHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'user', 'borrowed_at', 'returned_at')
    list_filter = ('borrowed_at', 'returned_at')
    autocomplete_fields = ('book',)
    raw_id_fields = ('user',)
