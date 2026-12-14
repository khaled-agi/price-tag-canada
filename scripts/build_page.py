import os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
page = open('src/page.html').read()
page = page.replace('__DATA__', open('data/data.json').read())
page = page.replace('__ALL__', open('data/all.json').read())
page = page.replace('__EVENTS__', open('src/events.js').read())
open('index.html', 'w').write(page)
print('index.html', len(page), 'bytes')
