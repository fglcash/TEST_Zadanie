from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging

logger = logging.getLogger(__name__)

class BasePage:
    """Базовый класс для всех страниц с общими методами"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator, timeout=10):
        """Найти элемент с ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def find_elements(self, locator, timeout=10):
        """Найти все элементы с ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    def wait_for_url(self, expected_url, timeout=10, contains=False):
        """Дождаться изменения URL"""
        try:
            if contains:
                WebDriverWait(self.driver, timeout).until(
                    EC.url_contains(expected_url)
                )
            else:
                WebDriverWait(self.driver, timeout).until(
                    EC.url_to_be(expected_url)
                )
            return True
        except TimeoutException:
            current_url = self.driver.current_url
            logger.error(f"URL не изменился. Ожидался: {expected_url}, текущий: {current_url}")
            return False
    
    def click_element(self, locator, timeout=10):
        """Кликнуть на элемент с ожиданием кликабельности"""
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()