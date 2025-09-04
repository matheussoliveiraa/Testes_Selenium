from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def test_login_theinternet():
    driver = webdriver.Chrome(ChromeDriverManager().install())
    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    mensagem = driver.find_element(By.ID, "flash").text
    assert "You logged into a secure area!" in mensagem
    driver.quit()
