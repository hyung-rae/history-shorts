"""Create a local exact Notion handoff-completion plan, no network actions."""
import argparse,json
from pathlib import Path
from quality_gate import ROOT,load,validate,fingerprint
from notion_handoff_guard import normalized,payload_hash,is_notion_update


def prepare(manifest,payload,tool,root=ROOT):
    result=validate(manifest,'handoff',root)
    if result['errors']:raise ValueError('인계 검수 미완료')
    m=load(manifest)
    if normalized(payload.get('page_id',''))!=normalized(m.get('notion_page_id','')):raise ValueError('다른 편의 대상 페이지')
    props=payload.get('properties') or {}
    if props.get('제작상태')!='인계완료' or not str(props.get('인계패키지','')).startswith('https://'):raise ValueError('인계완료 상태와 인계 URL 필요')
    if not is_notion_update(tool):raise ValueError('실제 Notion update_page 도구명 필요')
    return {'tool_name':tool,'payload_sha256':payload_hash(payload),'fingerprint':fingerprint(manifest,root)}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('payload',type=Path);p.add_argument('--tool',required=True);a=p.parse_args()
    try:
        plan=prepare(a.manifest,load(a.payload),a.tool);target=a.manifest.parent/'publish/handoff-plan.json';target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(plan,ensure_ascii=False,indent=2));print(target)
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(json.dumps({'status':'fix_required','error':str(e)},ensure_ascii=False));raise SystemExit(1)
