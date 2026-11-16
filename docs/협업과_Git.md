# 에이전트 협업과 Git

규칙은 AGENTS.md, 스킬은 .agents/skills가 원본이다. .claude/skills는 같은 스킬을 가리킨다. 환경별 훅 설정만 각 설정 파일에 두고 검사 로직은 scripts에서 공유한다. 역할은 AGENTS.md ‘역할’을 따른다(이미지 생성=Codex, 영상·업로드=사용자, 나머지는 어느 에이전트든).

## 작업 시작과 인계

1. git status와 최근 커밋, 편의 WORK_STATE.md, 해당 Notion 제작상태를 확인한다. 현재 작업자가 있으면 그 작업 범위를 확인하고 동일 파일을 병행 수정하지 않는다.
2. WORK_STATE.md에 담당 환경(실제 쓰는 에이전트 이름)·수정 범위·기준 커밋·다음 작업·Notion 갱신 담당을 기록한다. 이 파일은 인계 메모이며 자동 잠금 장치가 아니다.
3. 같은 코드를 병행 편집해야 하면 별도 브랜치/worktree를 사용한다. 두 환경이 같은 Notion 속성을 동시에 쓰지 않도록 취합 담당 하나를 정한다.
4. 종료할 때 검사 결과·남은 일·변경 파일을 기록하고 담당을 해제한다. 변경 파일·요지를 사용자에게 보고하고, 사용자가 확인하고 진행을 말한 뒤에만 main에 커밋한다(AGENTS.md). 원격 게시·푸시는 요청한 경우에만 진행한다.

새 편은 후보 DB에서 제작 전환 → 쇼츠 프로젝트 생성 → Notion 자동 ID 확인 → 같은 ID로 new_episode.py 실행 순서로 만든다. 삭제된 행 때문에 번호가 건너뛸 수 있으므로 다음 ID를 추측하지 않는다.

## 공정별 검사

| 작업 | 검사 |
|---|---|
| 기획·사료 조사 | --stage planning. 컷·기준 이미지가 비어 있어도 허용, 필수 파일과 입력 구조는 확인 |
| 대본·장면표 작성 후 | workflow_stage를 draft로 바꾸고 --stage draft |
| 이미지 인계 직전 | --stage handoff (+ build_handoff.py 로컬 패키지) |
| 최종 대본 회수 시작 | prepare_final.py + --stage returned |
| 업로드완료 기록 | --stage final. 변경 기록 일치·바뀐 문장 사료 재확인·게시 정보 확인 |

실제 주장 검수는 사람이거나 에이전트가 출처를 읽고 수행한다. 해시 계산과 검사 통과가 역사적 진실을 자동 보증하지는 않는다.

## 훅 실행 확인

- Codex 명령은 세션 작업 폴더에서 Git 루트를 찾아 실행한다. 다른 경로에 복제하거나 worktree를 만들어도 개인 절대 경로를 사용하지 않는다.
- Claude Code는 CLAUDE_PROJECT_DIR로 같은 scripts/history_hook.py를 실행한다. 프로젝트 전용 history-notion MCP 연결을 사용한다.
- 테스트는 한글·공백을 포함한 다른 경로의 임시 저장소와 하위 폴더에서 설정의 명령을 실제 실행한다. 두 도구명에 대한 미검수 업로드 거절도 확인한다. 명령마다 도는 PostToolUse 훅은 두지 않는다.
- 훅 설정이 없는 에이전트는 SessionStart 대신 작업 시작 때 `python3 scripts/history_hook.py`가 보여 주는 것과 같은 검사(`quality_gate.py validate`)를 직접 실행하고, Notion 제작상태를 인계완료·최종본 반영·업로드완료로 바꾸기 전에 해당 단계 검사를 먼저 통과시킨다.
- 이 검사는 앱이 훅을 자동으로 읽는지 확인하는 것과 다르다. 변경된 정의는 각 환경의 /hooks에서 검토한다. 기존 신뢰 설정을 임의로 바꾸지 않는다. Claude 규칙 로드는 /context all 또는 /memory로 확인한다.

Codex 실행 위치 근거: https://developers.openai.com/de-DE/docs/hooks
Claude 규칙 로드 근거: https://code.claude.com/docs/en/memory#agentsmd

## 파일과 백업

Git은 공용 문서·코드·스킬·설정·채널 브랜딩 자료와 편별 텍스트(대본·claims·manifest·프롬프트·검수 기록·WORK_STATE.md)를 추적한다. 승인 기준 이미지 library/refs는 이미지까지 추적한다. 편 폴더의 생성 이미지(png·jpg·jpeg·webp), 영상·음성 원본과 재생성 가능한 deliveries는 제외한다.

편별 생성 이미지는 Git에 올리지 않고 구글 드라이브에 백업한다(사용자 결정 2026-11-16: 저장소 기록이 편마다 약 140MB씩 영구히 커지는 것을 피함). 클론만 한 환경에는 편 이미지가 없어 그 편의 draft·handoff 검사가 '참조/이미지 파일 없음'으로 실패하고 build_handoff.py도 돌릴 수 없다. 여러 편에서 쓸 기준 이미지는 library/refs로 승격해 공유한다(조건은 library/refs/README.md). 제외된 편 이미지를 임의로 git add -f 하지 않는다.

- 백업: 편 이미지가 바뀐 뒤(이미지 승인·인계 시점) 저장소 루트에서 `zip -rq SH-NN_images.zip episodes/SH-NN/images -i '*.png' '*.jpg' '*.jpeg' '*.webp'`로 묶어 드라이브의 그 편 폴더(클립·최종본과 같은 곳)에 같은 이름으로 덮어 올린다. 이미지 확장자만 넣어 추적 중인 텍스트를 복원 때 덮지 않는다.
- 복원: 클론한 뒤 필요한 편의 zip을 받아 저장소 루트에서 `unzip -o SH-NN_images.zip`을 하고 `python3 scripts/quality_gate.py validate episodes/SH-NN/manifest.json --stage <workflow_stage>`로 지문·파일을 확인한다.

원격 저장소는 GitHub origin이며 푸시는 요청할 때만 한다. 영상·음성 원본과 편 이미지는 원격에 올리지 않는다.
