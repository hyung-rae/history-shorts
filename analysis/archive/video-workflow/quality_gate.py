"""Local deterministic gates. A pass proves structure/binding, not historical truth."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def inside(root, name):
    if not isinstance(name, str) or not name:
        raise ValueError('비어 있거나 잘못된 파일 경로')
    p = (root / name).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError('프로젝트 밖 경로: ' + name)
    return p


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def fingerprint(manifest_path, root=ROOT):
    m = load(manifest_path)
    files = {'manifest': digest(manifest_path)}
    for key, value in sorted(m['files'].items()):
        files[key] = digest(inside(root, value))
    for asset in m.get('reference_assets', []):
        if asset.get('path'):
            files['asset:' + asset['id']] = digest(inside(root, asset['path']))
    if m.get('render'):
        files['render'] = digest(inside(root, m['render']))
    if m.get('media_report'):
        files['media_report'] = digest(inside(root, m['media_report']))
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def validate(path, stage='draft', root=ROOT):
    errors, warnings = [], []
    def check(ok, msg):
        if not ok:
            errors.append(msg)
    try:
        m = load(path)
        check(m.get('schema_version') == 1, 'schema_version은 1이어야 함')
        check(bool(m.get('episode_id')) and bool(m.get('version')), '편 ID/버전 누락')
        check(m.get('profile') in ('silent_base', 'final'), '프로파일 오류')
        check(type(m.get('fps')) is int and m['fps'] > 0, 'fps는 양의 정수')
        check(type(m.get('target_frames')) is int and m['target_frames'] > 0, '목표 프레임 오류')
        for key in ('script', 'claims', 'guide'):
            check(key in m.get('files', {}), '필수 파일 누락: ' + key)
        for key, value in m.get('files', {}).items():
            check(inside(root, value).is_file(), '파일 없음: ' + key)
        claims = load(inside(root, m['files']['claims']))
        source_ids = [s['id'] for s in claims['sources']]
        ids = [c['id'] for c in claims['claims']]
        check(len(source_ids) == len(set(source_ids)), '중복 source ID')
        check(len(ids) == len(set(ids)), '중복 claim ID')
        for c in claims['claims']:
            check(c.get('classification') in ('recorded_fact','scholarly_inference','editorial','legend'), '주장 분류 오류: ' + c['id'])
            if c['classification'] != 'editorial':
                check(bool(c.get('source_ids')), '주장 출처 누락: ' + c['id'])
            check(set(c.get('source_ids', [])) <= set(source_ids), '없는 출처 참조: ' + c['id'])
            if stage == 'release':
                check(c.get('review_status') == 'pass', '사료 검수 미완료: ' + c['id'])
        for source in claims['sources']:
            check(str(source.get('url','')).startswith('https://') and bool(source.get('locator')), '출처 URL/위치 누락: ' + source['id'])
        cut_ids, shot_ids = [], []
        check(bool(m['cuts']), '컷 목록 비어 있음')
        cursor = 0
        for cut in m['cuts']:
            cut_ids.append(cut['id'])
            start, end = cut['in_frame'], cut['out_frame']
            check(type(start) is int and type(end) is int and end > start, '컷 길이 오류: ' + cut['id'])
            check(start == cursor, '컷 공백/중복: ' + cut['id'])
            cursor = end
            check(set(cut.get('claim_ids', [])) <= set(ids), '없는 claim 참조: ' + cut['id'])
            check(bool(cut.get('narration')), '내레이션 누락: ' + cut['id'])
            shot_cursor = start
            check(bool(cut.get('shots')), '숏 없음: ' + cut['id'])
            for shot in cut['shots']:
                shot_ids.append(shot['id'])
                check(shot['in_frame'] == shot_cursor and type(shot['out_frame']) is int and shot['out_frame'] > shot_cursor, '숏 공백/중복/길이: ' + shot['id'])
                shot_cursor = shot['out_frame']
                check(shot_cursor <= end, '컷을 넘는 숏: ' + shot['id'])
            check(shot_cursor == end, '숏 합계 불일치: ' + cut['id'])
        check(len(cut_ids) == len(set(cut_ids)), '중복 cut ID')
        check(len(shot_ids) == len(set(shot_ids)), '중복 shot ID')
        check(cut_ids == m['expected_cut_ids'], '컷 순서/목록 불일치')
        check(cursor == m['target_frames'], '총 프레임 불일치')
        refs = m.get('reference_assets', [])
        check(len({r['id'] for r in refs}) == len(refs), '중복 참조 자산 ID')
        for cut in m['cuts']:
            for shot in cut['shots']:
                check(set(shot.get('reference_ids', [])) <= {r['id'] for r in refs}, '없는 시각 참조: ' + shot['id'])
        for r in refs:
            if not r.get('path'):
                (errors if stage == 'release' else warnings).append('기준 이미지 미확정: ' + r['id'])
            else:
                check(inside(root,r['path']).is_file(), '참조 파일 없음: ' + r['id'])
        if stage == 'release':
            check(bool(m.get('render')), '렌더 미제공')
            if m.get('render'):
                check(inside(root,m['render']).is_file(), '렌더 파일 없음')
                media=load(inside(root,m['media_report']))
                check(media.get('sha256') == digest(inside(root,m['render'])), '기술 보고서의 영상 해시 불일치')
                check(media.get('decode_complete') is True, '전체 디코딩 미완료')
                check((media.get('width'),media.get('height')) == (1080,1920), '최종 규격 불일치')
                check(media.get('decoded_frames') == m['target_frames'] and media.get('fps') == m['fps'], '실제 프레임 수/fps 불일치')
                check(media.get('audio_tracks',0)>0, '최종본 오디오 트랙 없음')
            check(m.get('profile') == 'final', '플랫폼 배포는 final 프로파일만 가능')
            fp = fingerprint(path,root)
            review = load(inside(root,m['review_file']))
            for role in ('history','visual','technical','final'):
                r = review.get(role,{})
                check(r.get('status') == 'pass', '검수 미통과: ' + role)
                check(r.get('fingerprint') == fp, '검수 뒤 입력 변경/지문 누락: ' + role)
                check(bool(r.get('reviewer')) and bool(r.get('reviewed_at')) and bool(r.get('evidence')), '검수 증거/검수자/시각 누락: ' + role)
        else:
            warnings.append('초안 구조 검사이며 사실성·영상·최종 납품 승인 아님')
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        errors.append('입력 확인불가: ' + str(e))
    return {'status':'fix_required' if errors else 'pass','stage':stage,'errors':errors,'warnings':warnings}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['validate','fingerprint'])
    p.add_argument('manifest',type=Path)
    p.add_argument('--stage',choices=['draft','release'],default='draft')
    a=p.parse_args()
    if a.command=='fingerprint':
        print(fingerprint(a.manifest));return
    r=validate(a.manifest,a.stage)
    print(json.dumps(r,ensure_ascii=False,indent=2))
    sys.exit(1 if r['errors'] else 0)


if __name__=='__main__':
    main()
