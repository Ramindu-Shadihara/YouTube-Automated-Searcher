import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. User Input
search_query = input("Search YouTube for: ")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    driver.get("https://www.youtube.com")
    wait = WebDriverWait(driver, 10)

    # Handle Cookie Popup (if it exists)
    try:
        accept = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Accept the use of cookies and other data for the purposes described']")))
        accept.click()
    except:
        pass

    # 2. Perform Search
    search_bar = wait.until(EC.presence_of_element_located((By.NAME, "search_query")))
    search_bar.send_keys(search_query + Keys.ENTER)

    # 3. Wait for the list of videos to appear
    # We use a CSS Selector that targets the video title links specifically
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a#video-title")))
    video_elements = driver.find_elements(By.CSS_SELECTOR, "a#video-title")[:10]

    # 4. Display the top 10 to the user
    print(f"\n--- Top 10 Results for '{search_query}' ---")
    for i, video in enumerate(video_elements):
        print(f"[{i+1}] {video.get_attribute('title')}")

    # 5. User selects a number
    choice = int(input("\nEnter the number of the video you want to play (1-10): "))
    selected_video = video_elements[choice - 1]

    # 6. Navigate and Play
    print(f"\nOpening: {selected_video.get_attribute('title')}...")
    
    # Sometimes YouTube's overlay blocks a normal .click(), so we use JavaScript to click
    driver.execute_script("arguments[0].click();", selected_video)

    # Let it play for a while!
    time.sleep(20)

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    driver.quit()