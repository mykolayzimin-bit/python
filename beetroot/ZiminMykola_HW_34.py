# Task1

import requests
import json
from pprint import pprint
from bs4 import BeautifulSoup

urls = ["https://www.wikipedia.org/robots.txt", "https://www.github.com/robots.txt", "https://www.python.org/robots.txt"]
header = {'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'}
for url in urls:
    data = requests.get(url, headers = header)
    site_name = url.split("//")[1].split("/")[0].replace("www.", "").split(".")[0]
    file_name = f"{site_name}_robots.txt"
    robot_text = data.text
    with open(file_name, 'w', encoding = 'utf-8') as file:
        file.write(robot_text)
        
# Task2

topic = "python"
url = "https://hn.algolia.com/api/v1/search"
params = {
    "tags": "comment",
    "query": topic,
    "hitsPerPage": 100
}

response = requests.get(url, params=params)
raw_list = sorted(response.json()['hits'], key=lambda u: u["created_at_i"])
clean_comments = []

for comment in raw_list:
    clean_comments.append({'author':comment.get('author'), 'created_at':comment.get('created_at'), 'comment_text':BeautifulSoup(comment.get('comment_text')or'', "html.parser").get_text(separator=" ")})

with open('python_comments.json', 'w', encoding='utf-8') as file:
    json.dump(clean_comments, file, indent=4, ensure_ascii=False)
    
# Task 3

city_name = input("What is your City? ").strip()
url = f"https://wttr.in/{city_name}"
params = {"format": "j1"}
response = requests.get(url, params=params)
data = response.json()
current = data['current_condition'][0]
description = current['weatherDesc'][0]['value'].strip()

print(f"\nWeather in {city_name.capitalize()}:")
print(f"Condition: {description}")
print(f"Temperature: {current['temp_C']}°C (feels like {current['FeelsLikeC']}°C)")
print(f"Humidity: {current['humidity']}%")
print(f"Wind: {current['windspeedKmph']} km/h")