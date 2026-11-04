"""Codex lifecycle adapter. Read-only local diagnostics, no remote mutations."""
import json
import sys
from quality_gate import ROOT, validate
from notion_release_guard import check_release


def handle(event):
    kind=event.get('hook_event_name','')
    if kind=='PreToolUse':
        try:
            reason=check_release(event)
        except (OSError,ValueError,KeyError,TypeError) as e:
            # Only this tracked release call is affected; ordinary editing is untouched.
            payload=event.get('tool_input',{})
            release=isinstance(payload,dict) and payload.get('properties',{}).get('상태')=='업로드완료'
            reason='배포 검사 입력 확인불가: '+str(e) if release else None
        if reason:
            return {'hookSpecificOutput':{'hookEventName':kind,'permissionDecision':'deny','permissionDecisionReason':reason}}
        return {}
    reports=[]
    for path in sorted((ROOT/'episodes').glob('*/manifest.json')):
        report=validate(path,'draft')
        reports.append(path.parent.name+': '+report['status']+(' / '+'; '.join(report['errors'][:2]) if report['errors'] else ' (초안 검사, 최종 승인 아님)'))
    message='역사 쇼츠 프로젝트. docs/제작_운영가이드.md 및 영상제작_프롬프트_가이드.md를 사용. '+ ' | '.join(reports)
    if kind=='SessionStart':
        return {'hookSpecificOutput':{'hookEventName':kind,'additionalContext':message}}
    if kind=='PostToolUse':
        # Only report errors; don't inject a repeated success message after every command.
        errors=[r for r in reports if 'fix_required' in r]
        return {'hookSpecificOutput':{'hookEventName':kind,'additionalContext':' | '.join(errors)}} if errors else {}
    if kind=='Stop':
        return {'systemMessage':message}
    return {}


if __name__=='__main__':
    try:
        event=json.load(sys.stdin)
        print(json.dumps(handle(event),ensure_ascii=False))
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(json.dumps({'systemMessage':'역사 쇼츠 hook 검사 확인불가: '+str(e)},ensure_ascii=False))
