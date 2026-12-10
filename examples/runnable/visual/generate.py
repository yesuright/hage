"""Render an original geometric animation comparison using Pillow and ffmpeg.
No external creative assets. Python 3.10+, Pillow, ffmpeg/ffprobe."""
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")
import json,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont

WIDTH,HEIGHT,FPS,FRAMES=960,400,24,144
PANEL=480
START,END=55,425
Y=190
R=22

def pos(frame,mode):
    t=min(1,max(0,(frame-24)/95))
    if mode=='B': t=6*t**5-15*t**4+10*t**3
    return START+(END-START)*t

def font(size):
    try: return ImageFont.truetype('DejaVuSans.ttf',size)
    except OSError: return ImageFont.load_default()

def render(out):
    out.mkdir(parents=True,exist_ok=True)
    coords={'fps':FPS,'frame_count':FRAMES,'width':WIDTH,'height':HEIGHT,
            'panel_width':PANEL,'center_y':Y,'radius':R,'start':START,'end':END,
            'A':[pos(i,'A') for i in range(FRAMES)],'B':[pos(i,'B') for i in range(FRAMES)]}
    (out/'trajectory.json').write_text(json.dumps(coords,indent=2)+'\n',encoding='utf-8')
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{WIDTH}x{HEIGHT}',
         '-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'motion-comparison.mp4')]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.PIPE) as cp:
        for i in range(FRAMES):
            im=Image.new('RGB',(WIDTH,HEIGHT),(14,20,32))
            d=ImageDraw.Draw(im)
            d.text((25,17),'HAGE  /  MOTION ACCEPTANCE DEMO',font=font(16),fill=(179,195,217))
            d.text((935,17),f'{i/FPS:04.1f} s / 6.0 s',font=font(16),fill=(179,195,217),anchor='ra')
            for k,mode in enumerate(('A','B')):
                o=k*PANEL
                d.rounded_rectangle((o+12,54,o+PANEL-12,335),radius=14,fill=(24,34,50),outline=(49,67,88),width=2)
                d.text((o+28,72),f'Candidate {mode}',font=font(22),fill=(232,240,251))
                d.line((o+START,Y+31,o+END,Y+31),fill=(70,87,107),width=2)
                for mark,label in ((START,'START'),(END,'END')):
                    d.line((o+mark,Y+27,o+mark,Y+40),fill=(135,151,172),width=2)
                    d.text((o+mark,Y+50),label,font=font(11),fill=(148,165,185),anchor='ma')
                x=o+coords[mode][i]
                d.ellipse((x-28,Y+25,x+28,Y+34),fill=(15,22,35))
                d.ellipse((x-R,Y-R,x+R,Y+R),fill=(65,173,246),outline=(145,218,254),width=2)
                d.ellipse((x-10,Y-13,x-4,Y-7),fill=(215,244,255))
                d.line((o+28,304,o+PANEL-28,304),fill=(61,77,99),width=3)
                d.line((o+28,304,o+28+(PANEL-56)*i/(FRAMES-1),304),fill=(61,174,247),width=3)
            d.text((WIDTH//2,357),'Same endpoints and duration. Which movement feels more natural?',font=font(18),fill=(222,230,241),anchor='ma')
            cp.stdin.write(im.tobytes())
        cp.stdin.close()
        err=cp.stderr.read()
        assert cp.wait()==0,err.decode()
    print('Rendered',FRAMES,'frames at',FPS,'fps')
if __name__=='__main__':
    assert len(sys.argv)==2
    render(Path(sys.argv[1]))
