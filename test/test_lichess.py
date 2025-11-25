"""Tests for src.lichess.py"""

from unittest.mock import patch

from src.lichess import post_game


@patch("lichess.requests.post")
def test_post_game(mock_post):
    """Test of post_game function.
    Mocks are used so that following function(s) return predefined values:
    - post_game.requests.post

    Args:
        mock_post (unittest.mock.MagicMock): Mock for post_game.requests.post.
    """
    mock_post.return_value.json.return_value = {"url": "https://lichess.org/abc"}
    result = post_game("1. e4 e5", "FAKE_TOKEN")

    assert result["url"] == "https://lichess.org/abc"
    mock_post.assert_called_once()
