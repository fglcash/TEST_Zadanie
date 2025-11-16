from pages.saby_page import SabyPage
import pytest
import logging

logger = logging.getLogger(__name__)

class TestRegionChange:
    """Тест смены региона на Камчатский край"""
    
    def test_region_change_to_kamchatka(self, driver):

        saby_page = SabyPage(driver)
        # Открываем сайт и переходим в контакты
        saby_page.open()
        saby_page.go_to_contacts()
        
        # Запоминаем начальный регион
        initial_region = saby_page.get_current_region()
        logger.info(f"Текущий регион: {initial_region}")
        # Меняем регион на Камчатский край
        saby_page.change_region_to_kamchatka()
        
        # Проверяем изменение региона
        new_region = saby_page.get_current_region()
        logger.info(f"Регион сменился на: {new_region}")
        assert "Камчат" in new_region
        assert new_region != initial_region