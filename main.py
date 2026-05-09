from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def main():
    service = Service("C:\\chromedriver-win64\\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    driver.get("https://the-internet.herokuapp.com/login")

    # Login
    username = driver.find_element(By.ID, "username")
    username.clear()
    username.send_keys("tomsmith")

    password = driver.find_element(By.ID, "password")
    password.clear()
    password.send_keys("SuperSecretPassword!")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Esperar mensaje de éxito
    msg = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    print("Login message:", msg.text.strip())

    # Logout
    logout_btn = driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius")
    logout_btn.click()
    print("Logged out successfully!")

    driver.quit()

if __name__ == "__main__":
    main()
