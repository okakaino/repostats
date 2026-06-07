import sys

from repostats.api import fetch_user_repos
from repostats.stats import compute_stats

def main() -> None:
    username = sys.argv[1]

    results = fetch_user_repos(username=username)

    print(compute_stats(results))


    