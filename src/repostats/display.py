def format_summary(username: str, stats: dict) -> str:
    """Build the formatted summary text for a user's stats."""
    if username and stats:
        divider = "─" * 34

        username_line = f"GitHub stats for {username}"

        total_star = f"{'Total stars:':<15}" + f"{stats['total_stars']:,}"

        top_lang = stats['top_language'] if stats['top_language'] else 'none'
        top_lang_line = f"{'Top language:':<15}" + top_lang

        most_starred = f"{stats['most_starred']['name']} ({stats['most_starred']['stars']:,} ⭐)" if stats['most_starred'] else 'none'
        most_starred_line = f"{'Most starred:':<15}" + most_starred

        lines = [divider, username_line, divider, total_star, top_lang_line, most_starred_line, divider]
        output = '\n'.join(lines)

        return output
    
    return ''