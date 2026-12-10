"""Actual decoded frame/geometry checks; NOT visual quality acceptance."""
import json,subprocess,sys,math
from fractions import Fraction
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")
from PIL import Image

def run(out):
    c=json.loads((out/'trajectory.json').read_text(encoding='utf-8')); video=out/'motion-comparison.mp4'
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0',
      '-show_entries','stream=width,height,avg_frame_rate,nb_read_frames,duration','-of','json',str(video)]))
    s=probe['streams'][0]
    w,h=int(s['width']),int(s['height'])
    metadata_ok=(w,h)==(c['width'],c['height']) and Fraction(s['avg_frame_rate'])==c['fps'] and int(s['nb_read_frames'])==c['frame_count'] and abs(float(s['duration'])-6)<0.01
    actual={'A':[],'B':[]}
    # Decode actual compressed video, detect each candidate's blue marker at its
    # center row. No inference from metadata or generator coordinates alone.
    cmd=['ffmpeg','-v','error','-i',str(video),'-f','rawvideo','-pix_fmt','rgb24','-']
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE) as cp:
        while True:
            raw=cp.stdout.read(w*h*3)
            if not raw: break
            assert len(raw)==w*h*3,'partial decode'
            im=Image.frombytes('RGB',(w,h),raw)
            for k,label in enumerate(('A','B')):
                o=k*c['panel_width']; row=c['center_y']
                xs=[]
                for x in range(o+10,o+c['panel_width']-10):
                    r,g,b=im.getpixel((x,row))
                    if b>190 and g>125 and r<120 and b>r+90:
                        xs.append(x-o)
                assert len(xs)>30,(label,len(xs),len(actual[label]))
                actual[label].append(sum(xs)/len(xs))
        err=cp.stderr.read()
        assert cp.wait()==0,err.decode()
    result={}
    for label in ('A','B'):
        target=c[label]; seen=actual[label]
        assert len(seen)==len(target)==c['frame_count']
        steps=[b-a for a,b in zip(target,target[1:])]
        measured_steps=[b-a for a,b in zip(seen,seen[1:])]
        pixel_err=max(abs(a-b) for a,b in zip(seen,target))
        # These criteria intentionally don't specify smoothness, acceleration
        # or aesthetic quality. They only establish technical solvability.
        gates={'G0_duration_decode':'PASS' if metadata_ok else 'FAIL',
               'G1_start_end':'PASS' if abs(seen[0]-c['start'])<2 and abs(seen[-1]-c['end'])<2 else 'FAIL',
               'G2_bounds_steps':'PASS' if min(seen)>=c['radius'] and max(seen)<=c['panel_width']-c['radius'] and min(measured_steps)>=-2 and max(measured_steps)<=10 else 'FAIL',
               'G3_render_trajectory':'PASS' if pixel_err<=2 else 'FAIL'}
        result[label]={'gates':gates,'decoded_frames':len(seen),'duration_seconds':float(s['duration']),
            'max_pixel_error':round(pixel_err,4),'max_planned_step_px':round(max(steps),4),
            'max_measured_step_px':round(max(measured_steps),4),'technical_pass':all(v=='PASS' for v in gates.values()),
            'owner_acceptance':'PENDING','release_status':'CANDIDATE'}
    output={'review_separation':'SELF (separate decode check implementation, same author)',
            'technical_criterion_scope':'frame count, duration, endpoints, bounds, step and decoded correspondence only',
            'owner_quality_criterion':'natural-looking movement; absolute acceptance not evaluated by this technical review; consult separate artifact-bound human observations',
            'actual_release_authority':'NONE','ffprobe':s,'candidates':result}
    (out/'review.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(output,indent=2))
    return output
if __name__=='__main__':
    assert len(sys.argv)==2
    run(Path(sys.argv[1]))
