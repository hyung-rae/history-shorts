"""Decode video and report observed streams; needs FFmpeg, no network actions."""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from quality_gate import digest


def probe(source, ffmpeg=None):
    binary=ffmpeg or os.environ.get('FFMPEG_BINARY') or shutil.which('ffmpeg')
    if not binary:
        try:
            import imageio_ffmpeg
            binary=imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            raise ValueError('FFmpeg가 없습니다. --ffmpeg 경로 또는 FFMPEG_BINARY를 지정하세요.')
    source=Path(source).resolve()
    if not source.is_file():
        raise ValueError('실제 영상 파일이 없습니다.')
    r=subprocess.run([binary,'-hide_banner','-nostdin','-i',str(source),'-map','0:v:0','-an','-progress','pipe:1','-f','null','-'],capture_output=True,text=True,timeout=180)
    if r.returncode:
        raise ValueError('디코딩 실패: '+r.stderr[-1200:])
    v=re.search(r'Video:.*?(\d{2,5})x(\d{2,5}).*?([\d.]+) fps',r.stderr)
    if not v:
        raise ValueError('비디오 규격을 파악할 수 없습니다.')
    values=dict(re.findall(r'^(\w+)=(.*)$',r.stdout,re.M))
    return {'source':str(source),'sha256':digest(source),'width':int(v[1]),'height':int(v[2]),'fps':float(v[3]),'decoded_frames':int(values['frame']),'duration_seconds':int(values['out_time_us'])/1e6,'audio_tracks':len(re.findall(r'Stream #0:\d+.*?Audio:',r.stderr)),'decode_complete':values.get('progress')=='end','limitations':'기술 검사. 얼굴·물리·사실성·자막·음성 싱크의 육안/청취 승인 아님.'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--ffmpeg');p.add_argument('--out',type=Path);a=p.parse_args()
    try:
        text=json.dumps(probe(a.source,a.ffmpeg),ensure_ascii=False,indent=2)
        if a.out:
            a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(text,encoding='utf-8')
        print(text)
    except (ValueError,OSError,subprocess.TimeoutExpired) as e:
        print(json.dumps({'status':'unverified','error':str(e)},ensure_ascii=False));raise SystemExit(2)
