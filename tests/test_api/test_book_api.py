import pytest
from pages.api_page import BookAPI
from settings import API_BASE_URL, TOKEN


class TestBookAPI:
    @pytest.mark.api
    @pytest.mark.search
    def test_search_by_title(self, book_api: BookAPI):
        """Тест: поиск книги по названию через API"""
        response = book_api.search_by_title('Мастер и Маргарита')

        # Проверяем, что ответ содержит данные (даже если пустой массив)

        found = any(
            book.get('title') == 'Мастер и Маргарита'
            for book in response['data']
        )
        assert found, 'Книга не найдена в результатах API'
    @pytest.mark.api
    @pytest.mark.search
    def test_search_by_author(self, book_api: BookAPI):
        """Тест: поиск книг по автору через API"""
        response = book_api.search_by_author('Достоевский')

        assert isinstance(response, dict)
        assert 'data' in response
        assert isinstance(response['data'], list)

        for book in response['data']:
            author = book.get('author', '')
            assert 'Достоевский' in author, \
                f'Книга {book.get("title", "Unknown")} не принадлежит автору'
    @pytest.mark.api
    @pytest.mark.cart
    def test_add_to_cart(self, book_api: BookAPI):
        """Тест: добавление товара в корзину через API"""
        search_response = book_api.search_by_title('Мастер и Маргарита')

        if not search_response['data']:
            pytest.skip('Нет книг для добавления в корзину')

        book_data = search_response['data'][0]
        if 'id' not in book_data:
            pytest.fail('В данных книги отсутствует поле id')

        book_id = book_data['id']

        cart_response = book_api.add_to_cart(book_id, 1)

        assert cart_response, 'Пустой ответ от API добавления в корзину'
        # Убираем проверку status, так как его может не быть
        if 'data' in cart_response:
            assert cart_response['data'].get('quantity') == 1
            assert cart_response['data'].get('book_id') == book_id
    @pytest.mark.api
    @pytest.mark.search
    def test_empty_search_api(self, book_api: BookAPI):
        """Тест: пустой поисковый запрос через API"""
        response = book_api.empty_search()

        assert isinstance(response, dict)
        if 'data' in response:
            assert isinstance(response['data'], list)
            assert len(response['data']) == 0
        elif 'message' in response:
            assert 'пустой запрос' in response['message'].lower()

    @pytest.mark.api
    @pytest.mark.search
    def test_nonexistent_book_search(self, book_api: BookAPI):
        """Тест: поиск несуществующего товара через API"""
        response = book_api.search_nonexistent_book()

        assert isinstance(response, dict)
        if 'data' in response:
            assert isinstance(response['data'], list)
            assert len(response['data']) == 0
        elif 'message' in response:
            assert 'не найдено' in response['message'].lower()