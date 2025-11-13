from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as Wait

import os
import time
from dotenv import load_dotenv

load_dotenv()
USER = (os.getenv("USER"))
PASSWORD =  (os.getenv("PASSWORD"))
URL = (os.getenv("URL"))

def main():
    option = webdriver.ChromeOptions()
    option.add_argument("--window-size=1920,1080")
    option.add_argument("inc")
    option.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    driver = Chrome(options=option)
    
    ##Login
    driver.get(URL)
    
    time.sleep(1)

    ###Controls
    login_username_input = driver.find_element(By.ID, "LoginPassword_Username")
    login_password_input = driver.find_element(By.ID, "LoginPassword_Password")
    login_submit_button = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[1]/form/div[4]/button")

    ###Flow
    login_username_input.send_keys(USER)
    login_password_input.send_keys(PASSWORD)
    login_submit_button.click()
    
    input("Resuelve el CAPTCHA en el navegador y luego presioná Enter aquí para continuar...")
    time.sleep(2)
    
    ##Security

    ###Controls
    security_answer_button = driver.find_element(By.XPATH, "/html/body/div/div/div/div/form/button[2]")

    ###Flow
    security_answer_button.click()

    time.sleep(2)

    ##Entering platform

    ###Controls
    enter_button = driver.find_element(By.XPATH, "/html/body/div[1]/div/div[2]/div/nav/section/ul/li[7]/a")
    

    ###Flow
    enter_button.click()
    time.sleep(4)

    ###Another control
    enter_platform_button = driver.find_element(By.XPATH, "/html/body/div[22]/div[1]/div[1]/a")

    ###Second flow
    enter_platform_button.click()
    time.sleep(4)

    ##Platform-Navbar

    ###Controls
    personal_data_nav = driver.find_element(By.XPATH, "/html/body/div[1]/div/mcsi-render/nav/a[2]")

    ###Flow
    personal_data_nav.click()

    time.sleep(1)

    ###Another control
    notes_data_nav = driver.find_element(By.XPATH, "/html/body/div[1]/div/mcsi-render/nav/div[2]/a[3]")

    ###Second flow
    notes_data_nav.click()

    time.sleep(6)
    
    ##Notes table

    ###Controls
    notes_data_tables = driver.find_elements(By.CSS_SELECTOR, "table.table.table-striped.table-sm")
    
    notes_data_table = notes_data_tables[3]

    notes_data_rows = notes_data_table.find_elements(By.TAG_NAME, "tr")

    notes = []

    for row in notes_data_rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        data = [c.text.strip() for c in cells]
        notes.append(data)

    driver.quit()

    with open("notes.txt", "w", encoding="utf-8") as file:
        for note in notes:
            row = "|".join(note)
            file.write(row + "\n")

if __name__ == "__main__":
    main()
