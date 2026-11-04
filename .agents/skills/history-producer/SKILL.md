---
name: history-producer
description: 역사 쇼츠의 기획·대본·이미지·외부 영상화 자료를 조율한다. 실제 영상 제작·편집·업로드는 포함하지 않으며, 외부 최종본의 회수·최신화를 포함한다.
---

# 사전 제작 조율

AGENTS.md와 docs/제작_운영가이드.md를 읽는다. 완료는 이미지와 외부 플랫폼용 자료의 인계다.
- 프로젝트 ID·현재 제작상태·가이드 버전·대본/이미지 버전을 확인한다.
- 조사→대본→시각 기준→이미지 생성→이미지 검수→인계 자료 순으로 필요한 단계를 실행한다.
- 공통 문서는 docs/production/01~06, 시각 정책은 standards/current.json이 지정한 버전을 쓴다. 편마다 공통 가이드를 복제하지 않는다.
- 새 편은 scripts/new_episode.py로 분리하고 각 편의 인물·복식·시대·팔레트를 별도 설정한다.
- 새 기획은 workflow_stage=planning과 --stage planning으로 검사한다. 대본·장면표가 갖춰지면 workflow_stage=draft로 바꾸고 --stage draft를 사용한다. 기획 단계의 빈 컷·참조를 인계 승인으로 해석하지 않는다.
- 환경 간 인계는 docs/협업과_Git.md와 편의 WORK_STATE.md에 기록한다. 병렬 코드 편집은 별도 worktree, Notion 갱신은 취합 담당 하나가 맡는다.
- 전체 사전 제작에서는 독립 조사·이미지 검수를 위임할 수 있다. 입력 버전·출력 경로를 분리하고 최종 manifest와 Notion 갱신을 취합한다.
- 실제 이미지 생성 요청이면 history-image-assets, 외부 영상화 문장은 history-video-prompts, 일관성 확인은 history-image-qa를 사용한다.
- scripts/quality_gate.py의 draft/handoff와 scripts/build_handoff.py를 사용한다. MP4·오디오·업로드 URL을 요구하지 않는다.
- 사용자가 최종 대본·결과물을 공유하면 docs/production/06 순서로 최종 대본 원문 저장·변경 비교·사료 재확인·completion-record 작성 후 --stage final로 확인한다.
- 현재 요청이 문서 정리면 구조와 가이드까지만 정리한다. 미생성 이미지를 완료했다고 하지 않는다.
