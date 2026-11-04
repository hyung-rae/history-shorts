"""Guard returned scripts and upload completion, separate from image handoff."""
from quality_gate import ROOT, load, validate
from notion_handoff_guard import normalized, is_notion_update

LEGACY_COMPLETED_PAGES={'SH-2':'40daeb6ca5a98116bd3be2588e41be00'}


def is_legacy_completed(m, record):
    return (m.get('episode_id') in LEGACY_COMPLETED_PAGES
            and normalized(m.get('notion_page_id',''))==LEGACY_COMPLETED_PAGES[m['episode_id']]
            and record.get('project_id')==m['episode_id'] and record.get('status')=='업로드완료')


def check_final(event,root=ROOT):
    payload=event.get('tool_input',{})
    if not is_notion_update(event.get('tool_name','')) or not isinstance(payload,dict):return None
    props=payload.get('properties') or {}
    if not isinstance(props,dict):return None
    state=props.get('제작상태')
    if state not in ['최종본 반영','업로드완료']:return None
    for path in (root/'episodes').glob('*/manifest.json'):
        m=load(path)
        if not m.get('notion_page_id') or normalized(m['notion_page_id'])!=normalized(payload.get('page_id','')):continue
        record_path=path.parent/'completion-record.json'
        if not record_path.is_file():return '최종 대본 회수 기록이 없습니다.'
        rec=load(record_path)
        if not isinstance(rec,dict):return '최종본 회수 기록의 형식이 올바르지 않습니다.'
        if is_legacy_completed(m,rec):return None
        if rec.get('status')!=state:return '완료 기록과 게시할 제작상태가 다릅니다.'
        report=validate(path,'returned' if state=='최종본 반영' else 'final',root)
        if report['errors']:return '최종본 검사 미통과: '+'; '.join(report['errors'][:3])
        if state=='업로드완료':
            expected={'게시제목':rec['title'],'업로드URL':rec['youtube_url'],'date:완료일:start':rec['date']}
            if any(props.get(k)!=v for k,v in expected.items()):
                return '완료 기록과 같은 게시제목·업로드URL·완료일을 함께 보내야 합니다.'
    return None
