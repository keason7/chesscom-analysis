"""Main script."""

import argparse
import os

from dotenv import load_dotenv

from chesscom import get_game, get_latest_game
from lichess import post_game
from utils import check_args, get_player_board_side, open_game_analysis


def run(arguments):
    """Run chess.com game within lichess engine.

    Args:
        arguments (argparse.Namespace): Argpaser arguments.

    Raises:
        ValueError: Input game ID not found.
    """
    chesscom_game = None
    # load dotenv file
    load_dotenv()

    # fetch latest game
    if arguments.latest is not False:
        chesscom_game = get_latest_game(os.environ.get("CHESSCOM_USERNAME"))

    # fetch game by id
    if arguments.id_game is not False:
        chesscom_game = get_game(os.environ.get("CHESSCOM_USERNAME"), arguments.id_game)

    # game not found
    if chesscom_game is None:
        raise ValueError(f"Input game ID {arguments.id_game} not found.")

    # fetch player board side
    board_side = get_player_board_side(os.environ.get("CHESSCOM_USERNAME"), chesscom_game)

    # import game in lichess and open it in browser
    lichess_game = post_game(chesscom_game["pgn"], os.environ.get("API_TOKEN_LICHESS"))

    open_game_analysis(lichess_game["url"] + f"/{board_side}")


def cli():
    """Command line entry point."""
    parser = argparse.ArgumentParser(description="Analyse a Chess.com game within Lichess engine.")

    parser.add_argument(
        "-l",
        "--latest",
        action="store_true",
        default=False,
        help="Analyse latest game.",
    )

    parser.add_argument(
        "-i",
        "--id_game",
        type=str,
        default=False,
        help="Analyse a game by it's ID.",
    )

    args = parser.parse_args()

    check_args(parser, args)
    run(args)


if __name__ == "__main__":
    cli()
