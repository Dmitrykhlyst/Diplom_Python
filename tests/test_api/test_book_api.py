import pytest
import requests
from pages.api_page import BookAPI
from settings import API_BASE_URL,TOKEN

@pytest.fixture(scope="module")
def book_api():
    return BookAPI(API_BASE_URL,TOKEN)

class TestBookAPI:
    @pytest.mark.api
    @pytest.mark.search
    def test_search_by_title(self, book_api: BookAPI):
        """Тест: поиск книги по названию через API"""
        response = book_api.search_by_title("Мастер и Маргарита")
        assert response["status"] == "success"
        assert len(response["data"]) > 0
        found = any(
            book["title"] == "Мастер и Маргарита"
            for book in response["data"]
        )
        assert found, "Книга не найдена в результатах API"

    @pytest.mark.api
    @pytest.mark.search
    def test_search_by_author(self, book_api: BookAPI):
        """Тест: поиск книг по автору через API"""
        response = book_api.search_by_author("Достоевский")
        assert response["status"] == "success"
        assert len(response["data"]) > 0
        # Проверяем, что все найденные книги принадлежат указанному автору
        for book in response["data"]:
            assert "Достоевский" in book["author"], \
                f"Книга {book['title']} не принадлежит автору"

    @pytest.mark.api
    @pytest.mark.cart
    def test_add_to_cart(self, book_api: BookAPI):
        """Тест: добавление товара в корзину через API"""
        # Сначала найдём ID книги
        search_response = book_api.search_by_title("Мастер и Маргарита")
        book_id = search_response["data"][0]["id"]

        # Добавляем в корзину
        cart_response = book_api.add_to_cart(book_id, 1)
        assert cart_response["status"] == "success"
        assert cart_response["data"]["quantity"] == 1
        assert cart_response["data"]["book_id"] == book_id

    @pytest.mark.api
    @pytest.mark.search
    def test_empty_search_api(self, book_api: BookAPI):
        """Тест: пустой поисковый запрос через API"""
        response = book_api.empty_search()
        # Ожидаем либо пустой массив, либо специальное сообщение
        if "data" in response:
            assert isinstance(response["data"], list)
            assert len(response["data"]) == 0
        elif "message" in response:
            assert "пустой запрос" in response["message"].lower()

    @pytest.mark.api
    @pytest.mark.search
    def test_nonexistent_book_search(self, book_api: BookAPI):
        """Тест: поиск несуществующего товара через API"""
        response = book_api.search_nonexistent_book()
        assert response["status"] == "success"
        if "data" in response:
            assert isinstance(response["data"], list)
            assert len(response["data"]) == 0
        elif "message" in response:
            assert "не найдено" in response["message"].lower()