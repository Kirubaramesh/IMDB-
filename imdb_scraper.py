from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(
    service=Service(
        ChromeDriverManager().install()
    )
)

driver.get("https://www.imdb.com/chart/top/")

time.sleep(5)

movies = driver.find_elements(
    By.CSS_SELECTOR,
    "li.ipc-metadata-list-summary-item"
)

print("Movies Found:", len(movies))

movie_list = []

for movie in movies:

    lines = movie.text.split("\n")

    if len(lines) >= 4:

        title = lines[1]
        year = lines[2]
        rating = lines[4]

        movie_list.append([title, year, rating])

df = pd.DataFrame(
    movie_list,
    columns=["Title", "Year", "Rating"]
)

df.to_csv(
    "imdb_top_movies.csv",
    index=False
)

print("CSV File Saved Successfully")

driver.quit()