# Sprint_4

## Описание тестов

1) test_add_new_book_add_two_books - Проверяет, что при добавлении двух корректных книг размер словаря books_genre становится равен 2.

2) test_add_new_book_name_longer_than_40_not_added_to_books_genre - Проверяет, что книга с названием длиннее 40 символов не добавляется.

3) test_add_new_book_empty_name_not_added_to_books_genre - Проверяет, что пустое название книги не добавляется.

4) test_set_book_genre_set_valid_genre - Проверяет, что корректный жанр успешно присваивается книге.

5) test_set_book_genre_set_invalid_genre - Проверяет, что при попытке установить жанр, которого нет в списке разрешённых, жанр остаётся пустым.

6) test_set_book_genre_invalid_book - Проверяет, что если книги нет в словаре, то при попытке присвоить жанр возвращается None.

7) test_get_book_genre_valid_book_returns_genre - Проверяет, что для существующей книги возвращается корректный жанр.

8) test_get_book_genre_invalid_book_returns_none - Проверяет, что при запросе жанра для несуществующей книги возвращается None.

9) test_get_books_with_specific_valid_genre_right_books - Проверяет, что метод возвращает книги только с указанным жанром.

10) test_get_books_with_invalid_genre_return_empty_list - Проверяет, что для несуществующего жанра возвращается пустой список.

11) test_get_books_genre_with_books_return_dictionary - Проверяет, что возвращается корректный словарь всех книг и их жанров.

12) test_get_books_genre_without_books_return_empty_dictionary - Проверяет, что без добавленных книг метод возвращает пустой словарь.

13) test_get_books_for_children_with_children_books - Проверяет, что метод возвращает только те книги, жанры которых разрешены для детей.

14) test_get_books_for_children_without_children_books - Проверяет, что если детских книг нет, возвращается пустой список.

15) test_add_book_in_favorites_add_valid_book - Проверяет добавление корректной книги в избранное.

16) test_add_book_in_favorites_add_invalid_book - Проверяет, что нельзя добавить в избранное книгу, которой нет в коллекции.

17) test_add_book_in_favorites_add_valid_book_second_time - Проверяет, что книга не дублируется при повторном добавлении в избранное.

18) test_delete_book_from_favorites_delete_favorite_book - Проверяет удаление существующей книги из избранного.

19) test_delete_book_from_favorites_delete_unfavorite_book - Проверяет, что удаление книги, которой нет в избранном, не изменяет список избранного.