import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

USERNAME = "testuser7890"
PASSWORD = "Test@1234"

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def js_click(driver, element):
    driver.execute_script("arguments[0].click();", element)

def test_bookstore(driver):
    wait = WebDriverWait(driver, 15)

    # Step 1 - Go to demoqa.com
    driver.get("https://demoqa.com/")
    time.sleep(2)

    # Step 2 - Click Book Store Application
    book_store = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//h5[text()='Book Store Application']")))
    js_click(driver, book_store)
    time.sleep(2)

    # Step 3 - Click Login
    login_btn = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//span[text()='Login']")))
    js_click(driver, login_btn)
    time.sleep(2)

    # Step 4 - Enter credentials
    driver.find_element(By.ID, "userName").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    js_click(driver, driver.find_element(By.ID, "login"))
    time.sleep(3)

    # Step 5 - Validate username and logout button
    username_label = wait.until(EC.visibility_of_element_located(
        (By.ID, "userName-value")))
    assert username_label.text == USERNAME, "Username mismatch!"
    print(f"\n✅ Logged in as: {username_label.text}")

    logout_btn = driver.find_element(By.ID, "submit")
    assert logout_btn.is_displayed(), "Logout button not visible!"
    print("✅ Logout button is visible!")

    # Step 6 - Click Book Store
    book_store_btn = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//span[text()='Book Store']")))
    js_click(driver, book_store_btn)
    time.sleep(2)

    # Step 7 - Search for book
    search_box = wait.until(EC.visibility_of_element_located(
        (By.ID, "searchBox")))
    search_box.send_keys("Learning JavaScript Design Patterns")
    time.sleep(2)

    # Step 8 - Validate search result
    book_title = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//a[contains(text(),'Learning JavaScript Design Patterns')]")))
    assert "Learning JavaScript Design Patterns" in book_title.text
    print(f"✅ Book found: {book_title.text}")

    # Step 9 - Click on book and get details
    js_click(driver, book_title)
    time.sleep(3)

    title = driver.find_element(By.XPATH, "//div[.//label[contains(text(),'Title')]]/following-sibling::div[1]").text
    author = driver.find_element(By.XPATH, "//div[.//label[contains(text(),'Author')]]/following-sibling::div[1]").text
    publisher = driver.find_element(By.XPATH, "//div[.//label[contains(text(),'Publisher')]]/following-sibling::div[1]").text

    print(f"\n📚 Book Details:")
    print(f"Title: {title}")
    print(f"Author: {author}")
    print(f"Publisher: {publisher}")

    # Step 10 - Save to file
    with open("book_details.txt", "w") as f:
        f.write(f"Title: {title}\n")
        f.write(f"Author: {author}\n")
        f.write(f"Publisher: {publisher}\n")
    print("✅ Book details saved to book_details.txt")

    # Step 11 - Logout
    driver.get("https://demoqa.com/login")
    time.sleep(2)
    logout = wait.until(EC.presence_of_element_located((By.ID, "submit")))
    js_click(driver, logout)
    print("✅ Logged out successfully!")