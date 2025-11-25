import re
import webbrowser


def check_args(parser, args):
    # [(arg1, value1), (arg2, value2), ...]
    args_list = list(vars(args).items())
    # [value1, value2, ...]
    args_values = [arg[1] for arg in args_list]

    # all args are None, show help
    if all(value is False for value in args_values):
        parser.parse_args(["-h"])

    # check if user launch more than one command at once
    n_args_not_none = sum(value is not False for value in args_values)

    if n_args_not_none > 1:
        raise ValueError(f"Maximum number of arguments=1, but found {n_args_not_none}")


def extract_ym(url):
    m = re.search(r"/games/(\d{4})/(\d{2})", url)
    return (int(m.group(1)), int(m.group(2)))


def extract_id(url):
    return url.split("/")[-1]


def open_game_analysis(url):

    try:
        webbrowser.get("firefox").open_new_tab(url)
    except Exception:
        print(url)
    # webbrowser.get("firefox").open_new_tab(url)
