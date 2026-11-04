"""Capture final inputs and a real diff. This does not approve a review or publish."""
import argparse
import json
from pathlib import Path
import time
from quality_gate import ROOT, load, final_inputs, final_fingerprint, validate


def prepare(manifest, final_script, status='최종본 반영', title=None, youtube_url=None, date=None, root=ROOT):
    if status not in ['최종본 반영','업로드완료']:
        raise ValueError('회수/완료 상태 오류')
    rec={'project_id':load(manifest)['episode_id'],'status':status,'final_script':final_script,
         'claims_rechecked':False,'image_handoff_gate_passed':validate(manifest,'handoff',root)['status']=='pass'}
    inputs=final_inputs(manifest,rec,root)
    rec.update({key:inputs[key] for key in ['handoff_script_version','handoff_script_sha256',
                'final_script_sha256','claims_sha256','script_changes']})
    for key,value in [('title',title),('youtube_url',youtube_url),('date',date)]:
        if value is not None:rec[key]=value
    rec['final_review']={'status':'pending','reviewer':None,'reviewed_at':None,'evidence':[],
                         'fingerprint':final_fingerprint(manifest,rec,root)}
    return rec


def save(manifest, rec, refresh=False):
    target=Path(manifest).parent/'completion-record.json'
    if target.exists():
        if not refresh:raise ValueError('완료 기록이 이미 있습니다. --refresh는 이전 기록을 보존하고 승인을 초기화합니다.')
        archive=target.parent/'qa'/('completion-record-before-'+str(time.time_ns())+'.json')
        archive.parent.mkdir(exist_ok=True)
        archive.write_bytes(target.read_bytes())
    target.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return target


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('--final-script',required=True)
    p.add_argument('--status',choices=['최종본 반영','업로드완료'],default='최종본 반영')
    p.add_argument('--title');p.add_argument('--youtube-url');p.add_argument('--date');p.add_argument('--refresh',action='store_true')
    a=p.parse_args()
    try:
        rec=prepare(a.manifest,a.final_script,a.status,a.title,a.youtube_url,a.date)
        print(save(a.manifest,rec,a.refresh))
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(str(e));raise SystemExit(1)
