import requests
from bs4 import BeautifulSoup
import lxml


import csv
from time import sleep

#Терминал с utf-8
import sys
sys.stdout.reconfigure(encoding="utf-8")




# url = "/ru/education/students/news/14770/"


# news_url = "/ru/education/students/news/14779/"



# soup = BeautifulSoup(ask.text, "lxml")


#new = soup.find("div", class_="accent")

for i in range(14780, 1, -1):
    sleep(1)

    url = "https://news.itmo.ru" + f"/ru/education/students/news/{i}/"
    try :
        ask = requests.get(url)
    except requests.exceptions.ConnectTimeout:
        print("Stop")
        sleep(10)
        ask = requests.get(url)
        continue

    soup = BeautifulSoup(ask.text, "lxml")

    if "404" in soup.find("title").get_text():
        pass
    else :
        title = soup.find("title").get_text()


        timef = soup.find("section", class_ = "splitter").find("article").find("time").get("datetime")
        print(timef)

        with open("news.csv", "a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
            writer.writerow([i, title, timef, url]) 






# with open("output.html", "w", encoding="utf-8") as f:
#     f.write(soup.prettify())