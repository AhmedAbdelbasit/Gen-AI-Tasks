import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GITHUB_TOKEN")
BASE_URL = os.getenv("GITHUB_BASE_URL")
USERNAME = os.getenv("GITHUB_USERNAME")

def main():
    client = REST_Client(BASE_URL, USERNAME)
    
    client.print_user_info()
    user_data = client.parse_user_info()
    print(user_data['public_repos'])
    
    try:
        repo_names = REST_Client.get_public_repos(USERNAME, API_KEY)
        print(f"Public repositories for '{USERNAME}' ({len(repo_names)}):")
        for name in repo_names:
            print(f"- {name}")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error occurred: {err}")
    except requests.exceptions.RequestException as err:
        print(f"Network error occurred: {err}")
    
    
class REST_Client:

    def __init__(self, base_url, username):
        self.base_url = base_url
        self.username = username
        
    def print_user_info(self):
        url = f"{self.base_url}/users/{self.username}"
        response = requests.get(url, timeout=10)
        print(response)
        
    def parse_user_info(self):
        url = f"{self.base_url}/users/{self.username}"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data
        else:
            print("Failed with status:", response.status_code)
        
    def get_public_repos(username: str, token: str | None = None) -> list[str]:
        url = f"https://api.github.com/users/{username}/repos"
        headers = {"Accept": "application/vnd.github+json"}

        if token:
            headers["Authorization"] = f"Bearer {token}"

        params = {"per_page": 100, "sort": "updated"}

        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()

        repos = response.json()
        return [repo["name"] for repo in repos]
        
        
    def __del__(self):
        print("killed")

main()
    
        
        


