"""Preproduction contract: images and external animation instructions, never MP4."""
import argparse
import csv
import difflib
from datetime import date, datetime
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
        elif ref.get('kind')=='text':
            files['ref:'+ref['id']] = hashlib.sha256(str(ref.get('description','')).encode()).hexdigest()
    for cut in m['cuts']:
        for shot in cut['shots']:
            for key in ['image_prompt','motion_prompt','image']:
                if shot.get(key):
                    files[shot['id']+':'+key] = digest(inside(root,shot[key]))
    return hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()


def script_changes(before, after):
    """Deterministic line changes; no paraphrasing of the user's final script."""
    left, right = before.splitlines(), after.splitlines()
    names = {'replace': '수정', 'insert': '추가', 'delete': '삭제'}
    return [{'type': names[tag], 'before': '\n'.join(left[a:b]), 'after': '\n'.join(right[c:d])}
            for tag,a,b,c,d in difflib.SequenceMatcher(a=left,b=right,autojunk=False).get_opcodes()
            if tag != 'equal']


def final_inputs(manifest, rec, root=ROOT):
    m = load(manifest)
    episode = Path(manifest).resolve().parent
    paths = {'handoff_script': inside(root,m['files']['script']),
             'final_script': inside(root,rec['final_script']),
             'claims': inside(root,m['files']['claims'])}
    if paths['handoff_script']==paths['final_script']:
        raise ValueError('인계 대본과 최종 대본은 별도 파일로 보존해야 합니다.')
    for key,path in paths.items():
        if not path.is_relative_to(episode) or not path.is_file():
            raise ValueError('최종 검수 파일 없음/다른 편 참조: '+key)
    return {'project_id': m['episode_id'], 'handoff_script_version': m['version'],
            'manifest_sha256': digest(manifest),
            **{key+'_sha256': digest(path) for key,path in paths.items()},
            'script_changes': script_changes(paths['handoff_script'].read_text(encoding='utf-8'),
                                             paths['final_script'].read_text(encoding='utf-8'))}


def final_fingerprint(manifest, rec, root=ROOT):
    return hashlib.sha256(json.dumps(final_inputs(manifest,rec,root),sort_keys=True,
                                    ensure_ascii=False).encode()).hexdigest()


def validate_final(manifest,root=ROOT,stage='final'):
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
        if stage == 'final':
            inputs = final_inputs(manifest,rec,root)
            for key in ['handoff_script_version','handoff_script_sha256','final_script_sha256','claims_sha256']:
                check(rec.get(key)==inputs[key],'최종 검수 대상 변경/기록 누락: '+key)
            check(rec.get('script_changes')==inputs['script_changes'],'인계 대본 대비 변경 기록 불일치')
            check(rec.get('claims_rechecked') is True,'변경 문장 사료 재확인 미완료')
            claims=load(inside(root,m['files']['claims']))
            source_ids={s['id'] for s in claims['sources']}
            for claim in claims['claims']:
                check(claim.get('review_status')=='pass','최종 주장 검수 미완료: '+claim['id'])
                if claim.get('classification')!='editorial':
                    check(bool(claim.get('source_ids')) and set(claim['source_ids'])<=source_ids,'최종 주장 근거 누락: '+claim['id'])
            review=rec.get('final_review') or {}
            check(review.get('status')=='pass','최종 검수 미통과')
            check(review.get('fingerprint')==final_fingerprint(manifest,rec,root),'최종 검수 후 자료 변경/지문 누락')
            check(isinstance(review.get('reviewer'),str) and bool(review['reviewer'].strip()),'최종 검수자 누락')
            evidence=review.get('evidence')
            check(isinstance(evidence,list) and bool(evidence) and all(isinstance(x,str) and x.strip() for x in evidence),'최종 검수 근거 누락')
            datetime.fromisoformat(review.get('reviewed_at',''))
            if rec.get('status')=='업로드완료':
                check(bool(re.fullmatch(r'https://(?:www\.)?(?:youtube\.com/(?:shorts/|watch\?v=)|youtu\.be/)[A-Za-z0-9_-]+(?:[?&][^\s]*)?',str(rec.get('youtube_url','')))), '유효한 YouTube 영상 URL 필요')
                check(isinstance(rec.get('title'),str) and bool(rec['title'].strip()),'업로드 제목 누락')
                date.fromisoformat(rec.get('date',''))
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        errors.append('입력 확인불가: '+str(e))
    return {'status':'fix_required' if errors else 'pass','stage':stage,'errors':errors,'warnings':[]}


def validate(manifest,stage='draft',root=ROOT):
    if stage in ['returned','final']:
        return validate_final(manifest,root,stage)
    if stage not in ['planning','draft','handoff']:
        raise ValueError('알 수 없는 검사 단계: '+stage)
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
        # 사용자 권한으로 생략(waived)한 검수 역할. 항목별 waived는 해당 역할이 생략됐을 때만 인정한다.
        waived = {k for k,v in load(inside(root,m['review_file'])).items() if isinstance(v,dict) and v.get('status')=='waived'} if stage=='handoff' else set()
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
                check(claim.get('review_status')=='pass' or (claim.get('review_status')=='waived' and 'history' in waived),'사료 검수 미완료: '+claim['id'])
        refs = m['reference_assets']
        ref_ids = [r['id'] for r in refs]
        check((bool(refs) or stage=='planning') and len(ref_ids)==len(set(ref_ids)),'참조 자산 누락/중복')
        for ref in refs:
            if ref.get('kind')=='text':
                # 1회용 대상은 이미지 없이 프롬프트 묘사로 고정한다.
                check(bool(str(ref.get('description','')).strip()) and not ref.get('path'),'글 참조 묘사 누락/경로 혼용: '+ref['id'])
            elif not ref.get('path'):
                (errors if stage=='handoff' else warnings).append('기준 이미지 미확정: '+ref['id'])
            else:
                check(inside(root,ref['path']).is_file(),'참조 파일 없음: '+ref['id'])
                if ref['path'].startswith('library/') and inside(root,ref['path']).is_file():
                    check(ref.get('sha256')==digest(inside(root,ref['path'])),'라이브러리 참조 해시 고정 누락/불일치: '+ref['id'])
                if stage=='handoff':
                    check(ref.get('status')=='pass','기준 이미지 미승인: '+ref['id'])
        cut_ids,shot_ids,image_paths = [],[],[]
        check(bool(m['cuts']) or stage=='planning','컷 목록 비어 있음')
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
                        check(shot.get('review_status')=='pass' or (shot.get('review_status')=='waived' and 'image' in waived),'이미지 미검수: '+sid)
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
                # 사용자 권한 생략(waived)도 결정자·근거·지문을 남긴다.
                check(r.get('status') in ('pass','waived'),'검수 미통과: '+role)
                check(r.get('fingerprint')==fp,'검수 후 자료 변경/지문 누락: '+role)
                check(bool(r.get('reviewer')) and bool(r.get('reviewed_at')) and bool(r.get('evidence')),'검수 증거 누락: '+role)
        else:
            warnings.append('기획 구조 검사이며 컷·참조 미작성 허용' if stage=='planning' else '초안 구조 검사이며 실제 이미지·사료·일관성 승인 아님')
    except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError,struct.error) as e:
        errors.append('입력 확인불가: '+str(e))
    return {'status':'fix_required' if errors else 'pass','stage':stage,'errors':errors,'warnings':warnings}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['validate','fingerprint'])
    p.add_argument('manifest',type=Path)
    p.add_argument('--stage',choices=['planning','draft','handoff','returned','final'],default='draft')
    a=p.parse_args()
    if a.command=='fingerprint':
        print(fingerprint(a.manifest));return
    result=validate(a.manifest,a.stage)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(1 if result['errors'] else 0)


if __name__=='__main__':
    main()
