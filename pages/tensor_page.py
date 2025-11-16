from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class TensorPage(BasePage):
    """Страница Tensor.ru"""
    
    POWER_IN_PEOPLE_BLOCK = (By.XPATH, "//*[contains(text(), 'Сила в людях')]")
    ABOUT_LINK = (By.XPATH, "//*[contains(text(), 'Сила в людях')]/following::a[contains(text(), 'Подробнее')][1]")
    WORKING_SECTION = (By.XPATH, "//h2[contains(text(), 'Работаем')]")
    WORKING_IMAGES = (By.CSS_SELECTOR, "img.tensor_ru-About__block3-image")

    def is_power_in_people_block_present(self):
        """Проверить наличие блока 'Сила в людях'"""
        return len(self.find_elements(self.POWER_IN_PEOPLE_BLOCK)) > 0
    
    def go_to_about_page(self):
        """Перейти на страницу 'О компании'"""
        power_block = self.find_element(self.POWER_IN_PEOPLE_BLOCK)
        self.driver.execute_script("arguments[0].scrollIntoView();", power_block)
        
        about_link = self.find_element(self.ABOUT_LINK)
        about_link.click()

        return self.wait_for_url("https://tensor.ru/about", contains=True)
    
    def check_working_images_dimensions(self):
        """Проверить одинаковость размеров изображений в блоке 'Работаем'"""
        try:
            # Ждем появления секции "Работаем"
            working_section = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.WORKING_SECTION)
            )
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", working_section)
            
            # Ждем появления изображений и обновляем поиск элементов
            images = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.WORKING_IMAGES)
            )
            
            if len(images) < 2:
                return False
            
            # Собираем размеры сразу, чтобы избежать StaleElementReference
            dimensions = []
            for img in images:
                dimensions.append({
                    'width': img.size['width'],
                    'height': img.size['height']
                })
            
            # Проверяем одинаковость размеров
            first_width = dimensions[0]['width']
            first_height = dimensions[0]['height']
            
            for dim in dimensions[1:]:
                if dim['width'] != first_width or dim['height'] != first_height:
                    return False
            

            return True
            

        except Exception as e:
            print(f"Ошибка при проверке изображений: {e}")
            return False