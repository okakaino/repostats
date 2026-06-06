import requests

def fetch_user_repos(username: str) -> list[dict]:
    """Fetch a user's public repositories from the GitHub API."""

    base_url = f'https://api.github.com/users/{username}/repos'

    r = requests.get(base_url, timeout=10)
    r.raise_for_status()

    return r.json()
