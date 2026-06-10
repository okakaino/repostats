import sys

from repostats.api import fetch_user_repos, UserNotFoundError, GitHubError
from repostats.stats import compute_stats
from repostats.display import format_summary

from repostats.cache import (load_cache, save_cache)

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: repostats <username>")
        sys.exit(1)

    username = sys.argv[1]

    marker = ''

    cache = load_cache()

    if username in cache:
        result = cache[username]
        marker = '(from cache)'

    else:
        try:
            repos = fetch_user_repos(username=username)
            result = compute_stats(repos=repos)
            cache[username] = result
            save_cache(cache=cache)
            marker = '(fetched live)'
        except UserNotFoundError:
            print(f"Error: Github user '{username}' not found.")
            sys.exit(1)
        except GitHubError as e:
            print(f"Error: {e}")
            sys.exit(1)

    output = format_summary(username=username, stats=result)
    print(output)
    print(marker)

    