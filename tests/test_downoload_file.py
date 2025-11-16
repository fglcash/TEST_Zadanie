import pytest
import os
import logging
from pages.saby_page import SabyPage

logger = logging.getLogger(__name__)

class TestDownloadPlugin:
    """Тесты для скачивания плагина"""
    
    @pytest.fixture
    def download_dir(self):
        """Фикстура для создания временной директории загрузок"""
        download_dir = os.path.join(os.getcwd(), "test_downloads")
        os.makedirs(download_dir, exist_ok=True)
        return download_dir
    
    def test_download_and_size(self, driver, download_dir):
        """Тест скачивания файла и проверки его размера"""
        saby_page = SabyPage(driver)
        
        logger.info("=== НАЧАЛО ТЕСТА: Скачивание файла ===")
        
        # Переходим на сайт
        saby_page.open()
        logger.info(" Главная страница Saby.ru загружена")
        
        # Переходим к разделу скачивания
        saby_page.go_to_download_local_versions()
        logger.info(" Перешли в раздел скачивания локальных версий")
        
        # Открываем корпоративный режим
        saby_page.open_corporate_mode()
        logger.info(" Открыли корпоративный режим установки")
        
        # Получаем информацию о файле
        download_url, link_text = saby_page.get_corporate_download_info()
        logger.info(f" Найдена ссылка для скачивания: {download_url}")
        
        assert download_url is not None, "Ссылка для скачивания не найдена"
        assert '.msi' in download_url, f"URL должен вести на .msi файл: {download_url}"
        
        # Скачиваем файл (с обработкой SSL ошибок)
        file_path = saby_page.download_file(download_url, download_dir)
        
        # Проверяем что файл скачан
        assert os.path.exists(file_path), f"Файл не найден по пути: {file_path}"
        assert file_path.endswith('.msi'), f"Файл должен быть .msi: {file_path}"
        
        # Проверяем размер файла
        actual_size_mb = saby_page.get_file_size_mb(file_path)
        logger.info(f"✓ Размер скачанного файла: {actual_size_mb} MB")
        
        # Проверяем что файл не пустой и имеет разумный размер
        assert actual_size_mb > 1.0, f"Файл слишком маленький: {actual_size_mb} MB"
        assert actual_size_mb < 100.0, f"Файл слишком большой: {actual_size_mb} MB"
        
        logger.info(f"✓ Файл успешно скачан: {file_path}")
        logger.info("=== ТЕСТ УСПЕШНО ЗАВЕРШЕН ===")