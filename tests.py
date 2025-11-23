from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2
    
    def test_add_new_book_name_longer_than_40_not_added_to_books_genre(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби и преступление')
        assert len(collector.get_books_genre()) == 0
    
    def test_add_new_book_empty_name_not_added_to_books_genre(self, collector):
        collector.add_new_book('')
        assert len(collector.get_books_genre()) == 0
    
    def test_set_book_genre_set_valid_genre(self, collector_one_book):
        collector_one_book.set_book_genre("Гордость", "Фантастика")
        assert collector_one_book.get_book_genre('Гордость') == "Фантастика"
    
    def test_set_book_genre_set_invalid_genre(self, collector_one_book):
        collector_one_book.set_book_genre("Гордость", "Утопия")
        assert collector_one_book.get_book_genre('Гордость') == ""
    
    def test_set_book_genre_invalid_book(self, collector_one_book):
        collector_one_book.set_book_genre("Гордость и предубеждение", "Фантастика")
        assert collector_one_book.get_book_genre('Гордость и предубеждение') == None
    
    def test_get_book_genre_valid_book_returns_genre(self, collector_one_book):
        collector_one_book.set_book_genre("Гордость", "Фантастика")
        assert collector_one_book.get_book_genre('Гордость') == "Фантастика"
    
    def test_get_book_genre_invalid_book_returns_none(self, collector_one_book):
        collector_one_book.set_book_genre("Гордость и предубеждение", "Фантастика")
        assert collector_one_book.get_book_genre('Гордость и предубеждение') == None
    
    def test_get_books_with_specific_valid_genre_right_books(self, collector_with_books):
        assert collector_with_books.get_books_with_specific_genre("Фантастика") == ["Книга 1", "Книга 2"]
    
    def test_get_books_with_invalid_genre_return_empty_list(self, collector_with_books):
        assert collector_with_books.get_books_with_specific_genre("Утопия") == []
    
    def test_get_books_genre_with_books_return_dictionary(self, collector_with_books):
        assert collector_with_books.get_books_genre() == {"Книга 1": "Фантастика","Книга 2": "Фантастика", "Книга 3": "","Книга 4": "Ужасы", "Книга 5": "Детективы"}

    def test_get_books_genre_without_books_return_empty_dictionary(self, collector):
        assert collector.get_books_genre() == {}

    def test_get_books_for_children_with_children_books(self, collector_with_books):
        assert collector_with_books.get_books_for_children() == ["Книга 1", "Книга 2"] 

    def test_get_books_for_children_without_children_books(self, collector_one_book):  
        collector_one_book.set_book_genre("Гордость", "Ужасы")
        assert collector_one_book.get_books_for_children() == []
    
    def test_add_book_in_favorites_add_valid_book(self, collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 1")
        assert collector_with_books.get_list_of_favorites_books() == ["Книга 1"]
    
    def test_add_book_in_favorites_add_invalid_book(self, collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 6")
        assert collector_with_books.get_list_of_favorites_books() == []

    def test_add_book_in_favorites_add_valid_book_second_time(self, collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 1")
        collector_with_books.add_book_in_favorites("Книга 1")
        assert collector_with_books.get_list_of_favorites_books() == ["Книга 1"]
    
    def test_delete_book_from_favorites_delete_favorite_book(self,collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 1")
        collector_with_books.delete_book_from_favorites("Книга 1")    
        assert collector_with_books.get_list_of_favorites_books() == []
    
    def test_delete_book_from_favorites_delete_unfavorite_book(self,collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 1")
        collector_with_books.delete_book_from_favorites("Книга 2")    
        assert collector_with_books.get_list_of_favorites_books() == ["Книга 1"]

    def test_get_list_of_favorites_books(self, collector_with_books):
        collector_with_books.add_book_in_favorites("Книга 1")
        collector_with_books.add_book_in_favorites("Книга 2")
        assert collector_with_books.get_list_of_favorites_books() == ["Книга 1", "Книга 2"]

        