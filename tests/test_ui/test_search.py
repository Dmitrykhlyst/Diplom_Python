import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.ui_page import MainPage


@pytest.fixture()
def main_page():
    driver = webdriver.Chrome()
    page = MainPage(driver)
    page.open_main_page()
    yield page
    driver.quit()

class TestUISearch:
    @pytest.mark.ui
    @pytest.mark.search
    def test_exact_title_search(self, main_page):
        """Тест: поиск по точному названию книги"""
        main_page.search_book("Мастер и Маргарита")
        results = main_page.get_search_results()
        assert len(results) > 0, "Не найдены результаты по точному названию"
        assert any("Мастер и Маргарита" in result.text for result in results), \
            "В результатах нет книги с точным названием"

    @pytest.mark.ui
    @pytest.mark.search
    def test_partial_title_search(self, main_page: MainPage):
        """Тест: поиск по части названия книги"""
        main_page.search_book("Гарри Поттер")
        results = main_page.get_search_results()
        assert len(results) > 0, "Не найдены результаты по части названия"
        assert any("Гарри Поттер" in result.text for result in results), \
            "В результатах нет книг с частью названия"

    @pytest.mark.ui
    @pytest.mark.search
    def test_author_search(self, main_page: MainPage):
        """Тест: поиск книг по автору"""
        main_page.search_by_author("Достоевский")
        results = main_page.get_search_results()
        assert len(results) > 0, "Не найдены книги указанного автора"

    @pytest.mark.ui
    @pytest.mark.search
    def test_empty_search(self, main_page: MainPage):
        """Тест: пустой запрос в строке поиска"""
        main_page.search_book("")
        try:
            error_message = main_page.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".error-message"))
            )
            assert "Введите запрос" in error_message.text
        except Exception as e:
            results = main_page.get_search_results()
            assert len(results) == 0, f"Отображаются результаты при пустом запросе: {e}"

    @pytest.mark.ui
    @pytest.mark.search
    def test_special_characters_search(self, main_page: MainPage):
        """Тест: поиск с спецсимволами"""
        special_query = "Книга @#$%^&*()"
        main_page.search_book(special_query)
        try:
            warning = main_page.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".warning"))
            )
            assert "некорректный" in warning.text.lower(), "Сообщение о некорректном запросе отсутствует или неверно"
        except Exception:
            results = main_page.get_search_results()
            assert len(results) == 0, "Отображаются результаты при поиске со спецсимволами"