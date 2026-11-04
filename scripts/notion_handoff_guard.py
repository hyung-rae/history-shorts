"""Protect only tracked pages entering 제작상태=인계완료: the handoff gate must pass."""
from quality_gate import ROOT,load,validate


def normalized(value):
    return str(value).replace('-','').split('?')[0].split('/')[-1]


def is_notion_update(tool):
    # Codex: ..._notion_update_page / Claude: ...notion-update-page
    return str(tool).replace('-','_').endswith('notion_update_page')


def check_handoff(event,root=ROOT):
    payload=event.get('tool_input',{})
    if not is_notion_update(event.get('tool_name','')) or not isinstance(payload,dict):return None
    props=payload.get('properties') or {}
    if not isinstance(props,dict) or props.get('제작상태')!='인계완료':return None
    for path in (root/'episodes').glob('*/manifest.json'):
        m=load(path)
        if normalized(m.get('notion_page_id',''))!=normalized(payload.get('page_id','')):continue
        r=validate(path,'handoff',root)
        if r['errors']:return '이미지 인계 검사 미통과: '+'; '.join(r['errors'][:3])
        if not str(props.get('인계패키지','')).startswith('https://'):return '접근 가능한 인계 자료 URL이 필요합니다.'
    return None
