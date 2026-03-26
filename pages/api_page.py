import requests
from allure import step

class BookAPI:
    def __init__(self, base_url: str,token):
        self.base_url = base_url
        self.token = token
        self.session = requests.Session()

    @step("API: Поиск книги по названию: {title}")
    def search_by_title(self, title: str) -> dict:
        """Ищет книги по названию через API

        Args:
            title (str): Название книги для поиска

        Returns:
            dict: JSON ответ от API
        """
        params = {"phrase": title}
        my_haders ={"Authorization":self.token}
        response = self.session.get(
            f"{self.base_url}v2/search/product",
            params=params,headers=my_haders
        )
        return response.json()

    @step("API: Поиск книг по автору: {author}")
    def search_by_author(self, author: str) -> dict:
        """Ищет книги по автору через API

        Args:
            author (str): Имя автора для поиска

        Returns:
            dict: JSON ответ от API
        """
        params = {"author": author}
        response = self.session.get(
            f"{self.base_url}/books/search",
            params=params
        )
        return response.json()

    @step("API: Добавление товара в корзину: {book_id}")
    def add_to_cart(self, book_id: int, quantity: int = 1) -> dict:
        """Добавляет книгу в корзину через API

        Args:
            book_id (int): ID книги
            quantity (int): Количество (по умолчанию 1)

        Returns:
            dict: JSON ответ от API
        """
        payload = {
            "book_id": book_id,
            "quantity": quantity
        }
        response = self.session.post(
            f"{self.base_url}/cart/add",
            json=payload
        )
        return response.json()

    @step("API: Выполнение пустого поискового запроса")
    def empty_search(self) -> dict:
        """Выполняет пустой поисковый запрос через API

        Args:
            None

        Returns:
            dict: JSON ответ от API
        """
        response = self.session.get(f"{self.base_url}/books/search")
        return response.json()

    @step("API: Поиск несуществующего товара: {title}")
    def search_nonexistent_book(self, title: str = "nonexistent_book_12345") -> dict:
        """Ищет несуществующий товар через API

        Args:
            title (str): Название несуществующей книги (по умолчанию тестовое)

        Returns:
            dict: JSON ответ от API
        """
        return self.search_by_title(title)