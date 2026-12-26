import glob,pathlib,os,re
HERE=pathlib.Path(__file__).resolve().parent
OUT=HERE.parent.parent/'assets'/'essays'
os.chdir(HERE/'html')
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':800,'height':600},device_scale_factor=2)
    for f in sorted(glob.glob('*.html')):
        H=int(re.search(r'height:(\d+)px',open(f).read())[1]); pg.set_viewport_size({'width':800,'height':H})
        pg.goto('file://'+str(pathlib.Path(f).resolve())); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        over=pg.evaluate("document.body.scrollHeight>innerHeight||document.body.scrollWidth>800")
        png=f[:-5]+'.png'; pg.screenshot(path=png)
        Image.open(png).convert('RGB').save(OUT/(f[:-5]+'.webp'),quality=90,method=6); os.remove(png)
        print(f, 'OVERFLOW' if over else 'ok')
    b.close()
