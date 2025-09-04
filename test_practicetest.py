from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def test_login_practicetest():
    driver = webdriver.Chrome(ChromeDriverManager().install())
    driver.get("https://practicetestautomation.com/practice-test-login/")

    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()

    mensagem = driver.find_element(By.TAG_NAME, "h1").text
    assert "Logged In Successfully" in mensagem
    driver.quit()
