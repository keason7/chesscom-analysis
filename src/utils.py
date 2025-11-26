"""Utillity functions."""

import re
import webbrowser


def check_args(parser, args):
    """Check user arguments validity.

    Args:
        parser (argparse.ArgumentParser): Arguments parser.
        args (argparse.Namespace): Arguments.

    Raises:
        ValueError: Maximum number of arguments=1.
    """
    # [(arg1, value1), (arg2, value2), ...]
    args_list = list(vars(args).items())
    # [value1, value2, ...]
    args_values = [arg[1] for arg in args_list]

    # all args are False, show help
    if all(value is False for value in args_values):
        parser.parse_args(["-h"])

    # check if user launch more than one command at once
    n_args_not_none = sum(value is not False for value in args_values)

    if n_args_not_none > 1:
        raise ValueError(f"Maximum number of arguments=1, but found {n_args_not_none}")


def extract_ym(url):
    """Extract year and month from an url.

    Args:
        url (str): Input url.

    Returns:
        tuple: Year and month in (year, month) format.
    """
    # search for /games/YYYY/MM in url
    m = re.search(r"/games/(\d{4})/(\d{2})", url)
    # return (YYYY, MM) as (int, int)
    return (int(m.group(1)), int(m.group(2)))


def extract_id(url):
    """Extract game ID from url.

    Args:
        url (str): Input url.

    Returns:
        str: Game ID.
    """
    # example: https://www.chess.com/game/live/1234
    return url.split("/")[-1]


def get_player_board_side(username, game):
    """Fetch board side for query player.

    Args:
        username (str): Player name.
        game (dict): Chesscom game

    Raises:
        ValueError: Player not found in game metadatas.

    Returns:
        str: Board side.
    """
    if username.lower() == game["black"]["username"].lower():
        return "black"

    elif username.lower() == game["white"]["username"].lower():
        return "white"

    else:
        raise ValueError("Player not found in game metadatas.")


def open_game_analysis(url):
    """Open Lichess game analysis on user browser.

    Args:
        url (str): Input url.
    """
    # try to open new tab
    try:
        webbrowser.get("firefox").open_new_tab(url)

    # print url for headless docker, so the url can be opened with xargs xdg-open or similar
    except webbrowser.Error:
        print(url)
