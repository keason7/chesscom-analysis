import re


def extract_ym(url):
    m = re.search(r"/games/(\d{4})/(\d{2})", url)
    return (int(m.group(1)), int(m.group(2)))


def extract_id(url):
    return url.split("/")[-1]
