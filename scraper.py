import requests
from bs4 import BeautifulSoup

url = "https://github.com/trending"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

repositories = soup.select("article h2 a")

print("GitHub Trending Repositories:\n")

for repo in repositories:
    name = repo.get_text(" ", strip=True)
    print(name)