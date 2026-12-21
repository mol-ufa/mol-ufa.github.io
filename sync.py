from pathlib import Path
import os, re, subprocess
origin = os.environ["SOURCE_ORIGIN"]
def download(path):
    return subprocess.check_output(['curl','-fsS','--retry','3','--max-time','30',origin+path])
page=download('/mol?pages=sync').decode()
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
if '<h1>Православная молодёжь Уфимской епархии ' in page:
    page = page.replace(' · Уфимская епархия</title>', '</title>')
    page = page.replace('<small>Уфимская епархия</small>', '<small>Наши соцсети</small>')
    page = page.replace('молодёжь Уфимской епархии <svg', 'молодёжь <svg')
    page = page.replace('</svg></h1>', '</svg><span>Уфимской епархии</span></h1>')
    page = page.replace('</style>', 'h1{font-size:9.4cqw}h1 svg{width:20cqw}h1 span{display:block;font-size:6.8cqw;letter-spacing:-.04em;margin-top:5px;color:var(--blue)}</style>')
    page = page.replace('alt="Молодёжный отдел Уфимской епархии"', 'alt="Православная молодёжь Уфимской епархии"')
page = page.replace('</style>', 'img{aspect-ratio:auto;height:auto}small{margin-top:-8px;margin-bottom:20px}</style>')
assert origin not in page
(out/'index.html').write_text(page,encoding='utf8')

