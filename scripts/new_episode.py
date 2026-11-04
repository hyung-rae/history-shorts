"""Create an isolated project skeleton; existing projects are never overwritten."""
import argparse,json,re
from pathlib import Path
from quality_gate import ROOT


def create(episode_id,title,root=ROOT):
    if not re.fullmatch(r'[A-Z][A-Z0-9-]{1,31}',episode_id):raise ValueError('편 ID는 SH-3 같은 영문 대문자/숫자/하이픈 형식')
    policy={'version':'channel-v1.0','path':'standards/channel-v1.json'}
    pointer=root/'standards/current.json'
    if pointer.exists():
        policy=json.loads(pointer.read_text())
    ep=root/'episodes'/episode_id
    if ep.exists():raise ValueError('기존 프로젝트는 덮어쓰지 않습니다.')
    ep.mkdir(parents=True)
    for d in ['prompts','qa','publish']:(ep/d).mkdir()
    def write(name,data):
        (ep/name).write_text(json.dumps(data,ensure_ascii=False,indent=2) if isinstance(data,(dict,list)) else data)
    prefix='episodes/'+episode_id+'/'
    write('script.md','# '+title+'\n\n기획·사료 조사 후 대본을 작성합니다.\n')
    write('claims.json',{'sources':[],'claims':[]})
    write('project-settings.json',{'guide_version':policy['version'],'project_id':episode_id,'title':title,'reference_status':'pending'})
    write('storyboard.csv','cut_id,shot_id,narration,image,image_prompt,motion_prompt,estimated_seconds\n')
    write('HANDOFF.md','# '+title+' 외부 인계\n\n기획 단계이며 이미지와 인계 자료가 미완성입니다.\n')
    write('WORK_STATE.md','# '+episode_id+' 작업 인계\n\n- 현재 작업자: 미지정\n- 기준 커밋: 작업 시작 시 기록\n- 최근 작업: 기획 폴더 생성\n- 다음 작업: 기획과 사료 조사\n- Notion 갱신 담당: 미지정\n\n공통 절차: docs/협업과_Git.md\n')
    write('qa/review.json',{r:{'status':'pending','fingerprint':None,'reviewer':None,'reviewed_at':None,'evidence':[]} for r in ['history','image','consistency','handoff']})
    write('manifest.json',{'schema_version':2,'scope':'images-and-external-handoff','episode_id':episode_id,'version':'draft-01','guide_version':policy['version'],'deliverable_size':[1080,1920],'expected_cut_ids':[],'files':{'script':prefix+'script.md','claims':prefix+'claims.json','project_settings':prefix+'project-settings.json','channel_guide':policy['path'],'storyboard':prefix+'storyboard.csv','handoff_readme':prefix+'HANDOFF.md'},'reference_assets':[],'cuts':[],'review_file':prefix+'qa/review.json','notion_page_id':None})
    m=json.loads((ep/'manifest.json').read_text());m['workflow_stage']='planning'
    write('manifest.json',m)
    return ep


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('episode_id');p.add_argument('--title',required=True);a=p.parse_args()
    try:print(create(a.episode_id,a.title))
    except (ValueError,OSError) as e:print(str(e));raise SystemExit(1)
