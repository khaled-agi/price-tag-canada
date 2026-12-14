"""Assemble index.html from src/page.html, src/events.js and data/data.json."""
import os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
page = open('src/page.html', encoding='utf-8').read()
page = page.replace('__DATA__', open('data/data.json', encoding='utf-8').read())
page = page.replace('__EVENTS__', open('src/events.js', encoding='utf-8').read())
open('index.html', 'w', encoding='utf-8').write(page)
print('wrote index.html', len(page), 'bytes')
