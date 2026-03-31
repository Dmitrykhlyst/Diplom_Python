import pytest
from selenium import webdriver
from pages.api_page import BookAPI
from pages.ui_page import MainPage
from settings import API_BASE_URL, TOKEN

@pytest.fixture(scope='module')
def book_api():
    """Фикстура для работы с API книг."""
    return BookAPI(API_BASE_URL, TOKEN)

@pytest.fixture()
def main_page():
    """Фикстура для UI‑тестов — инициализация страницы."""
    driver = webdriver.Chrome()
    page = MainPage(driver)
    page.open_main_page()
    yield page
    driver.quit()