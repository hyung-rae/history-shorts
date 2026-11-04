"""Preproduction contract: images and external animation instructions, never MP4."""
import argparse
import csv
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def inside(root, name):
    if not isinstance(name, str) or not name:
        raise ValueError('파일 경로 누락')
    p = (root / name).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError('프로젝트 밖 경로: ' + name)
    return p


def image_size(path):
    with Path(path).open('rb') as f:
        h = f.read(24)
        if h[:8] == b'\x89PNG\r\n\x1a\n' and h[12:16] == b'IHDR':
            return struct.unpack('>II', h[16:24])
        f.seek(0)
        if f.read(2) != b'\xff\xd8':
            raise ValueError('지원 이미지 형식은 PNG/JPEG')
        while True:
            b = f.read(1)
            if not b:
                break
            if b != b'\xff':
                continue
            marker = f.read(1)
            while marker == b'\xff':
                marker = f.read(1)
            if marker in [b'\xd8', b'\xd9', b'\x00']:
                continue
            n = f.read(2)
            if len(n) != 2:
                break
            length = struct.unpack('>H', n)[0]
            if length < 2:
                break
            data = f.read(length - 2)
            if marker and marker[0] in {0xc0,0xc1,0xc2,0xc3,0xc5,0xc6,0xc7,0xc9,0xca,0xcb,0xcd,0xce,0xcf}:
                if len(data) < 5:
                    break
                height,width = struct.unpack('>HH',data[1:5])
                return width,height
    raise ValueError('이미지 헤더 확인불가')


def fingerprint(manifest, root=ROOT):
    m = load(manifest)
    files = {'manifest':digest(manifest)}
    for k,v in sorted(m['files'].items()):
        files[k] = digest(inside(root,v))
    for ref in m['reference_assets']:
        if ref.get('path'):
            files['ref:'+ref['id']] = digest(inside(root,ref['path']))
    for cut in m['cuts']:
        for shot in cut['shots']:
            for key in ['image_prompt','motion_prompt','image']:
                if shot.get(key):
                    files[shot['id']+':'+key] = digest(inside(root,shot[key]))
    return hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()


def validate_final(manifest,root=ROOT):
    """After external editing: user's final script and completion record are back in the project."""
    errors=[]
    def check(ok,message):
        if not ok:
            errors.append(message)
    try:
        m=load(manifest);episode=Path(manifest).resolve().parent
        rec=load(episode/'completion-record.json')
        check(rec.get('project_id')==m['episode_id'],'완료 기록 편 ID 불일치')
        check(rec.get('status') in ['최종본 반영','업로드완료'],'완료 기록 상태 오류')
        name=rec.get('final_script')
        if name:
            p=inside(root,name)
            check(p.is_relative_to(episode) and p.is_file() and bool(p.read_text(encoding='utf-8').strip()),'최종 대본 파일 없음')
        else:
            errors.append('최종 대본 미회수')
        check(isinstance(rec.get('script_changes'),list),'인계 대본 대비 변경 기록 누락')
        check(rec.get('claims_rechecked') is True,'변경 문장 사료 재확인 미완료')
        if rec.get('status')=='업로드완료':
            check(str(rec.get('youtube_url','')).startswith('https://') and bool(rec.get('title')) and bool(rec.get('date')),'업로드 제목·URL·날짜 누락')
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        errors.append('입력 확인불가: '+str(e))
    return {'status':'fix_required' if errors else 'pass','stage':'final','errors':errors,'warnings':[]}


def validate(manifest,stage='draft',root=ROOT):
    if stage=='final':
        return validate_final(manifest,root)
    errors,warnings = [],[]
    def check(ok,message):
        if not ok:
            errors.append(message)
    try:
        m = load(manifest)
        check(m.get('schema_version') == 2 and m.get('scope') == 'images-and-external-handoff','이미지 인계용 v2 명세 필요')
        check(bool(re.fullmatch(r'[A-Z][A-Z0-9-]{1,31}',m.get('episode_id',''))),'편 ID 형식 오류')
        check(bool(re.fullmatch(r'[A-Za-z0-9._-]+',m.get('version',''))),'버전 형식 오류')
        episode = Path(manifest).resolve().parent
        for key in ['script','claims','project_settings','channel_guide','storyboard','handoff_readme']:
            check(key in m['files'],'필수 문서 누락: '+key)
        for key,name in m['files'].items():
            p = inside(root,name)
            check(p.is_file(),'문서 없음: '+key)
            if key != 'channel_guide':
                check(p.is_relative_to(episode),'다른 편의 문서 참조: '+key)
        policy = load(inside(root,m['files']['channel_guide']))
        check(policy['version'] == m['guide_version'],'채널 가이드 버전 불일치')
        settings = load(inside(root,m['files']['project_settings']))
        check(settings['guide_version'] == m['guide_version'],'프로젝트 시각 설정 버전 불일치')
        size = m['deliverable_size']
        check(len(size)==2 and all(type(v) is int and v>0 for v in size),'이미지 출력 크기 오류')
        check(abs(size[0]/size[1]-9/16)<0.01,'세로 9:16 출력 필요')
        check(size[0]>=720 and size[1]>=1280,'인계 이미지 최소 규격 미달')
        claims = load(inside(root,m['files']['claims']))
        source_ids = [s['id'] for s in claims['sources']]
        ids = [c['id'] for c in claims['claims']]
        check(len(source_ids)==len(set(source_ids)),'중복 source ID')
        check(len(ids)==len(set(ids)),'중복 claim ID')
        for source in claims['sources']:
            check(str(source.get('url','')).startswith('https://') and bool(source.get('locator')),'출처 URL/위치 누락')
        for claim in claims['claims']:
            check(claim.get('classification') in ['recorded_fact','scholarly_inference','editorial','legend'],'주장 분류 오류')
            check(set(claim.get('source_ids',[]))<=set(source_ids),'없는 출처 참조')
            if claim['classification']!='editorial':
                check(bool(claim.get('source_ids')),'주장 출처 누락: '+claim['id'])
            if stage=='handoff':
                check(claim.get('review_status')=='pass','사료 검수 미완료: '+claim['id'])
        refs = m['reference_assets']
        ref_ids = [r['id'] for r in refs]
        check(bool(refs) and len(ref_ids)==len(set(ref_ids)),'참조 자산 누락/중복')
        for ref in refs:
            if not ref.get('path'):
                (errors if stage=='handoff' else warnings).append('기준 이미지 미확정: '+ref['id'])
            else:
                check(inside(root,ref['path']).is_file(),'참조 파일 없음: '+ref['id'])
                if stage=='handoff':
                    check(ref.get('status')=='pass','기준 이미지 미승인: '+ref['id'])
        cut_ids,shot_ids,image_paths = [],[],[]
        check(bool(m['cuts']),'컷 목록 비어 있음')
        for cut in m['cuts']:
            cut_ids.append(cut['id'])
            check(bool(cut.get('narration')),'내레이션 누락')
            check(set(cut.get('claim_ids',[]))<=set(ids),'없는 claim 참조')
            check(bool(cut['shots']),'장면 이미지 계획 없음')
            for shot in cut['shots']:
                sid=shot['id'];shot_ids.append(sid)
                check(bool(re.fullmatch(r'[A-Za-z0-9-]+',sid)),'숏 ID 형식 오류')
                check(bool(shot.get('reference_ids')) and set(shot['reference_ids'])<=set(ref_ids),'시각 참조 누락/오류: '+sid)
                for key in ['image_prompt','motion_prompt']:
                    p=inside(root,shot[key])
                    check(p.is_relative_to(episode),'다른 편의 프롬프트 참조: '+sid)
                    check(p.is_file() and bool(p.read_text(encoding='utf-8').strip()),'프롬프트 없음: '+sid+':'+key)
                if shot.get('image'):
                    p=inside(root,shot['image'])
                    image_paths.append(str(p))
                    check(p.is_relative_to(episode),'다른 편의 이미지 참조: '+sid)
                    check(p.is_file(),'이미지 파일 없음: '+sid)
                    check(bool(re.fullmatch(re.escape(m['episode_id']+'_'+sid+'_')+r'[A-Za-z0-9.-]+\.(png|jpg|jpeg)',p.name)),'이미지 파일명 규칙 불일치: '+sid)
                    if stage=='handoff' and p.is_file():
                        check(tuple(image_size(p))==tuple(size),'이미지 크기 불일치: '+sid)
                        check(digest(p)==shot.get('image_sha256'),'이미지 해시 불일치: '+sid)
                        check(shot.get('review_status')=='pass','이미지 미검수: '+sid)
                else:
                    (errors if stage=='handoff' else warnings).append('이미지 미생성: '+sid)
        check(cut_ids==m['expected_cut_ids'] and len(cut_ids)==len(set(cut_ids)),'컷 순서/중복 오류')
        check(len(shot_ids)==len(set(shot_ids)),'중복 shot ID')
        check(len(image_paths)==len(set(image_paths)),'여러 장면이 같은 이미지 파일을 중복 선택함')
        with inside(root,m['files']['storyboard']).open(newline='',encoding='utf-8') as f:
            order=[row.get('shot_id') for row in csv.DictReader(f)]
        check(order==shot_ids,'장면표 순서/이미지 목록 불일치')
        if stage=='handoff':
            fp=fingerprint(manifest,root)
            review=load(inside(root,m['review_file']))
            for role in ['history','image','consistency','handoff']:
                r=review.get(role,{})
                check(r.get('status')=='pass','검수 미통과: '+role)
                check(r.get('fingerprint')==fp,'검수 후 자료 변경/지문 누락: '+role)
                check(bool(r.get('reviewer')) and bool(r.get('reviewed_at')) and bool(r.get('evidence')),'검수 증거 누락: '+role)
        else:
            warnings.append('초안 구조 검사이며 실제 이미지·사료·일관성 승인 아님')
    except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError,struct.error) as e:
        errors.append('입력 확인불가: '+str(e))
    return {'status':'fix_required' if errors else 'pass','stage':stage,'errors':errors,'warnings':warnings}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['validate','fingerprint'])
    p.add_argument('manifest',type=Path)
    p.add_argument('--stage',choices=['draft','handoff','final'],default='draft')
    a=p.parse_args()
    if a.command=='fingerprint':
        print(fingerprint(a.manifest));return
    result=validate(a.manifest,a.stage)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(1 if result['errors'] else 0)


if __name__=='__main__':
    main()
