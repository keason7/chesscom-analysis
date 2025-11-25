import argparse
import os

from dotenv import load_dotenv

from chesscom import get_game, get_latest_game
from lichess import post_game
from utils import check_args, open_game_analysis


def main(arguments):
    chesscom_game = None
    load_dotenv()

    if arguments.latest is not False:
        chesscom_game = get_latest_game(os.environ.get("CHESSCOM_USERNAME"))

    if arguments.id_game is not False:
        chesscom_game = get_game(os.environ.get("CHESSCOM_USERNAME"), arguments.id_game)

    if chesscom_game is None:
        raise ValueError(f"Input game ID {arguments.id_game} not found.")

    lichess_game = post_game(chesscom_game["pgn"], os.environ.get("API_TOKEN_LICHESS"))
    open_game_analysis(lichess_game["url"])


def cli():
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
    main(args)


if __name__ == "__main__":
    cli()
