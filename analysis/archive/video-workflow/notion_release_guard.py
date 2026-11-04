"""Narrow guard for tracked Notion pages entering 업로드완료, not all Notion edits."""
import hashlib
import json
from pathlib import Path
from quality_gate import ROOT, fingerprint, load, validate


def payload_hash(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()


def normalized(value):
    return str(value).replace('-','').split('?')[0].split('/')[-1]


def check_release(event,root=ROOT):
    tool=event.get('tool_name','')
    payload=event.get('tool_input',{})
    if not isinstance(payload,dict) or not tool.endswith('notion_update_page'):
        return None
    if payload.get('properties',{}).get('상태')!='업로드완료':
        return None
    page=normalized(payload.get('page_id',''))
    for manifest in (root/'episodes').glob('*/manifest.json'):
        m=load(manifest)
        if normalized(m.get('notion_page_id',''))!=page:
            continue
        report=validate(manifest,'release',root)
        if report['errors']:
            return '최종 배포 게이트 미통과: '+'; '.join(report['errors'][:3])
        if not str(payload.get('properties',{}).get('업로드URL','')).startswith('https://'):
            return '실제 플랫폼 업로드URL이 필요합니다.'
        plan=manifest.parent/'publish'/'release-plan.json'
        if not plan.is_file():
            return '정확한 게시 payload와 입력 지문을 묶은 release-plan.json이 필요합니다.'
        p=load(plan)
        if p.get('tool_name')!=tool or p.get('payload_sha256')!=payload_hash(payload) or p.get('fingerprint')!=fingerprint(manifest,root):
            return '게시 계획이 현재 도구·속성·파일과 다릅니다. 변경 계획을 다시 만드세요.'
    return None
