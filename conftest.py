import pytest

from main import BooksCollector

@pytest.fixture
def collector():
    collector = BooksCollector()

    return collector


@pytest.fixture
def collector_one_book():
    collector_one_book = BooksCollector()
    collector_one_book.add_new_book("Гордость")
    return collector_one_book

@pytest.fixture
def collector_with_books():
    collector_with_books = BooksCollector()
    collector_with_books.add_new_book("Книга 1")
    collector_with_books.set_book_genre("Книга 1", "Фантастика")
    collector_with_books.add_new_book("Книга 2")
    collector_with_books.set_book_genre("Книга 2", "Фантастика")
    collector_with_books.add_new_book("Книга 3")
    collector_with_books.set_book_genre("Книга 3", "Утопия")
    collector_with_books.add_new_book("Книга 4")
    collector_with_books.set_book_genre("Книга 4", "Ужасы")
    collector_with_books.add_new_book("Книга 5")
    collector_with_books.set_book_genre("Книга 5", "Детективы")
    return collector_with_books