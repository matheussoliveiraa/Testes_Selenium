from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def test_login_orangehrm():
    driver = webdriver.Chrome(ChromeDriverManager().install())
    driver.get("https://opensource-demo.orangehrmlive.com/")

    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    painel = driver.find_element(By.TAG_NAME, "h6").text
    assert "Dashboard" in painel
    driver.quit()
