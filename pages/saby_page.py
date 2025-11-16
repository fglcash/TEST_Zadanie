from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage
import os
import requests
import logging
import urllib3

logger = logging.getLogger(__name__)

class SabyPage(BasePage):
    """Page Object для страницы Saby.ru"""
    
    CONTACTS_LINK = (By.XPATH, "//a[contains(text(), 'Контакты')]")
    CURRENT_REGION = (By.XPATH, "//span[contains(@class, 'sbis_ru-Region-Chooser__text')]")
    KAMCHATKA_REGION = (By.XPATH, "//span[contains(text(), '41 Камчатский край')]")
    TENSOR_BANNER = (By.XPATH, "//a[contains(@href, 'tensor.ru')]//img")
    MORE_OFFICES_BUTTON = (By.XPATH, "//span[contains(text(), 'Ещё')]")
    DOWNLOAD_LOCAL_VERSIONS = (By.XPATH, "//a[contains(text(), 'Скачать локальные версии')]")
    CORPORATE_MODE_BUTTON = (By.XPATH, "//span[contains(@class, 'controls-Spoiler__title-caption-text') and contains(text(), 'Корпоративный режим установки')]")
    CORPORATE_DOWNLOAD_LINK = (By.XPATH, "//a[contains(@href, 'nmh-transport-setup.msi') and contains(@class, 'sbis_ru-DownloadNew-loadLink__link')]")

    def open(self):
        """Открыть главную страницу Saby.ru"""
        self.driver.get("https://saby.ru")
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CONTACTS_LINK)
        )
    
    def go_to_contacts(self):
        """Перейти в раздел контактов"""
        self.click_element(self.CONTACTS_LINK)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CURRENT_REGION)
        )
    
    def get_current_region(self):
        """Получить название текущего региона"""
        element = self.find_element(self.CURRENT_REGION)
        return element.text
    
    def change_region_to_kamchatka(self):
        """Сменить регион на Камчатский край"""
        self.click_element(self.CURRENT_REGION)
        self.click_element(self.KAMCHATKA_REGION)
        
        # Ждем обновления региона
        WebDriverWait(self.driver, 10).until(
            lambda driver: "Камчат" in self.get_current_region()
        )
    
    def click_tensor_banner(self):
        """Кликнуть на баннер Tensor"""
        self.click_element(self.TENSOR_BANNER)
    
    def switch_to_new_tab(self):
        """Переключиться на новую вкладку"""
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[1])
            return True
        return False

    def go_to_download_local_versions(self):
        """Перейти к разделу скачивания локальных версий"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        
        download_link = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.DOWNLOAD_LOCAL_VERSIONS)
        )
        download_link.click()
        
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CORPORATE_MODE_BUTTON)
        )

    def open_corporate_mode(self):
        """Открыть раздел корпоративного режима установки"""
        corporate_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CORPORATE_MODE_BUTTON)
        )
            
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", corporate_button)
        corporate_button.click()
            
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CORPORATE_DOWNLOAD_LINK)
        )

    def get_corporate_download_info(self):
        """Получить URL и текст ссылки для скачивания файла"""
        msi_link = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CORPORATE_DOWNLOAD_LINK)
        )
        download_url = msi_link.get_attribute('href')
        link_text = msi_link.text
        
        if not download_url:
            raise ValueError("URL для скачивания не найден")
            
        return download_url, link_text
    def download_file(self, url, download_dir):
        """Скачать файл по указанному URL в указанную директорию"""
        if not url:
            raise ValueError("URL не может быть пустым")
        if not download_dir:
            raise ValueError("Директория загрузки не может быть пустой")
        
        os.makedirs(download_dir, exist_ok=True)
        
        filename = "nmh-transport-setup.msi"
        file_path = os.path.join(download_dir, filename)
        
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, stream=True, timeout=60, headers=headers, verify=False)
        response.raise_for_status()
        
        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        
        if not os.path.exists(file_path):
            raise Exception(f"Файл не был создан по пути: {file_path}")
        
        file_size = self.get_file_size_mb(file_path)
        logger.info(f"Файл успешно скачан в: {file_path}, размер: {file_size} MB")
        return file_path
        
        
    def get_file_size_mb(self, file_path):
        """Получить размер файла в МБ"""
        size_bytes = os.path.getsize(file_path)
        return round(size_bytes / (1024 * 1024), 2)