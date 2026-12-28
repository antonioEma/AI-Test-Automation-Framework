from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:
    def __init__(self, driver, url):
        self.driver = driver
        driver.get(url)

    def login(self, username, password):
        self.driver.find_element(By.ID, 'username').send_keys(username)
        self.driver.find_element(By.ID, 'password').send_keys(password)
        try:
            button = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.ID, 'login')))
        except TimeoutException:
            # Experimental fallback; explicitly visible in captured test output.
            print('Primary login locator unavailable; trying form submit button')
            button = self.driver.find_element(By.CSS_SELECTOR, 'form[action="/login"] button[type="submit"]')
        button.click()

    def text(self, element_id):
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.ID, element_id))).text

    def logout(self):
        logout_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, 'logout'))
        )
        logout_button.click()
