from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from allure import step
from selenium.webdriver.common.keys import Keys
import time

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.driver.maximize_window()
        self.wait = WebDriverWait(driver, 20)

    @step("Открытие главной страницы сайта")
    def open_main_page(self):
        """Открывает главную страницу сайта

        Args:
            None

        Returns:
            None
        """
        self.driver.get("https://www.chitai-gorod.ru/")



    @step("Ввод поискового запроса: {query}")
    def search_book(self, query: str) -> None:
        """Выполняет поиск книги по запросу с обработкой различных сценариев"""
        # Находим поле поиска
        search_input = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#app-search"))
        )
        search_input.clear()
        search_input.send_keys(query)

        # Пытаемся найти кнопку поиска и нажать её
        try:
            search_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], .search-button, .btn-search"))
            )
            search_button.click()
        except:
            # Если кнопки нет, отправляем форму нажатием Enter
            search_input.send_keys(Keys.RETURN)

        # Ждём загрузки результатов (можно настроить таймаут)
        time.sleep(2)

    @step("Поиск книги по автору: {author}")
    def search_by_author(self, author: str) -> None:
        """Выполняет поиск книг по автору

        Args:
            author (str): Имя автора

        Returns:
            None
        """
        self.search_book(author)

    @step("Получение результатов поиска")
    def get_search_results(self) -> list:
        """Получает список результатов поиска

        Args:
            None

        Returns:
            list: Список элементов с результатами поиска
        """
        results = self.wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product-card")
        ))
        return results

    @step("Проверка наличия результатов поиска")
    def are_results_displayed(self) -> bool:
        """Проверяет, отображаются ли результаты поиска

        Args:
            None

        Returns:
            bool: True если результаты есть, False если нет
        """
        try:
            self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".search-results"))
            )
            return True
        except:
            return False