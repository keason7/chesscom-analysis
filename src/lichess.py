"""Lichess api function."""

import requests


def post_game(pgn, api_token, timeout=10):
    """Import a game in PGN format to Lichess.

    Args:
        pgn (str): Game details in PGN format.
        api_token (str): Lichess API token.
        timeout (int, optional): Query timeout. Defaults to 10.

    Returns:
        dict: Post response.
    """
    return requests.post(
        "https://lichess.org/api/import",
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Bearer {api_token}",
        },
        data={"pgn": pgn},
        timeout=timeout,
    ).json()
