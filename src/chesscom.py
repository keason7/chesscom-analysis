import requests

from src.utils import extract_id, extract_ym


def get_complete_monthly_archives(username, month, year, timeout=10):
    headers = requests.get("https://api.chess.com/context/ChessGames.jsonld", timeout=timeout)
    return requests.get(
        f"https://api.chess.com/pub/player/{username}/games/{year}/{month}",
        headers=headers,
        timeout=timeout,
    ).json()["games"]


def get_list_of_monthly_archives(username, timeout=10):
    headers = requests.get("https://api.chess.com/context/GameArchives.jsonld", timeout=timeout)
    return requests.get(
        f"https://api.chess.com/pub/player/{username}/games/archives",
        headers=headers,
        timeout=timeout,
    ).json()["archives"]


def get_latest_game(username):
    archives = get_list_of_monthly_archives(username)[::-1]
    if not archives:
        return None

    year, month = extract_ym(max(archives, key=extract_ym))
    games = get_complete_monthly_archives(username, f"{month:02d}", f"{year:04d}")

    if not games:
        return None

    return max(games, key=lambda d: d["end_time"])


def get_game(username, query_id):
    archives = get_list_of_monthly_archives(username)[::-1]

    for archive in archives:
        year, month = extract_ym(archive)
        games = get_complete_monthly_archives(username, f"{month:02d}", f"{year:04d}")

        for game in games:
            if query_id == extract_id(game["url"]):
                return game

    return None
