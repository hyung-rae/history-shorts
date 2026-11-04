# Codex·Claude Code 협업과 Git

규칙은 AGENTS.md, 스킬은 .agents/skills가 원본이다. .claude/skills는 같은 스킬을 가리킨다. 환경별 훅 설정만 각 설정 파일에 두고 검사 로직은 scripts에서 공유한다.

## 작업 시작과 인계

1. git status와 최근 커밋, 편의 WORK_STATE.md, 해당 Notion 제작상태를 확인한다. 현재 작업자가 있으면 그 작업 범위를 확인하고 동일 파일을 병행 수정하지 않는다.
2. WORK_STATE.md에 담당 환경·수정 범위·기준 커밋·다음 작업·Notion 갱신 담당을 기록한다. 이 파일은 인계 메모이며 자동 잠금 장치가 아니다.
3. 같은 코드를 병행 편집해야 하면 별도 브랜치/worktree를 사용한다. 두 환경이 같은 Notion 속성을 동시에 쓰지 않도록 취합 담당 하나를 정한다.
4. 종료할 때 검사 결과·남은 일·변경 파일을 기록하고 담당을 해제한다. 요청받은 범위의 파일을 검토해 커밋한다. 원격 게시·푸시는 요청한 경우에만 진행한다.

새 편은 후보 DB에서 제작 전환 → 쇼츠 프로젝트 생성 → Notion 자동 ID 확인 → 같은 ID로 new_episode.py 실행 순서로 만든다. 삭제된 행 때문에 번호가 건너뛸 수 있으므로 다음 ID를 추측하지 않는다.

## 공정별 검사

| 작업 | 검사 |
|---|---|
| 기획·사료 조사 | --stage planning. 컷·기준 이미지가 비어 있어도 허용, 필수 파일과 입력 구조는 확인 |
| 대본·장면표 작성 후 | workflow_stage를 draft로 바꾸고 --stage draft |
| 이미지 인계 직전 | --stage handoff + prepare_handoff.py의 정확한 게시 계획 |
| 최종 대본 회수 시작 | prepare_final.py + --stage returned. 검수 승인 전에도 최종본 반영 상태로 작업 |
| 업로드완료 기록 | --stage final. 검수 대상 파일 지문·변경 기록·사료·검수자·근거·게시 정보 확인 |

실제 주장 검수는 사람이거나 에이전트가 출처를 읽고 수행한다. 해시 계산과 검사 통과가 역사적 진실을 자동 보증하지는 않는다.

## 훅 실행 확인

- Codex 명령은 세션 작업 폴더에서 Git 루트를 찾아 실행한다. 다른 경로에 복제하거나 worktree를 만들어도 개인 절대 경로를 사용하지 않는다.
- Claude Code는 CLAUDE_PROJECT_DIR로 같은 scripts/history_hook.py를 실행한다. 프로젝트 전용 history-notion MCP 연결을 사용한다.
- 테스트는 한글·공백을 포함한 다른 경로의 임시 저장소와 하위 폴더에서 설정의 명령을 실제 실행한다. 두 도구명에 대한 미검수 업로드 거절도 확인한다.
- 이 검사는 앱이 훅을 자동으로 읽는지 확인하는 것과 다르다. 변경된 정의는 각 환경의 /hooks에서 검토한다. 기존 신뢰 설정을 임의로 바꾸지 않는다. Claude 규칙 로드는 /context all 또는 /memory로 확인한다.

Codex 실행 위치 근거: https://developers.openai.com/de-DE/docs/hooks
Claude 규칙 로드 근거: https://code.claude.com/docs/en/memory#agentsmd

## 파일과 백업

Git은 공용 문서·코드·스킬·설정·채널 브랜딩 자료를 추적한다. 편별 작업물인 episodes/ 전체, 영상·음성 원본과 재생성 가능한 deliveries는 제외한다. 이미 추적하던 episodes 파일은 로컬에 보존하고 Git 추적에서만 제외했다. 과거 커밋의 이력은 유지한다.

편별 대본·이미지·manifest·WORK_STATE.md는 같은 로컬 작업 폴더와 Notion에서 관리하며 이 Git 저장소로 백업되지 않는다. 다른 컴퓨터나 worktree에는 episodes가 자동으로 따라오지 않으므로 필요한 편의 작업물을 별도로 준비한다. 원본 파일은 별도 보관 위치에서 유지하며 경로·SHA256만으로 복원되지는 않는다. 제외된 작업물을 임의로 git add -f 하지 않는다.

현재 원격 저장소는 등록되어 있지 않다. 로컬 커밋과 원격 백업을 구분한다. 원격 저장소·Git LFS 추가는 필요가 생겼을 때 결정한다.
