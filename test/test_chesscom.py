"""Tests for src.chesscom.py"""

from unittest.mock import patch

from src.chesscom import get_game, get_latest_game

FAKE_ARCHIVES = ["https://api.chess.com/pub/player/fakeuser_1/games/2025/11"]
FAKE_GAMES = [
    {
        "url": "https://www.chess.com/game/live/1234",
        "pgn": "1. e4 e5",
        "time_control": "1234",
        "end_time": 1234,
        "rated": True,
        "tcn": "1a2b3c",
        "uuid": "1a2b3c",
        "initial_setup": "1a2b3c",
        "fen": "1a2b3c",
        "time_class": "blitz",
        "rules": "chess",
        "white": {
            "rating": 123,
            "result": "win",
            "@id": "https://api.chess.com/pub/player/fakeuser_1",
            "username": "fakeuser_1",
            "uuid": "1a2b3c",
        },
        "black": {
            "rating": 123,
            "result": "resigned",
            "@id": "https://api.chess.com/pub/player/fakeuser_2",
            "username": "fakeuser_2",
            "uuid": "1a2b3c",
        },
        "eco": "https://www.chess.com/openings/opening_name",
    }
]


@patch("src.chesscom.get_list_of_monthly_archives")
@patch("src.chesscom.get_complete_monthly_archives")
def test_get_latest_game(mock_complete, mock_list):
    """Test of get_latest_game function.
    Mocks are used so that following function(s) return predefined values:
    - get_complete_monthly_archives
    - get_list_of_monthly_archives

    Args:
        mock_complete (unittest.mock.MagicMock): Mock for get_complete_monthly_archives.
        mock_list (unittest.mock.MagicMock): Mock for get_list_of_monthly_archives.
    """
    mock_complete.return_value = FAKE_GAMES
    mock_list.return_value = FAKE_ARCHIVES

    game = get_latest_game("fakeuser_1")
    assert game["url"] == FAKE_GAMES[0]["url"]


@patch("src.chesscom.get_list_of_monthly_archives")
@patch("src.chesscom.get_complete_monthly_archives")
def test_get_game(mock_complete, mock_list):
    """Test of get_game function.
    Mocks are used so that following function(s) return predefined values:
    - get_complete_monthly_archives
    - get_list_of_monthly_archives

    Args:
        mock_complete (unittest.mock.MagicMock): Mock for get_complete_monthly_archives.
        mock_list (unittest.mock.MagicMock): Mock for get_list_of_monthly_archives.
    """
    mock_complete.return_value = FAKE_GAMES
    mock_list.return_value = FAKE_ARCHIVES

    game = get_game("fakeuser_1", "1234")
    assert game["url"] == "https://www.chess.com/game/live/1234"
