import requests
API_URL = "https://api.api-ninjas.com/v1/dadjokes"
def get_joke(api_key):
    headers = {"X-Api-Key": api_key}
    response = requests.get(API_URL, headers=headers)
    if response.status_code == requests.codes.ok:
        return response.json()[0]["joke"]
    # Fallback joke if the API request fails
    return "Why don't scientists trust atoms? Because they make up everything!"