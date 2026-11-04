"""Extract timestamped evidence. Requires ffmpeg and Pillow; never alters input."""
import argparse, hashlib, json, re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw

p = argparse.ArgumentParser()
p.add_argument('source', type=Path)
p.add_argument('--ffmpeg', required=True)
p.add_argument('--out', type=Path, default=Path('analysis/detail'))
a = p.parse_args()
a.out.mkdir(parents=True, exist_ok=True)
times = [0,.4,.8,1.2,1.6,10.96,11,11.04,25.04,25.08,40.08,40.12,48.12,48.16,58.16,58.2,72.2,72.24,74,78,80,81.24,81.28,84,88,92.28,92.32,94,96,100,104,106.4,107.2,108.28]
for t in times:
    subprocess.run([a.ffmpeg,'-hide_banner','-loglevel','error','-y','-i',str(a.source),'-ss',str(t),'-frames:v','1','-vf','scale=540:-1',str(a.out/f'{t:07.2f}.jpg')],check=True,stdin=subprocess.DEVNULL)
for page in range(0,len(times),12):
    sheet=Image.new('RGB',(4*270,3*510),'#16181b')
    d=ImageDraw.Draw(sheet)
    for k,t in enumerate(times[page:page+12]):
        x=k%4*270;y=k//4*510
        im=Image.open(a.out/f'{t:07.2f}.jpg').resize((270,480))
        sheet.paste(im,(x,y+30));d.text((x+8,y+7),f'{t:.2f}s',fill='white')
    sheet.save(a.out/f'contact-{page//12+1}.jpg')
meta={'source':str(a.source),'sha256':hashlib.sha256(a.source.read_bytes()).hexdigest(),'requested_times_seconds':times,'method':'ffmpeg output seeking after input; frame at/after requested time; 25 fps source, 0.04s quantization'}
(a.out/'evidence.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print(json.dumps(meta,ensure_ascii=False,indent=2))
