"""Codex·Claude Code shared lifecycle adapter (same hook JSON contract). Read-only local diagnostics, no remote mutations."""
import json
import re
import sys
from quality_gate import ROOT, validate, load
from notion_handoff_guard import check_handoff
from notion_final_guard import check_final, is_legacy_completed


LESSONS='docs/production/대본_수정_학습.md'


def script_lesson_notes(ep_dir,manifest,root=ROOT):
    """Reminders only, after the script is confirmed (past planning); never changes the gate status."""
    if manifest.get('workflow_stage','planning')=='planning':return []
    notes=[]
    doc=root/LESSONS
    text=doc.read_text(encoding='utf-8') if doc.is_file() else ''
    if not re.search(r'^## '+re.escape(ep_dir.name)+r'(\s|$)',text,re.M):notes.append('대본 학습 기록 없음')
    hist=ep_dir/'history'
    if hist.is_dir() and any(hist.iterdir()):notes.append('history/ 정리 필요')
    return notes


def handle(event,root=ROOT):
    kind=event.get('hook_event_name','')
    if kind=='PreToolUse':
        try:
            reason=check_handoff(event,root) or check_final(event,root)
        except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError) as e:
            # Only this tracked release call is affected; ordinary editing is untouched.
            payload=event.get('tool_input',{})
            props=payload.get('properties',{}) if isinstance(payload,dict) else {}
            release=isinstance(props,dict) and props.get('제작상태') in ['인계완료','최종본 반영','업로드완료']
            reason='제작 전이 검사 입력 확인불가: '+str(e) if release else None
        if reason:
            return {'hookSpecificOutput':{'hookEventName':kind,'permissionDecision':'deny','permissionDecisionReason':reason}}
        return {}
    if kind not in ('SessionStart','Stop'):
        return {}
    reports=[]
    for path in sorted((root/'episodes').glob('*/manifest.json')):
        try:
            m=load(path)
            rec_path=path.parent/'completion-record.json'
            rec=load(rec_path) if rec_path.is_file() else {}
            if is_legacy_completed(m,rec):
                reports.append(path.parent.name+': 업로드완료 (기존 종료 편 보존)');continue
            if rec.get('status')=='업로드완료':stage='final'
            elif rec.get('status')=='최종본 반영':stage='returned'
            else:stage='planning' if m.get('workflow_stage')=='planning' else 'draft'
            report=validate(path,stage,root)
            notes=script_lesson_notes(path.parent,m,root)
            reports.append(path.parent.name+': '+report['status']+' ['+stage+']'+(' / '+'; '.join(report['errors'][:2]) if report['errors'] else ' (공정별 검사, 최종 승인과 구분)')+(' · '+', '.join(notes) if notes else ''))
        except (ValueError,OSError,KeyError,TypeError,AttributeError,IndexError) as e:
            reports.append(path.parent.name+': fix_required / 입력 확인불가: '+str(e))
    message='역사 쇼츠 프로젝트. docs/제작_운영가이드.md를 사용. '+ ' | '.join(reports)
    if kind=='SessionStart':
        return {'hookSpecificOutput':{'hookEventName':kind,'additionalContext':message}}
    if kind=='Stop':
        return {'systemMessage':message}
    return {}


if __name__=='__main__':
    try:
        event=json.load(sys.stdin)
        print(json.dumps(handle(event),ensure_ascii=False))
    except (ValueError,OSError,KeyError,TypeError,AttributeError,IndexError) as e:
        print(json.dumps({'systemMessage':'역사 쇼츠 hook 검사 확인불가: '+str(e)},ensure_ascii=False))
