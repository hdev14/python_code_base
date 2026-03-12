import requests

class GithubGateway:
  base_url = "https://api.github.com"

  def get_user_by_username(self, username):
    response = requests.get(f"{self.base_url}/users/{username}")

    if response.status_code == 404:
      return None
    
    if response.status_code == 200:
      return response.json()
    
    raise Exception(f"Error fetching user: {response.status_code} - {response.text}")