from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))

        self.driver.find_element(By.NAME, "username").clear()
        self.driver.find_element(By.NAME, "password").clear()

        self.driver.find_element(By.NAME, "username").send_keys(username)
        self.driver.find_element(By.NAME, "password").send_keys(password)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[contains(@class,'alert-content-text')]")
            )
        )
        return error.text

    def get_required_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//span[text()='Required']"))
        )
        return error.text
