import requests

url = "https://jsearch.p.rapidapi.com/search"

querystring = {
    "query": "Data Scientist in India",
    "page": "1",
    "num_pages": "1"
}

headers = {
    "X-RapidAPI-Key": "0bfd6352a5msh709a5319373f24bp18bb3djsnefa3fd114a68",
    "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

print("Status Code:", response.status_code)
print("Response:", response.text[:500])