import requests
from requests.exceptions import HTTPError, RequestException

class GitHubError(Exception):
    """Base: something went wrong talking to GitHub."""

class UserNotFoundError(GitHubError):
    """The requested user doesn't exist (404)."""

def fetch_user_repos(username: str) -> list[dict]:
    """Fetch a user's public repositories from the GitHub API."""

    base_url = f'https://api.github.com/users/{username}/repos'

    try:
        r = requests.get(base_url, timeout=10)
        r.raise_for_status()
    
    except HTTPError as http_error:
        if http_error.response.status_code == 404:
            raise UserNotFoundError(username) from http_error
        else:
            raise GitHubError(f'GitHub API returned status {http_error.response.status_code}') from http_error
        
    except RequestException as req_error:
        raise GitHubError("Could not reach GitHub — check your network connection") from req_error

    return r.json()
