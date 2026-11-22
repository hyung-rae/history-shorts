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
        '2. 외부 영상 툴에서 `_motion.txt` 첫 줄 `Flow model:`의 모델(없으면 Omni 1.2 Flash)·720p·8초를 고르고, 이미지를 시작 프레임으로 넣고 `_motion.txt` 내용을 프롬프트로 넣는다. 얼굴·관·손이 바뀌지 않게 작은 동작만 쓴다.',
        '3. 만든 클립을 같은 순서로 이어 붙이고 아래 내레이션에 맞춘다.',
        '4. 업로드 후 Notion에서 제작상태를 업로드완료로 바꾸고 업로드URL·게시제목·완료일을 적는다. 최종 대본이 바뀌었으면 Notion 대본에 반영한다(로컬 회수는 요청할 때만).','',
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
