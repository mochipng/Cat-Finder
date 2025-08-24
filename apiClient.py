# Script to make API calls to The Cat API
import requests, os

apiKey = os.getenv("CATAPIKEY")
url = "https://api.thecatapi.com/v1"
headers = {"x-api-key":apiKey}

def getBreeds():
    # get all cat breeds
    fullUrl = f"{url}/breeds"
    response = requests.get(fullUrl, headers=headers)
    # raises error for API request
    response.raise_for_status()
    data = response.json()

    breedMap = {b["name"].lower(): b["id"].lower() for b in data}
    return breedMap

def getCat(breedId):
    # get random cat by breed
    fullUrl = f"{url}/images/search"
    params = {"breed_ids" : breedId}
    response = requests.get(fullUrl, headers=headers, params=params)
    # raises error for API request
    response.raise_for_status()
    data = response.json()
    if not data:
        return None
    return data[0]