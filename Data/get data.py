from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import pandas as pd
import time
import random

driver_path = r"C:\chromedriver\chromedriver.exe"
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("start-maximized")

driver = webdriver.Chrome(options=options)

base_url = "https...="
houses = []

for page in range(1, 101):  # غادي يحاول يجمع حتى 100 صفحة ≈ 2000 إعلان
    driver.get(base_url + str(page))
    time.sleep(random.uniform(2, 4))  # انتظار render ديال JS

    ads = driver.find_elements(By.CSS_SELECTOR, 'li[class*="listingBox"]')
    print(f"Page {page} → found {len(ads)} annonces")

    if len(ads) == 0:
        print("Stopped: no more ads")
        break

    for ad in ads:
        try:
            price = ad.find_element(By.CSS_SELECTOR, 'span[class*="price"]').text
        except:
            price = None
        try:
            area = ad.find_element(By.CSS_SELECTOR, 'span[class*="surface"]').text
        except:
            area = None
        try:
            rooms = ad.find_element(By.CSS_SELECTOR, 'h2').text
        except:
            rooms = None
        try:
            location = ad.find_element(By.CSS_SELECTOR, 'h3').text
        except:
            location = None

        houses.append([area, rooms, location, price])

df = pd.DataFrame(houses, columns=["Area", "Rooms", "Location", "Price_MAD"])
df.to_csv("marrakech_house_prices"".csv", index=False, encoding="utf-8")
print("Done! CSV saved as marrakech_house_r.csv")

driver.quit()