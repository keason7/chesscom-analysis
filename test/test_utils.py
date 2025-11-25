"""Tests for src.utils.py"""

import argparse

import pytest

from src.utils import check_args, extract_id, extract_ym


def test_extract_ym():
    """Test of extract_ym function."""
    url = "https://www.chess.com/games/2025/11"
    year, month = extract_ym(url)

    assert year == 2025
    assert month == 11


def test_extract_id():
    """Test of extract_id function."""
    url = "https://www.chess.com/game/live/12345"
    game_id = extract_id(url)

    assert game_id == "12345"


def test_check_args_multiple():
    """Test check_args function with more than one argument not set as False."""
    parser = argparse.ArgumentParser()
    args = argparse.Namespace(latest=True, id_game="1234")

    with pytest.raises(ValueError):
        check_args(parser, args)


def test_check_args_false():
    """Test check_args function with all arguments set as False."""
    parser = argparse.ArgumentParser()
    args = argparse.Namespace(latest=False, id_game=False)

    with pytest.raises(SystemExit):
        check_args(parser, args)
