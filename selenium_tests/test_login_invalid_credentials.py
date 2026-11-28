from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By


options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

try:
    # Maximize the browser window and open the website
    driver.maximize_window()
    driver.get("http://localhost:3000/")
    sleep(5)

    # Click on the login button to navigate to the login page
    driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
    sleep(5)

    # Enter invalid username in the username field
    driver.find_element(By.ID, "username").send_keys("avatarkorraisthebest")
    sleep(5)

    # Enter invalid password in the password field
    driver.find_element(By.ID, "password").send_keys("truth123$$$")
    sleep(5)

    # Find login button and click it
    driver.find_element(By.ID, "loginbutton").click()
    sleep(5)

    # Verify that the user remains on the login page after entering invalid credentials
    assert driver.current_url == "http://localhost:3000/login", \
        "Test failed: User did not remain on the login page."

finally:
    # Close the browser after the test is complete
    driver.quit()