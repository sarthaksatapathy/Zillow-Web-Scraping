import time
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# ----------------------------------
# CONFIG
# ----------------------------------
ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"
GOOGLE_FORM_URL = "YOUR_GOOGLE_FORM_LINK_HERE"

# ----------------------------------
# SCRAPE DATA (BEAUTIFULSOUP)
# ----------------------------------
response = requests.get(ZILLOW_URL)
soup = BeautifulSoup(response.text, "html.parser")

# Get all property links
links = [
    link.get("href")
    for link in soup.select(".StyledPropertyCardDataArea a")
    if link.get("href")
]

# Get all prices (cleaned)
prices = []
for price in soup.select(".PropertyCardWrapper span"):
    text = price.get_text()
    if "$" in text:
        clean_price = (
            text.replace("+", "")
                .replace("/mo", "")
                .strip()
        )
        prices.append(clean_price)

# Get all addresses (cleaned)
addresses = [
    address.get_text()
    .replace("|", "")
    .replace("\n", "")
    .strip()
    for address in soup.select("address")
]

# ----------------------------------
# SELENIUM: FILL GOOGLE FORM
# ----------------------------------
driver = webdriver.Chrome()
driver.get(GOOGLE_FORM_URL)

for i in range(len(links)):
    time.sleep(2)

    input_fields = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

    input_fields[0].send_keys(addresses[i])
    input_fields[1].send_keys(prices[i])
    input_fields[2].send_keys(links[i])

    submit_button = driver.find_element(By.XPATH, "//span[text()='Submit']")
    submit_button.click()

    time.sleep(2)
    driver.get(GOOGLE_FORM_URL)

driver.quit()

print(" All listings submitted successfully!")
