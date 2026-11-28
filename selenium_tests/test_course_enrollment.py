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

    # -------------------------------------------- Login Begun --------------------------------------------------
    # Click on the login button to navigate to the login page
    driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
    sleep(5)

    # Enter valid username in the username field
    driver.find_element(By.ID, "username").send_keys("divinenyamadi")
    sleep(2)

    # Enter valid password in the password field
    driver.find_element(By.ID, "password").send_keys("Man129$$$")
    sleep(2)

    # Find login button and click it
    driver.find_element(By.ID, "loginbutton").click()
    sleep(5)

    # -------------------------------------------- Login Ended --------------------------------------------------
    # ------------------------------------------ Enrollment Begun ------------------------------------------------

    # Verify that the user is redirected to the courses page after a successful login
    assert driver.current_url == "http://localhost:3000/courses", \
        "Test failed: User was not redirected to the courses page."
    sleep (5)

    # Find the Web Development course card and enroll in the course
    course_card_one = driver.find_element(
        By.XPATH,
        "//div[contains(@class, 'course-card')][.//h3[text()='Web Development']][.//button[contains(@class, 'enroll-btn')]]"
    )
    sleep (3)
    course_card_one.find_element(By.CLASS_NAME, "enroll-btn").click()
    sleep (1)

    # Find the Object Oriented Programming course card and enroll in the course
    course_card_two = driver.find_element(
        By.XPATH,
        "//div[contains(@class, 'course-card')][.//h3[text()='Object Oriented Programming']][.//button[contains(@class, 'enroll-btn')]]"
    )
    sleep (3)
    course_card_two.find_element(By.CLASS_NAME, "enroll-btn").click()
    sleep (1)

    # Find the Introduction to C and C++ course card and enroll in the course
    course_card_three = driver.find_element(
        By.XPATH,
        "//div[contains(@class, 'course-card')][.//h3[text()='Introduction to C and C++']][.//button[contains(@class, 'enroll-btn')]]"
    )
    sleep (3)
    course_card_three.find_element(By.CLASS_NAME, "enroll-btn").click()
    
    sleep(2)
    # ------------------------------------------ Enrollment Ended ------------------------------------------------
    # ----------------------------------------- Verification Begun -----------------------------------------------
    assert driver.find_element(
        By.XPATH,
        "//section[contains(@class, 'enrolled-section')]//div[contains(@class, 'course-card')][.//h3[text()='Web Development']]"
    )

    assert driver.find_element(
        By.XPATH,
        "//section[contains(@class, 'enrolled-section')]//div[contains(@class, 'course-card')][.//h3[text()='Object Oriented Programming']]"
    )

    assert driver.find_element(
        By.XPATH,
        "//section[contains(@class, 'enrolled-section')]//div[contains(@class, 'course-card')][.//h3[text()='Introduction to C and C++']]"
    )

    # Verify that the total credit hours are correct
    credit_hours = driver.find_element(
        By.XPATH,
        "//section[contains(@class, 'enrolled-section')]//p[strong[contains(text(), 'Total Credit Hours:')]]"
    ).text

    assert "54" in credit_hours, \
        "Test failed: Total credit hours are incorrect."
    sleep(5)
    # ----------------------------------------- Verification Ended -----------------------------------------------

finally:
    # Close the browser after the test is complete
    driver.quit()