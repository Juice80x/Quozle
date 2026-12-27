"""Builds index.html from src/. Run: python3 build.py"""
import base64, hashlib, json, pathlib, re
src = pathlib.Path(__file__).parent / 'src'
b64 = lambda name: base64.b64encode((src / name).read_bytes()).decode()
face = lambda family, name, wght: f'@font-face{{font-family:{family};font-weight:{wght};src:url(data:font/woff2;base64,{b64(name)})}}\n'
page = (src / 'game.html').read_text()
page = page.replace('</title>', '</title>\n<link rel="manifest" href="manifest.webmanifest">', 1)
page = re.sub(r'<link rel="apple-touch-icon"[^>]*><link rel="icon"[^>]*>', '<link rel="apple-touch-icon" href="icon.png"><link rel="icon" href="icon.png">', page, count=1)
page = page.replace('</body></html>', '<style>' + face('Lexend', 'lexend.woff2', '100 900') + face('Figtree', 'figtree.woff2', '300 900') + '</style></body></html>')
page = page.replace('<style>@font-face', '<script>\n' + (src / 'update.js').read_text() + '</script>\n<style>@font-face', 1)
page = page.replace('@@VIB@@', (src / 'vibration.js').read_text())
for pose in ('open', 'shut', 'puff'):
    page = page.replace(f'@@FROG-{pose.upper()}@@', b64(f'frog-{pose}.webp'))
page = page.replace('@@DICT@@', (src / 'dict.txt').read_text())
build = hashlib.sha256(page.encode()).hexdigest()[:10]
page = page.replace('@@BUILD@@', build)
(src.parent / 'version.json').write_text(json.dumps({'build': build}) + '\n')
(src.parent / 'index.html').write_text(page)
print('index.html', len(page))
