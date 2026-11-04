import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from quality_gate import validate,fingerprint,digest
from notion_handoff_guard import check_handoff,payload_hash
from prepare_handoff import prepare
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
        self.m['reference_assets']=[{'id':'REF','path':'episodes/E1/refs/ref.png','status':'pass'}]
        shot=self.m['cuts'][0]['shots'][0]
        shot.update(image='episodes/E1/images/E1_1a_v01.png',image_sha256=digest(self.ep/'images/E1_1a_v01.png'),review_status='pass')
        self.save();fp=fingerprint(self.path,self.root)
        self.write('qa/review.json',{r:{'status':'pass','fingerprint':fp,'reviewer':'TEST FIXTURE ONLY','reviewed_at':'2026-11-04','evidence':['unit test only']} for r in ['history','image','consistency','handoff']})

    def event(self):
        return {'tool_name':'mcp__codex_apps__notion_notion_update_page','tool_input':{'page_id':'abc123','properties':{'제작상태':'인계완료','인계패키지':'https://example.org/package'}}}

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
        self.complete_fixture();plan=prepare(self.path,e['tool_input'],e['tool_name'],self.root)
        (self.ep/'publish/handoff-plan.json').write_text(json.dumps(plan))
        e['tool_input']['telemetry']={'intent':'x'}
        self.assertIsNone(check_handoff(e,self.root))

    def test_guard_allows_normal_progress(self):
        e=self.event();e['tool_input']['properties']['제작상태']='이미지 검수'
        self.assertIsNone(check_handoff(e,self.root))

    def test_exact_plan_and_changed_payload(self):
        self.complete_fixture();e=self.event();plan=prepare(self.path,e['tool_input'],e['tool_name'],self.root)
        (self.ep/'publish/handoff-plan.json').write_text(json.dumps(plan))
        self.assertIsNone(check_handoff(e,self.root))
        e['tool_input']['properties']['인계패키지']='https://example.org/other'
        self.assertIsNotNone(check_handoff(e,self.root))

    def test_build_portable_package_without_video(self):
        self.complete_fixture();p=build(self.path,self.root)
        with zipfile.ZipFile(str(p)+'.zip') as z:
            names=z.namelist()
            self.assertTrue(any('/images/E1_1a_v01.png' in n for n in names))
            self.assertFalse(any(n.endswith('.mp4') for n in names))
        self.assertIn('images/E1_1a_v01.png',(p/'storyboard.csv').read_text())
        with self.assertRaises(ValueError):build(self.path,self.root)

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
        (self.ep/'script-final.txt').write_text('최종 대본')
        rec={'project_id':'E1','status':'업로드완료','date':'2026-11-04','final_script':'episodes/E1/script-final.txt','script_changes':[],'claims_rechecked':True,'title':'t'}
        self.write('completion-record.json',rec)
        self.assertIn('업로드 제목·URL·날짜 누락',self.report('final')['errors'])
        rec['youtube_url']='https://youtube.com/shorts/x';self.write('completion-record.json',rec)
        self.assertEqual(self.report('final')['errors'],[])

    def test_hook_json_contract(self):
        hook=Path(__file__).resolve().parents[1]/'scripts/history_hook.py'
        for event in ['SessionStart','PostToolUse','PreToolUse','Stop']:
            r=subprocess.run([sys.executable,str(hook)],input=json.dumps({'hook_event_name':event}),text=True,capture_output=True,check=True)
            self.assertIsInstance(json.loads(r.stdout),dict)


if __name__=='__main__':
    unittest.main()
