from src.repostats.cli import main
from src.repostats.api import fetch_user_repos
from src.repostats.stats import compute_stats

results = fetch_user_repos('torvalds')

key = lambda x: x['stargazers_count']

print(key)