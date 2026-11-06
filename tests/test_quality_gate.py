import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from quality_gate import validate,fingerprint,digest
from prepare_final import prepare as prepare_final, save as save_final
from notion_final_guard import check_final, LEGACY_COMPLETED_PAGES
from history_hook import handle
from notion_handoff_guard import check_handoff
from build_handoff import build
from new_episode import create


def png(path,width=720,height=1280):
    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    data=(b'\0'+b'\0'*(width*3))*height
    Path(path).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',width,height,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))


class PreproductionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.ep=create('E1','검증용 편',self.root);self.path=self.ep/'manifest.json'
        (self.root/'standards').mkdir()
        (self.root/'standards/channel-v1.json').write_text(json.dumps({'version':'channel-v1.0'}))
        self.m=json.loads(self.path.read_text());self.m['deliverable_size']=[720,1280]
        self.m['notion_page_id']='abc123'
        self.m['reference_assets']=[{'id':'REF','path':None,'status':'pending'}]
        self.m['expected_cut_ids']=['1']
        self.m['cuts']=[{'id':'1','narration':'검증 문장','claim_ids':['C1'],'shots':[{'id':'1a','reference_ids':['REF'],'image':None,'image_sha256':None,'image_prompt':'episodes/E1/prompts/E1_1a_v01_image.txt','motion_prompt':'episodes/E1/prompts/E1_1a_v01_motion.txt','review_status':'pending','estimated_duration_seconds':5}]}]
        self.claims={'sources':[{'id':'S1','url':'https://example.org/source','locator':'article 1'}],'claims':[{'id':'C1','classification':'recorded_fact','source_ids':['S1'],'review_status':'pass'}]}
        self.write('claims.json',self.claims)
        (self.ep/'prompts/E1_1a_v01_image.txt').write_text('Static frame instruction for fixture.')
        (self.ep/'prompts/E1_1a_v01_motion.txt').write_text('Preserve fixture image; subtle camera motion.')
        (self.ep/'storyboard.csv').write_text('shot_id\n1a\n')
        self.save()

    def write(self,name,data):
        (self.ep/name).write_text(json.dumps(data,ensure_ascii=False))

    def save(self):
        self.path.write_text(json.dumps(self.m))

    def report(self,stage='draft'):
        self.save();return validate(self.path,stage,self.root)

    def complete_fixture(self):
        (self.ep/'images').mkdir();(self.ep/'refs').mkdir()
        png(self.ep/'images/E1_1a_v01.png');png(self.ep/'refs/ref.png')
        (self.ep/'publish/youtube-upload_v01.md').write_text('# 업로드 정보 fixture')
        self.m['reference_assets']=[{'id':'REF','path':'episodes/E1/refs/ref.png','status':'pass'}]
        shot=self.m['cuts'][0]['shots'][0]
        shot.update(image='episodes/E1/images/E1_1a_v01.png',image_sha256=digest(self.ep/'images/E1_1a_v01.png'),review_status='pass')
        self.save();fp=fingerprint(self.path,self.root)
        self.write('qa/review.json',{r:{'status':'pass','fingerprint':fp,'reviewer':'TEST FIXTURE ONLY','reviewed_at':'2026-11-04','evidence':['unit test only']} for r in ['history','image','consistency','handoff']})

    def event(self):
        return {'tool_name':'mcp__codex_apps__notion_notion_update_page','tool_input':{'page_id':'abc123','properties':{'제작상태':'인계완료','인계패키지':'https://example.org/package'}}}

    def final_record(self,status='업로드완료',approve=True):
        (self.ep/'script-final.txt').write_text('사용자가 확정한 최종 대본\n새 문장')
        rec=prepare_final(self.path,'episodes/E1/script-final.txt',status,
                          '최종 제목','https://youtube.com/shorts/test','2026-11-04',self.root)
        if approve:
            rec['claims_rechecked']=True
        self.write('completion-record.json',rec)
        return rec

    def final_event(self,rec,tool='mcp__codex_apps__notion_notion_update_page'):
        return {'hook_event_name':'PreToolUse','tool_name':tool,'tool_input':{
            'command':'update_properties','page_id':'abc123','properties':{
                '제작상태':rec['status'],'게시제목':rec.get('title'),
                '업로드URL':rec.get('youtube_url'),'date:완료일:start':rec.get('date')}}}

    def test_draft_passes_with_pending_image_warnings(self):
        r=self.report();self.assertEqual(r['errors'],[]);self.assertTrue(any('이미지 미생성' in w for w in r['warnings']))

    def test_handoff_requires_real_images(self):
        self.assertTrue(self.report('handoff')['errors'])

    def test_missing_motion_prompt(self):
        (self.ep/'prompts/E1_1a_v01_motion.txt').unlink();self.assertTrue(self.report()['errors'])

    def test_missing_source(self):
        self.claims['claims'][0]['source_ids']=[];self.write('claims.json',self.claims);self.assertTrue(self.report()['errors'])

    def test_guide_version_mismatch(self):
        self.m['guide_version']='unknown';self.assertTrue(self.report()['errors'])

    def test_duplicate_shot(self):
        self.m['cuts'][0]['shots']*=2;self.assertTrue(self.report()['errors'])

    def test_storyboard_missing_image_rejected(self):
        (self.ep/'storyboard.csv').write_text('shot_id\nwrong\n')
        self.assertTrue(self.report()['errors'])

    def test_other_project_assets_rejected(self):
        self.complete_fixture();other=self.root/'episodes/E2';other.mkdir();png(other/'other.png')
        self.m['cuts'][0]['shots'][0]['image']='episodes/E2/other.png';self.assertTrue(self.report('handoff')['errors'])

    def test_images_complete_without_mp4_or_audio(self):
        self.complete_fixture();self.assertEqual(self.report('handoff')['errors'],[])

    def test_handoff_requires_upload_info(self):
        self.complete_fixture();(self.ep/'publish/youtube-upload_v01.md').unlink()
        self.assertTrue(any('업로드 정보 없음' in e for e in self.report('handoff')['errors']))

    def test_text_reference_needs_description_not_image(self):
        self.complete_fixture()
        self.m['reference_assets'].append({'id':'MAID','kind':'text','description':'elderly maid in faded cotton'})
        self.m['cuts'][0]['shots'][0]['reference_ids'].append('MAID')
        self.save();fp=fingerprint(self.path,self.root)
        self.write('qa/review.json',{r:{'status':'pass','fingerprint':fp,'reviewer':'TEST FIXTURE ONLY','reviewed_at':'2026-11-04','evidence':['unit test only']} for r in ['history','image','consistency','handoff']})
        self.assertEqual(self.report('handoff')['errors'],[])
        p=build(self.path,self.root)
        self.assertFalse((p/'references').exists())
        self.m['reference_assets'][-1]['description']=''
        self.assertTrue(any('글 참조' in e for e in self.report()['errors']))

    def test_library_reference_must_pin_sha(self):
        lib=self.root/'library/refs/j15';lib.mkdir(parents=True);png(lib/'LIB-A_v01.png')
        self.m['reference_assets']=[{'id':'REF','path':'library/refs/j15/LIB-A_v01.png','library_id':'LIB-A','status':'pass'}]
        self.assertTrue(any('라이브러리 참조 해시' in e for e in self.report()['errors']))
        self.m['reference_assets'][0]['sha256']=digest(lib/'LIB-A_v01.png')
        self.assertEqual(self.report()['errors'],[])

    def test_user_can_waive_review_roles(self):
        self.complete_fixture();rev=json.loads((self.ep/'qa/review.json').read_text())
        self.m['cuts'][0]['shots'][0]['review_status']='waived'
        self.assertTrue(any('이미지 미검수' in e for e in self.report('handoff')['errors']))  # 역할 생략 없이 항목만 waived는 불가
        rev['image'].update(status='waived',reviewer='사용자',evidence=['사용자 결정: 이미지 검수 생략'])
        rev['consistency'].update(status='waived',reviewer='사용자',evidence=['사용자 결정: 일관성 검수 생략'])
        fp=fingerprint(self.path,self.root)
        for r in rev.values(): r['fingerprint']=fp
        self.write('qa/review.json',rev);self.assertEqual(self.report('handoff')['errors'],[])
        rev['image']['evidence']=[];self.write('qa/review.json',rev)
        self.assertTrue(any('검수 증거 누락: image' in e for e in self.report('handoff')['errors']))

    def test_changed_motion_invalidates_review(self):
        self.complete_fixture();(self.ep/'prompts/E1_1a_v01_motion.txt').write_text('changed')
        self.assertTrue(any('검수 후 자료 변경' in e for e in self.report('handoff')['errors']))

    def test_image_size_mismatch(self):
        self.complete_fixture();png(self.ep/'images/E1_1a_v01.png',800,800)
        self.assertTrue(any('이미지 크기 불일치' in e for e in self.report('handoff')['errors']))

    def test_image_hash_mismatch(self):
        self.complete_fixture();self.m['cuts'][0]['shots'][0]['image_sha256']='wrong'
        self.assertTrue(any('이미지 해시 불일치' in e for e in self.report('handoff')['errors']))

    def test_guard_blocks_incomplete_handoff(self):
        self.assertIsNotNone(check_handoff(self.event(),self.root))

    def test_guard_recognizes_claude_notion_tool(self):
        e=self.event();e['tool_name']='mcp__claude_ai_Notion__notion-update-page';e['tool_input']['command']='update_properties'
        self.assertIsNotNone(check_handoff(e,self.root))
        self.complete_fixture();e['tool_input']['telemetry']={'intent':'x'}
        self.assertIn('인계 패키지 없음',check_handoff(e,self.root))
        build(self.path,self.root);self.assertIsNone(check_handoff(e,self.root))

    def test_guard_allows_normal_progress(self):
        e=self.event();e['tool_input']['properties']['제작상태']='이미지 작업중'
        self.assertIsNone(check_handoff(e,self.root))

    def test_handoff_guard_needs_local_package_not_url(self):
        self.complete_fixture();e=self.event();e['tool_input']['properties']['인계패키지']='deliveries/E1'
        build(self.path,self.root);self.assertIsNone(check_handoff(e,self.root))
        self.m['cuts'][0]['shots'][0]['estimated_duration_seconds']=6;self.save()  # 패키지 이후 자료 변경
        self.assertIsNotNone(check_handoff(e,self.root))

    def test_unused_claim_allowed_only_when_not_in_script(self):
        self.complete_fixture()
        self.claims['claims'].append({'id':'C2','classification':'recorded_fact','source_ids':['S1'],'review_status':'unused'})
        self.write('claims.json',self.claims);self.save();fp=fingerprint(self.path,self.root)
        rev=json.loads((self.ep/'qa/review.json').read_text())
        for r in rev.values(): r['fingerprint']=fp
        self.write('qa/review.json',rev);self.assertEqual(self.report('handoff')['errors'],[])
        self.claims['claims'][0]['review_status']='unused';self.write('claims.json',self.claims)
        self.assertTrue(any('unused' in e for e in self.report('handoff')['errors']))

    def test_build_portable_package_without_video(self):
        self.complete_fixture()
        (self.ep/'images/E1_thumbnail_v01_1080x1920.jpg').write_bytes(b'old');(self.ep/'images/E1_thumbnail_v02_1080x1920.jpg').write_bytes(b'new')
        p=build(self.path,self.root)
        names=sorted(str(f.relative_to(p)) for f in p.rglob('*') if f.is_file())
        # 패키지는 README와 숏별 이미지+모션 쌍뿐이고 zip은 만들지 않는다.
        self.assertFalse(Path(str(p)+'.zip').exists())
        self.assertEqual(names,['README.md','shots/01_1a/E1_1a_v01.png','shots/01_1a/E1_1a_v01_motion.txt'])
        readme=(p/'README.md').read_text();self.assertIn('| 01_1a | 1 | 5 | 검증 문장 |',readme)
        self.assertIn('episodes/E1/images/E1_thumbnail_v02_1080x1920.jpg',readme);self.assertIn('episodes/E1/publish/youtube-upload_v01.md',readme)
        with self.assertRaises(ValueError):build(self.path,self.root)

    def test_package_readme_uses_storyboard_shot_narration(self):
        (self.ep/'storyboard.csv').write_text('shot_id,narration\n1a,"숏 첫 줄\n숏 둘째 줄"\n')
        self.complete_fixture()
        readme=(build(self.path,self.root)/'README.md').read_text()
        self.assertIn('| 01_1a | 1 | 5 | 숏 첫 줄 숏 둘째 줄 |',readme);self.assertNotIn('〃',readme)

    def test_new_project_isolated_and_no_overwrite(self):
        ep=create('E2','두 번째 편',self.root)
        self.assertTrue((ep/'manifest.json').exists())
        self.assertNotEqual(ep,self.ep)
        with self.assertRaises(ValueError):create('E1','덮어쓰기',self.root)

    def test_new_project_uses_latest_policy_without_changing_existing(self):
        (self.root/'standards/current.json').write_text(json.dumps({'version':'channel-v1.1','path':'standards/channel-v1.1.json'}))
        (self.root/'standards/channel-v1.1.json').write_text(json.dumps({'version':'channel-v1.1'}))
        ep=create('E2','새 기준 적용',self.root)
        latest=json.loads((ep/'manifest.json').read_text())
        self.assertEqual(latest['guide_version'],'channel-v1.1')
        self.assertEqual(latest['files']['channel_guide'],'standards/channel-v1.1.json')
        self.assertEqual(json.loads(self.path.read_text())['guide_version'],'channel-v1.0')

    def test_final_requires_returned_script_and_record(self):
        self.assertTrue(self.report('final')['errors'])
        rec=self.final_record();rec.pop('youtube_url');self.write('completion-record.json',rec)
        self.assertIn('유효한 YouTube 영상 URL 필요',self.report('final')['errors'])
        rec['youtube_url']='https://youtube.com/shorts/x';self.write('completion-record.json',rec)
        self.assertEqual(self.report('final')['errors'],[])

    def test_final_script_change_invalidates_approval(self):
        self.final_record();self.assertEqual(self.report('final')['errors'],[])
        (self.ep/'script-final.txt').write_text('검수 이후 추가한 역사 주장')
        self.assertTrue(self.report('final')['errors'])

    def test_claims_change_invalidates_final_approval(self):
        self.final_record();self.claims['claims'][0]['review_status']='pending';self.write('claims.json',self.claims)
        self.assertTrue(self.report('final')['errors'])

    def test_handoff_script_change_invalidates_final_approval(self):
        self.final_record();(self.ep/'script.md').write_text('변경된 인계본')
        self.assertTrue(self.report('final')['errors'])

    def test_final_diff_must_match_inputs(self):
        rec=self.final_record();rec['script_changes']=[];self.write('completion-record.json',rec)
        self.assertIn('인계 대본 대비 변경 기록 불일치',self.report('final')['errors'])

    def test_returned_accepts_pending_review_but_final_does_not(self):
        rec=self.final_record(status='최종본 반영',approve=False)
        self.assertEqual(self.report('returned')['errors'],[])
        self.assertTrue(self.report('final')['errors'])
        self.assertIsNone(check_final(self.final_event(rec),self.root))

    def test_final_rejects_pending_claim_even_with_signed_record(self):
        self.claims['claims'][0]['review_status']='pending';self.write('claims.json',self.claims)
        self.final_record()
        self.assertIn('최종 주장 검수 미완료: C1',self.report('final')['errors'])

    def test_final_accepts_waived_claim_only_when_history_role_waived(self):
        self.claims['claims'][0]['review_status']='waived';self.write('claims.json',self.claims)
        self.final_record()
        self.assertIn('최종 주장 검수 미완료: C1',self.report('final')['errors'])
        rev=json.loads((self.ep/'qa/review.json').read_text())
        rev['history'].update(status='waived',reviewer='사용자',evidence=['사용자 결정: 고증 생략'])
        self.write('qa/review.json',rev)
        self.assertEqual(self.report('final')['errors'],[])

    def test_final_script_must_not_overwrite_handoff_script(self):
        with self.assertRaises(ValueError):
            prepare_final(self.path,'episodes/E1/script.md',root=self.root)

    def test_refresh_final_record_resets_recheck(self):
        self.final_record()
        rec=prepare_final(self.path,'episodes/E1/script-final.txt',root=self.root)
        with self.assertRaises(ValueError):save_final(self.path,rec)
        save_final(self.path,rec,refresh=True)
        self.assertFalse(json.loads((self.ep/'completion-record.json').read_text())['claims_rechecked'])

    def test_final_guard_handles_both_runtimes_and_exact_metadata(self):
        rec=self.final_record()
        for tool in ['mcp__codex_apps__notion_notion_update_page','mcp__claude_ai_Notion__notion-update-page']:
            e=self.final_event(rec,tool)
            self.assertIsNone(check_final(e,self.root))
            self.assertEqual(handle(e,self.root),{})
            e['tool_input']['properties']['게시제목']='다른 제목'
            self.assertIsNotNone(check_final(e,self.root))
        (self.ep/'script-final.txt').write_text('승인 이후 변경')
        out=handle(self.final_event(rec),self.root)
        self.assertEqual(out['hookSpecificOutput']['permissionDecision'],'deny')

    def test_final_guard_denies_missing_record_and_state_mismatch(self):
        e=self.event();e['hook_event_name']='PreToolUse';e['tool_input']['properties']={'제작상태':'업로드완료'}
        self.assertIsNotNone(check_final(e,self.root))
        self.final_record(status='최종본 반영',approve=False)
        self.assertIsNotNone(check_final(e,self.root))

    def test_final_guard_denies_malformed_record(self):
        rec=self.final_record();e=self.final_event(rec)
        self.write('completion-record.json',[])
        self.assertEqual(handle(e,self.root)['hookSpecificOutput']['permissionDecision'],'deny')

    def test_legacy_exception_is_specific_to_original_page(self):
        self.m['episode_id']='SH-2';self.m['notion_page_id']=LEGACY_COMPLETED_PAGES['SH-2'];self.save()
        self.write('completion-record.json',{'project_id':'SH-2','status':'업로드완료'})
        e=self.event();e['tool_input']={'page_id':LEGACY_COMPLETED_PAGES['SH-2'],'properties':{'제작상태':'업로드완료'}}
        self.assertIsNone(check_final(e,self.root))
        self.m['notion_page_id']='other-page';self.save();e['tool_input']['page_id']='other-page'
        self.assertIsNotNone(check_final(e,self.root))

    def test_planning_is_valid_immediately_but_not_a_handoff(self):
        ep=create('E2','기획 시작',self.root);path=ep/'manifest.json'
        self.assertEqual(validate(path,'planning',self.root)['errors'],[])
        self.assertTrue(validate(path,'draft',self.root)['errors'])
        self.assertTrue(validate(path,'handoff',self.root)['errors'])
        out=handle({'hook_event_name':'SessionStart'},self.root)
        self.assertIn('E2: pass [planning]',out['hookSpecificOutput']['additionalContext'])

    def test_script_lesson_reminder_after_confirmation_only(self):
        def ctx():return handle({'hook_event_name':'SessionStart'},self.root)['hookSpecificOutput']['additionalContext']
        ep=create('E2','기획 시작',self.root);(ep/'history').mkdir();(ep/'history/script-v1.0.md').write_text('초안')
        self.assertNotIn('E2: pass [planning] (공정별 검사, 최종 승인과 구분) ·',ctx())
        m=json.loads((ep/'manifest.json').read_text());m['workflow_stage']='draft';(ep/'manifest.json').write_text(json.dumps(m))
        self.assertIn('대본 학습 기록 없음, history/ 정리 필요',ctx().split('E2: ')[1])
        doc=self.root/'docs/production/대본_수정_학습.md';doc.parent.mkdir(parents=True)
        doc.write_text('## E20 다른 편\n## E2 기획 시작 · v1.0 → v1.1\n',encoding='utf-8')
        (ep/'history/script-v1.0.md').unlink();(ep/'history').rmdir()
        self.assertNotIn('·',ctx().split('E2: ')[1].split(' | ')[0])

    def test_planning_still_rejects_missing_required_file(self):
        ep=create('E2','기획 시작',self.root);(ep/'claims.json').unlink()
        self.assertTrue(validate(ep/'manifest.json','planning',self.root)['errors'])

    def test_hook_json_contract(self):
        hook=Path(__file__).resolve().parents[1]/'scripts/history_hook.py'
        for event in ['SessionStart','PostToolUse','PreToolUse','Stop']:
            r=subprocess.run([sys.executable,str(hook)],input=json.dumps({'hook_event_name':event}),text=True,capture_output=True,check=True)
            self.assertIsInstance(json.loads(r.stdout),dict)


if __name__=='__main__':
    unittest.main()
