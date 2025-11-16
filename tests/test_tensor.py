from pages.saby_page import SabyPage
from pages.tensor_page import TensorPage
import pytest
import logging

logger = logging.getLogger(__name__)

class TestTensorScenario:
    def test_tensor_scenario(self, driver):
        """Сценарий перехода на Tensor.ru и проверки изображений"""

        saby_page = SabyPage(driver)
        tensor_page = TensorPage(driver)
        
        # Переходим на Saby.ru и открываем контакты
        saby_page.open()
        saby_page.go_to_contacts()
        logger.info("Переходим из Сбиса на сайт Тензора по баннеру")
        # Кликаем на баннер Tensor и переключаемся на новую вкладку
        saby_page.click_tensor_banner()
        saby_page.switch_to_new_tab()

        # Проверяем переход на tensor.ru
        assert "tensor.ru" in driver.current_url
        logger.info("Проверяем ссылку")
        # Проверяем наличие блока "Сила в людях"
        assert tensor_page.is_power_in_people_block_present()
        logger.info('Ищем блок "Сила в людях" ')
        # Переходим на страницу "Подробнее"
        assert tensor_page.go_to_about_page()
        logger.info("Нажимаем подробнее под этим блоком")
        # Проверяем размеры изображений
        logger.info('Проверяем изображения в блоке "Работаем"')
        assert tensor_page.check_working_images_dimensions()
