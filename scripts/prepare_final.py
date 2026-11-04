"""Record the user's returned final script and its real diff. Does not approve or publish."""
import argparse
import json
from pathlib import Path
from quality_gate import load, final_inputs, ROOT


def prepare(manifest, final_script, status='최종본 반영', title=None, youtube_url=None, date=None, root=ROOT):
    if status not in ['최종본 반영','업로드완료']:
        raise ValueError('회수/완료 상태 오류')
    rec={'project_id':load(manifest)['episode_id'],'status':status,'final_script':final_script,'claims_rechecked':False}
    rec.update(final_inputs(manifest,rec,root))
    for key,value in [('title',title),('youtube_url',youtube_url),('date',date)]:
        if value is not None:rec[key]=value
    return rec


def save(manifest, rec, refresh=False):
    target=Path(manifest).parent/'completion-record.json'
    if target.exists() and not refresh:
        raise ValueError('완료 기록이 이미 있습니다. 다시 만들려면 --refresh (사료 재확인 표시는 초기화됨).')
    target.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return target


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('--final-script',required=True)
    p.add_argument('--status',choices=['최종본 반영','업로드완료'],default='최종본 반영')
    p.add_argument('--title');p.add_argument('--youtube-url');p.add_argument('--date');p.add_argument('--refresh',action='store_true')
    a=p.parse_args()
    try:
        print(save(a.manifest,prepare(a.manifest,a.final_script,a.status,a.title,a.youtube_url,a.date),a.refresh))
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(str(e));raise SystemExit(1)
