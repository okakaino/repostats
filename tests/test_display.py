from repostats.display import format_summary

torvalds = {
    "name": "torvalds",
    "stats": {
        "total_stars": 248317,
        "top_language": "C",
        "most_starred": {
        "name": "linux",
        "stars": 235957
        }
    }
}
def test_format_summary():
    output1 = format_summary(torvalds['name'], torvalds['stats'])

    assert 'torvalds' in output1
    assert '248,317' in output1
    assert 'linux' in output1

def test_format_summary_empty_user():
    stats = {"total_stars": 0, "top_language": None, "most_starred": None}
    output = format_summary("ghost", stats)
    assert "ghost" in output          # shouldn't crash, should still render