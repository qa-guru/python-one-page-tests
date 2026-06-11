from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By


def test_successful_authorization():
    driver = Chrome()

    driver.get("https://qa-guru.github.io/one-page-form/login.html")

    driver.find_element(By.CSS_SELECTOR, "[data-testid=login-input]").send_keys("user1")
    driver.find_element(By.CSS_SELECTOR, "[data-testid=password-input]").send_keys("password1")
    driver.find_element(By.CSS_SELECTOR, "[data-testid=submit-button]").click()

    assert "Welcome, user1!" in driver.find_element(
        By.CSS_SELECTOR, "[data-testid=welcome-message]"
    ).text

    driver.quit()


def test_wrong_password_authorization():
    driver = Chrome()

    driver.get("https://qa-guru.github.io/one-page-form/login.html")

    driver.find_element(By.CSS_SELECTOR, "[data-testid=login-input]").send_keys("user1")
    driver.find_element(By.CSS_SELECTOR, "[data-testid=password-input]").send_keys("WRONG PASSWORD")
    driver.find_element(By.CSS_SELECTOR, "[data-testid=submit-button]").click()

    assert "Wrong login or password" in driver.find_element(
        By.CSS_SELECTOR, "[data-testid=error-message]"
    ).text

    driver.quit()