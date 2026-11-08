"""Check built local pages and assets, including fragment targets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys

root = Path(__file__).resolve().parents[1] / 'public'
if not (root / 'index.html').exists():
    sys.exit('Build first: hugo --minify')

class Document(HTMLParser):
    def __init__(self, file):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()
        self.feed(file.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs: self.ids.add(attrs['id'])
        for attr in ('href', 'src'):
            if attr in attrs: self.links.append(attrs[attr])

pages = {file.resolve(): Document(file) for file in root.rglob('*.html')}
errors = []
count = 0
for file, page in pages.items():
    for url in page.links:
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc: continue
        target = ((root / unquote(parsed.path).lstrip('/')) if parsed.path.startswith('/') else file.parent / unquote(parsed.path)).resolve() if parsed.path else file
        if target.is_dir(): target /= 'index.html'
        count += 1
        if not target.exists(): errors.append(f'{file.relative_to(root)}: missing {url}')
        elif parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
            errors.append(f'{file.relative_to(root)}: missing fragment {url}')
print(f'Checked {len(pages)} pages and {count} local references')
for error in errors: print(error)
sys.exit(bool(errors))
