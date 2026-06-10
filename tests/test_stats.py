from repostats.stats import (
    total_stars,
    top_language,
    most_starred_repo,
    compute_stats
    )

def make_repo(name='repo', stars=0, language=None):
    return {
        'name': name,
        'stargazers_count': stars,
        'language': language
    }

repo_a = make_repo('a', 10, 'C')
repo_b = make_repo('b', 5, 'Python')
repo_c = make_repo('c', 8, 'Python')
repo_d = make_repo('d', 0, None)
repo_e = make_repo('e', 6, None)
repo_f = make_repo('f', 9)

def test_total_stars_sums_all_repos():
    repos = [repo_a, repo_b]

    assert total_stars(repos) == 15

def test_top_language():
    repos1 = [repo_a, repo_b, repo_c]
    repos2 = [repo_d, repo_e, repo_f]
    repos3 = []

    assert top_language(repos=repos1) == 'Python'
    assert top_language(repos=repos2) is None
    assert top_language(repos=repos3) is None

def test_most_starred_repo():
    repos1 = [repo_a, repo_b, repo_c]
    repos2 = []

    assert most_starred_repo(repos=repos1) == repo_a
    assert most_starred_repo(repos=repos2) is None

def test_compute_stats():
    repos = [repo_a, repo_b, repo_c, repo_d, repo_e, repo_f]

    assert compute_stats(repos=repos) == {
        'total_stars': 38,
        'top_language': 'Python',
        'most_starred': { 'name': repo_a['name'], 'stars': repo_a['stargazers_count']}
    }