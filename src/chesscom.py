"""Chess.com api functions."""

import requests

from utils import extract_id, extract_ym


def get_complete_monthly_archives(username, month, year, timeout=10):
    """Get user's archived games of a given MM/YYYY.

    Args:
        username (str): Target username.
        month (str): Query month.
        year (str): Query year.
        timeout (int, optional): Query timeout. Defaults to 10.

    Returns:
        list: List of dicts where each dict is a game.
    """
    headers = requests.get("https://api.chess.com/context/ChessGames.jsonld", timeout=timeout)
    return requests.get(
        f"https://api.chess.com/pub/player/{username}/games/{year}/{month}",
        headers=headers,
        timeout=timeout,
    ).json()["games"]


def get_list_of_monthly_archives(username, timeout=10):
    """Get user's available monthly archives.

    Args:
        username (str): Target username.
        timeout (int, optional): Query timeout. Defaults to 10.

    Returns:
        list: List of dicts where each dict is an archive.
    """
    headers = requests.get("https://api.chess.com/context/GameArchives.jsonld", timeout=timeout)
    return requests.get(
        f"https://api.chess.com/pub/player/{username}/games/archives",
        headers=headers,
        timeout=timeout,
    ).json()["archives"]


def get_latest_game(username):
    """Fetch latest game of a given username.

    Args:
        username (str): Target username.

    Returns:
        dict|None: Latest game dict or None if not found.
    """
    # get sorted user's monthly archives
    archives = get_list_of_monthly_archives(username)[::-1]
    if not archives:
        return None

    # get the latest archive and extract month and year of this archive
    year, month = extract_ym(max(archives, key=extract_ym))

    # query games of this archive
    games = get_complete_monthly_archives(username, f"{month:02d}", f"{year:04d}")

    if not games:
        return None

    # return latest game
    return max(games, key=lambda d: d["end_time"])


def get_game(username, query_id):
    """Fetch a game by it's ID.

    Args:
        username (str): Target username.
        query_id (str): Query game ID.

    Returns:
        dict|None: Game dict or None if not found.
    """
    # get sorted user's monthly archives
    archives = get_list_of_monthly_archives(username)[::-1]

    for archive in archives:
        # get games of current archive
        year, month = extract_ym(archive)
        games = get_complete_monthly_archives(username, f"{month:02d}", f"{year:04d}")

        for game in games:
            if query_id == extract_id(game["url"]):
                return game

    return None
