from collections import Counter

def total_stars(repos: list[dict]) -> int:
    """Sum of stargazers across all repos."""

    return sum(repo['stargazers_count'] for repo in repos)


def top_language(repos: list[dict]) -> str | None:
    """The most common primary language across repos."""

    langs = [repo['language'] for repo in repos if repo['language']]

    if not langs:
        return None
    
    return Counter(langs).most_common(1)[0][0]

def most_starred_repo(repos: list[dict]) -> dict | None:
    """The single repo with the most stars."""

    if repos:
        return max(repos, key=lambda x: x['stargazers_count'])
    
    return None

def compute_stats(repos: list[dict]) -> dict:
    """Combine all stats into one summary dict."""
 
    top = most_starred_repo(repos=repos)

    return {
        'total_stars': total_stars(repos=repos),
        'top_language': top_language(repos=repos),
        'most_starred': { 'name': top['name'], 'stars': top['stargazers_count']} if top else None
    }