# import requests
# from bs4 import BeautifulSoup
# import csv

# url = "https://quotes.toscrape.com/"

# response = requests.get(url)

# print(response)

# soup = BeautifulSoup(response.text, "html.parser")

# posts = soup.find_all("div", class_="quote")
# print(f"Found {len(posts)} posts")

# with open("tags.csv", "w", newline="",encoding="utf-8" ) as file:
#     writer = csv.writer(file)
#     writer.writerow(["Tags"])

#     for post in posts:

#         tags = post.find_all("a", class_="tag")

#         for t in tags:
#             writer.writerow([t.text])




import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("tags.csv")

plt.figure(figsize=(10,7.5), num=("Tags"))
plt.bar(df["Tags"],df["Tags"], color ="Gray")
plt.xlabel("Tags")
plt.ylabel("Temperature")
plt.title("Quotes")

plt.show()