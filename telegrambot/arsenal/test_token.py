import requests
import sys

TOKEN = "8776126383:AAHy9_ipracKJeA4riPBlcC6bFYLmnMe2oQ"
url = f"https://api.telegram.org/bot{TOKEN}/getMe"

try:
    response = requests.get(url)
    print(response.json())
except Exception as e:
    print(f"Error: {e}")
