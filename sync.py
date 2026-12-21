from pathlib import Path
import os, re, subprocess
origin = os.environ["SOURCE_ORIGIN"]
def download(path):
    return subprocess.check_output(['curl','-fsS','--retry','3','--max-time','30',origin+path])
page=download('/mol').decode()
photo=re.search(r'<img [^>]*src="(/api/media/file/[^"]+)"',page)[1]
assert '<nav ' in page and '<script' not in page.lower() and '</main>' in page
data=download(photo)
assert data.startswith((b'RIFF',b'\xff\xd8',b'\x89PNG'))
out=Path('public')
out.mkdir(exist_ok=True)
(out/'cover').write_bytes(data)
ext='webp' if data.startswith(b'RIFF') else 'png' if data.startswith(b'\x89PNG') else 'jpg'
(out/'cover').replace(out/('cover.'+ext))
page=page.replace(photo,'https://mol-ufa.github.io/cover.'+ext).replace('href="/dept/molodezhnyy-otdel"','href="https://www.eparhia-ufa.ru/dept/molodezhnyy-otdel"')
page=page.replace(origin+'/dept/', 'https://www.eparhia-ufa.ru/dept/')
assert origin not in page
(out/'index.html').write_text(page,encoding='utf8')

