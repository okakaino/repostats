import sys

from repostats.api import fetch_user_repos
from repostats.stats import compute_stats

from repostats.cache import (load_cache, save_cache)

def main() -> None:
    username = sys.argv[1]

    cache = load_cache()

    if username in cache:
        result = cache[username]
        print('(from cache)')

    else:
        repos = fetch_user_repos(username=username)
        result = compute_stats(repos=repos)
        cache[username] = result
        save_cache(cache=cache)
        print('(fetched live)')

    print(result)


    