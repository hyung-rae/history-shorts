"""Package reviewed still images and animation instructions; never requires video."""
import argparse
import csv
import json
import re
import shutil
import zipfile
from pathlib import Path
from quality_gate import ROOT,digest,fingerprint,inside,load,validate,image_size


def build(manifest,root=ROOT):
    manifest=Path(manifest);report=validate(manifest,'handoff',root)
    if report['errors']:
        raise ValueError('인계 검사 미통과: '+'; '.join(report['errors'][:4]))
    m=load(manifest);fp=fingerprint(manifest,root)
    target=root/'deliveries'/(m['episode_id']+'_'+m['version']+'_'+fp[:12])
    zip_path=Path(str(target)+'.zip')
    if target.exists() or zip_path.exists():
        raise ValueError('동일 버전 패키지가 이미 존재합니다. 파일을 덮어쓰지 않습니다.')
    target.mkdir(parents=True)
    zip_created=False
    try:
        for directory in ['images','prompts','references','qa']:
            (target/directory).mkdir()
        for key,name in [('script','script.md'),('storyboard','storyboard.csv'),('handoff_readme','README.md')]:
            shutil.copy2(inside(root,m['files'][key]),target/name)
        assets=[]
        for cut in m['cuts']:
            for shot in cut['shots']:
                paths={}
                for key,folder in [('image','images'),('image_prompt','prompts'),('motion_prompt','prompts')]:
                    source=inside(root,shot[key]);dest=target/folder/source.name
                    if dest.exists():
                        raise ValueError('인계 파일명 충돌: '+source.name)
                    shutil.copy2(source,dest);paths[key]=str(dest.relative_to(target))
                assets.append({'cut_id':cut['id'],'shot_id':shot['id'],'narration':cut['narration'],'estimated_duration_seconds':shot.get('estimated_duration_seconds'),'files':paths,'image_sha256':digest(inside(root,shot['image'])),'dimensions':image_size(inside(root,shot['image']))})
        references=[]
        for ref in m['reference_assets']:
            if ref.get('kind')=='text':
                references.append({'id':ref['id'],'kind':'text','description':ref['description']});continue
            source=inside(root,ref['path']);dest=target/'references'/(ref['id']+source.suffix.lower())
            shutil.copy2(source,dest);references.append({'id':ref['id'],'path':str(dest.relative_to(target)),'sha256':digest(source)})
        shutil.copy2(max((manifest.resolve().parent/'publish').glob('youtube-upload_v*.md'),key=lambda p:int(re.search(r'_v(\d+)',p.name).group(1))),target/'youtube-upload.md')
        shutil.copy2(inside(root,m['review_file']),target/'qa/review.json')
        shutil.copy2(inside(root,m['files']['claims']),target/'qa/claims.json')
        shutil.copy2(inside(root,m['files']['project_settings']),target/'qa/project-settings.json')
        shutil.copy2(inside(root,m['files']['channel_guide']),target/'qa/channel-guide.json')
        (target/'assets.json').write_text(json.dumps({'episode_id':m['episode_id'],'version':m['version'],'guide_version':m['guide_version'],'fingerprint':fp,'scope':m['scope'],'assets':assets,'references':references},ensure_ascii=False,indent=2))
        # A portable order table uses package-relative paths rather than workspace paths.
        with (target/'storyboard.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['cut_id','shot_id','narration','image','image_prompt','motion_prompt','estimated_seconds'])
            for row in assets:
                w.writerow([row['cut_id'],row['shot_id'],row['narration'],row['files']['image'],row['files']['image_prompt'],row['files']['motion_prompt'],row['estimated_duration_seconds']])
        checksums={str(p.relative_to(target)):digest(p) for p in sorted(target.rglob('*')) if p.is_file()}
        (target/'checksums.json').write_text(json.dumps(checksums,ensure_ascii=False,indent=2))
        z=zipfile.ZipFile(zip_path,'x',zipfile.ZIP_DEFLATED)
        zip_created=True
        with z:
            for p in sorted(target.rglob('*')):
                if p.is_file():z.write(p,str(p.relative_to(target.parent)))
    except Exception:
        shutil.rmtree(target)
        if zip_created:
            zip_path.unlink(missing_ok=True)
        raise
    return target


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);a=p.parse_args()
    try:print(build(a.manifest))
    except (ValueError,OSError,KeyError) as e:
        print(json.dumps({'status':'fix_required','error':str(e)},ensure_ascii=False));raise SystemExit(1)
