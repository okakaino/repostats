import sys

from repostats.api import fetch_user_repos

def main() -> None:
    username = sys.argv[1]

    results = fetch_user_repos(username=username)

    print(results)


    