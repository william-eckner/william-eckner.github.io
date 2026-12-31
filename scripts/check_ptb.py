"""Switch the homepage to the dated excerpt if PTB removes the listing."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.request import urlopen

URL = 'https://www.ptb.de/cms/ptb/fachabteilungen/abt4/fb-44/ag-443/mitarbeiter.html'
LIVE = (f'My official contact details are available on the <a href="{URL}">PTB website</a> '
        '(<a href="ptb-archive.html">archived listing</a>).')
ARCHIVED = 'My <a href="ptb-archive.html">archived PTB staff listing</a> dates from December 2026.'


class Directory(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip = True

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = False

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def missing(html):
    page = Directory()
    page.feed(html)
    text = ' '.join(' '.join(page.parts).lower().split())
    if re.search(r'\bwilliam (?:j\.? )?eckner\b|\beckner,? william\b', text):
        return False
    if '4.43' in text and ('wissenschaftliche mitarbeiter' in text or 'scientific staff' in text):
        return True
    raise ValueError('Unrecognized PTB page. Check the listing manually.')


def check(home):
    source = home.read_text()
    if ARCHIVED in source:
        return
    if source.count(LIVE) != 1:
        raise ValueError('Homepage contact wording changed. Review the PTB link.')
    try:
        with urlopen(URL, timeout=30) as response:
            if not missing(response.read().decode('utf-8')):
                return
    except HTTPError as error:
        if error.code not in (404, 410):
            raise
    home.write_text(source.replace(LIVE, ARCHIVED))


if __name__ == '__main__':
    check(Path(__file__).resolve().parents[1] / 'index.html')
