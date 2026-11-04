"""Prepare an exact local Notion completion plan. Does not contact Notion."""
import argparse
import json
from pathlib import Path
from quality_gate import ROOT, fingerprint, load, validate
from notion_release_guard import normalized, payload_hash


def prepare(manifest,payload,tool_name,root=ROOT):
    r=validate(manifest,'release',root)
    if r['errors']:
        raise ValueError('배포 게이트 미통과: '+'; '.join(r['errors'][:3]))
    m=load(manifest)
    if normalized(payload.get('page_id',''))!=normalized(m.get('notion_page_id','')):
        raise ValueError('등록된 편의 Notion 페이지와 다릅니다.')
    props=payload.get('properties',{})
    if props.get('상태')!='업로드완료' or not str(props.get('업로드URL','')).startswith('https://'):
        raise ValueError('업로드완료와 실제 플랫폼 URL이 필요합니다.')
    if not tool_name.endswith('notion_update_page'):
        raise ValueError('실제로 호출할 Notion update_page 도구명을 지정하세요.')
    return {'tool_name':tool_name,'payload_sha256':payload_hash(payload),'fingerprint':fingerprint(manifest,root),'note':'로컬 검사 계획. 원격 충돌·사용자 권한·실제 플랫폼 배포 확인을 대신하지 않음.'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('payload',type=Path);p.add_argument('--tool',required=True);a=p.parse_args()
    try:
        plan=prepare(a.manifest,load(a.payload),a.tool)
        target=a.manifest.parent/'publish/release-plan.json';target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8');print(target)
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(json.dumps({'status':'fix_required','error':str(e)},ensure_ascii=False));raise SystemExit(1)
