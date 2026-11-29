"""Package reviewed still images and their motion prompts for an external video tool; never requires video."""
import argparse
import csv
import json
import re
import shutil
from pathlib import Path
from quality_gate import ROOT,fingerprint,inside,load,validate


def readme(m,shots,upload,thumb):
    cell=lambda s:' '.join(str(s or '').split()).replace('|','／')
    # 장면표에 숏별 내레이션이 있으면 그대로 쓰고, 없으면 컷 내레이션을 컷의 첫 숏에만 적는다.
    text=lambda i,s:cell(s['shot_narration']) if s['shot_narration'] else cell(s['narration']) if i==0 or shots[i-1]['cut_id']!=s['cut_id'] else '〃'
    rows=[f"| {s['folder']} | {s['cut_id']} | {s['seconds'] or 0:g} | {text(i,s)} |" for i,s in enumerate(shots)]
    total=sum(s['seconds'] or 0 for s in shots)
    return '\n'.join([
        f"# {m['episode_id']} 외부 영상 제작 안내 ({m['version']})",'',
        '## 사용 순서','',
        '1. `shots/` 폴더를 번호 순서대로 연다. 폴더마다 이미지(`.png`) 1장과 영상화 프롬프트(`_motion.txt`) 1개가 들어 있다.',
        '2. `_motion.txt` 첫 줄이 `STILL SHOT`이면 영상 생성 없이 편집에서 정지 이미지로 쓴다. 그 외에는 Google Flow에서 `Flow model:`에 적힌 모델·720p·8초를 고른다(모델 줄이 없는 예전 편은 Omni 1.2 Flash). 이미지를 시작 프레임으로 넣고 프롬프트를 그대로 사용한다.',
        '   - Veo 3.1 Lite에서 생성에 실패하거나 결과를 쓰기 어려우면 같은 이미지와 본문으로 Omni 1.2 Flash에서 한 번 재시도한다. 첫 줄의 모델명만 바꾸고 재시도한 숏과 이유를 기록한다. Omni에서도 문제가 생기면 멈춘다.',
        '3. 클립과 정지 이미지를 아래 순서대로 편집하고 내레이션 예상 길이를 참고해 맞춘다.',
        '4. 영상이 공개되면 Notion에서 제작상태를 업로드완료로 바꾸고 업로드URL·게시제목·완료일을 적는다.',
        '5. SH-43부터는 업로드 또는 예약 시 영상에 실제로 쓴 최종 대본을 Notion에 반영하거나 작업자에게 직접 공유한다. 작업자는 최종 대본을 로컬에 회수한다. SH-42 이전 편은 요청이 있을 때 회수한다.','',
        f'## 숏 순서 (예상 합계 약 {total:g}초)','',
        '| 폴더 | 컷 | 초 | 내레이션'+(' (〃 = 위 숏과 같은 내레이션)' if any(r.endswith('| 〃 |') for r in rows) else '')+' |','|---|---|---|---|',*rows,'',
        '## 업로드할 때 (패키지 밖, 프로젝트 폴더)','',
        f'- 제목·설명·태그: `{upload}`',
        f'- 썸네일: `{thumb}`' if thumb else '- 썸네일: 따로 만들지 않음(사용자가 장면 이미지 중 선택)',''])


def build(manifest,root=ROOT):
    manifest=Path(manifest);report=validate(manifest,'handoff',root)
    if report['errors']:
        raise ValueError('인계 검사 미통과: '+'; '.join(report['errors'][:4]))
    m=load(manifest);fp=fingerprint(manifest,root)
    target=root/'deliveries'/(m['episode_id']+'_'+m['version']+'_'+fp[:12])
    # zip은 사용자가 필요할 때 직접 만든다(저장소 용량). 여기서는 폴더만 만든다.
    if target.exists():
        raise ValueError('동일 버전 패키지가 이미 존재합니다. 파일을 덮어쓰지 않습니다.')
    target.mkdir(parents=True)
    try:
        # 영상 툴에 필요한 이미지+모션 쌍만 넣는다. 검수·추적 기록의 원본은 episodes/<ID>/에 있다.
        with inside(root,m['files']['storyboard']).open(newline='',encoding='utf-8') as f:
            by_shot={r.get('shot_id'):(r.get('narration') or '').strip() for r in csv.DictReader(f)}
        shots=[]
        for cut in m['cuts']:
            for shot in cut['shots']:
                folder=f'{len(shots)+1:02d}_'+shot['id'];(target/'shots'/folder).mkdir(parents=True)
                for key in ['image','motion_prompt']:
                    source=inside(root,shot[key]);shutil.copy2(source,target/'shots'/folder/source.name)
                shots.append({'folder':folder,'cut_id':cut['id'],'narration':cut['narration'],'shot_narration':by_shot.get(shot['id']),'seconds':shot.get('estimated_duration_seconds')})
        episode=manifest.resolve().parent
        latest=lambda paths:max(paths,key=lambda p:int(re.search(r'_v(\d+)',p.name).group(1)),default=None)
        rel=lambda p:p and str(p.relative_to(root.resolve()))
        upload=latest(episode.glob('publish/youtube-upload_v*.md'))
        thumb=latest(episode.glob('images/'+m['episode_id']+'_thumbnail_v*_1080x1920.jpg'))
        (target/'README.md').write_text(readme(m,shots,rel(upload),rel(thumb)))
    except Exception:
        shutil.rmtree(target)
        raise
    return target


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);a=p.parse_args()
    try:print(build(a.manifest))
    except (ValueError,OSError,KeyError) as e:
        print(json.dumps({'status':'fix_required','error':str(e)},ensure_ascii=False));raise SystemExit(1)
