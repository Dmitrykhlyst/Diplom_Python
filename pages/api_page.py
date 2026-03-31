import requests
from allure import step

class BookAPI:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip('/')
        self.token = token
        self.session = requests.Session()
        self.session.headers.update({'Authorization': self.token})

    @step("API: Поиск книги по названию: {title}")
    def search_by_title(self, title: str) -> dict:
        """Ищет книги по названию через API"""
        params = {'phrase': title}
        try:
            response = self.session.get(
                f'{self.base_url}/v2/search/product',
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка поиска по названию: {e}")
            return {'data': []}

    @step("API: Поиск книг по автору: {author}")
    def search_by_author(self, author: str) -> dict:
        """Ищет книги по автору через API"""
        # Корректируем эндпоинт — убираем лишний /web/api
        url = f'{self.base_url}/books/search'
        params = {'author': author}
        try:
            response = self.session.get(
                url,
                params=params,
                timeout=10
            )
            if response.status_code == 404:
                # Пробуем альтернативный эндпоинт
                url = f'{self.base_url}/books/search'
                response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка поиска по автору: {e}")
            return {'data': []}

    @step("API: Добавление товара в корзину: {book_id}")
    def add_to_cart(self, book_id: int, quantity: int = 1) -> dict:
        """Добавляет книгу в корзину через API"""
        payload = {
            'book_id': book_id,
            'quantity': quantity
        }
        try:
            response = self.session.post(
                f'{self.base_url}/cart/add',
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка добавления в корзину: {e}")
            return {}

    @step("API: Выполнение пустого поискового запроса")
    def empty_search(self) -> dict:
        """Выполняет пустой поисковый запрос через API"""
        try:
            response = self.session.get(
                f'{self.base_url}/books/search',
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка пустого поиска: {e}")
            return {'data': []}

    @step("API: Поиск несуществующего товара: {title}")
    def search_nonexistent_book(self, title: str = 'nonexistent_book_12345') -> dict:
        """Ищет несуществующий товар через API"""
        return self.search_by_title(title)