import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

url = "https://www.espn.com/nba/player/gamelog/_/id/3975/year/2025"
headers = {"User-Agent": "Mozilla/5.0"}

html = requests.get(url, headers=headers).text
soup = BeautifulSoup(html, "lxml")


header = soup.select_one("table thead tr")
columns = [h.get_text(strip=True) for h in header.find_all("th")]


three_col_index = next(i for i, col in enumerate(columns) if "3" in col and "PT" in col or "3P" in col)

rows = soup.select("table tbody tr")

three_pointers = []

for row in rows:
    cols = [c.get_text(strip=True) for c in row.find_all("td")]
    if len(cols) == len(columns):
        bad_data = cols[three_col_index]   
        made = int(bad_data.split("-")[0]) 
        three_pointers.append(made)


games = list(range(1, len(three_pointers) + 1))


plt.figure(figsize=(10, 5))
plt.plot(games, three_pointers, marker='o', color='blue')

plt.title("Stephen Curry 3-Point Makes Per Game 24-25 Season")
plt.xlabel("Game Number")
plt.ylabel("3-Point Makes")
plt.grid(True)

plt.show()