"""Run configured commands in a moved repo; this is not a live app trust test."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(REPO/'scripts'))
from new_episode import create


class HookCommandTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='history repo 한글 ');self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        subprocess.run(['git','init','-q',str(self.root)],check=True,capture_output=True)
        shutil.copytree(REPO/'scripts',self.root/'scripts',ignore=shutil.ignore_patterns('__pycache__'))
        (self.root/'standards').mkdir()
        (self.root/'standards/channel-v1.json').write_text(json.dumps({'version':'channel-v1.0'}))
        ep=create('E1','기획 단계',self.root)
        p=ep/'manifest.json';m=json.loads(p.read_text());m['notion_page_id']='abc123';p.write_text(json.dumps(m))
        self.nested=self.root/'nested'/'subdir';self.nested.mkdir(parents=True)

    def run_configured(self,config,event):
        env=dict(os.environ,CLAUDE_PROJECT_DIR=str(self.root))
        outputs=[]
        for group in config['hooks'][event['hook_event_name']]:
            match_value=event.get('tool_name',event.get('source',''))
            if group.get('matcher') and not re.search(group['matcher'],match_value):continue
            for hook in group['hooks']:
                p=subprocess.run(hook['command'],shell=True,cwd=self.nested,env=env,
                                 input=json.dumps(event),text=True,capture_output=True,check=True)
                outputs.append(json.loads(p.stdout))
        return outputs

    def test_both_configs_run_from_moved_repo_and_nested_directory(self):
        for name in ['.codex/hooks.json','.claude/settings.json']:
            with self.subTest(config=name):
                config=json.loads((REPO/name).read_text())
                outputs=self.run_configured(config,{'hook_event_name':'SessionStart','source':'startup'})
                self.assertTrue(outputs)
                self.assertIn('E1: pass [planning]',outputs[0]['hookSpecificOutput']['additionalContext'])

    def test_both_configured_pretool_commands_deny_unreviewed_upload(self):
        pairs=[('.codex/hooks.json','mcp__codex_apps__notion_notion_update_page'),
               ('.claude/settings.json','mcp__history-notion__notion-update-page')]
        for name,tool in pairs:
            with self.subTest(config=name):
                event={'hook_event_name':'PreToolUse','tool_name':tool,'tool_input':{
                    'page_id':'abc123','properties':{'제작상태':'업로드완료'}}}
                out=self.run_configured(json.loads((REPO/name).read_text()),event)
                self.assertEqual(len(out),1)
                self.assertEqual(out[0]['hookSpecificOutput']['permissionDecision'],'deny')

    def test_posttool_matches_actual_codex_and_claude_edit_tools(self):
        for name,tool in [('.codex/hooks.json','exec_command'),('.codex/hooks.json','functions.exec'),
                          ('.codex/hooks.json','apply_patch'),('.claude/settings.json','Write')]:
            with self.subTest(config=name,tool=tool):
                out=self.run_configured(json.loads((REPO/name).read_text()),{
                    'hook_event_name':'PostToolUse','tool_name':tool})
                self.assertEqual(out,[{}])


if __name__=='__main__':unittest.main()
