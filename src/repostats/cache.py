"""Read and write cached results to disk."""
import json

def load_cache() -> dict:
    """Load the whole cache from cache.json. Return {} if it doesn't exist yet."""
    try:
        with open('cache.json', 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_cache(cache: dict) -> None:
    """Write the whole cache dict to cache.json."""
    with open('cache.json', 'w') as f:
        json.dump(cache, f, indent=2)