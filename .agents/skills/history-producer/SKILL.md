---
name: history-producer
description: 역사 쇼츠의 기획·대본·이미지·외부 영상화 자료를 조율한다. 실제 영상 제작·편집·업로드는 포함하지 않으며, 외부 최종본의 회수·최신화를 포함한다.
---

# 사전 제작 조율

AGENTS.md 규칙을 따른다. 이미지 생성(Codex)과 영상·업로드(사용자 외부 툴) 외에는 어느 에이전트든 이 순서를 그대로 수행한다. 세부가 필요할 때만 docs/제작_운영가이드.md의 해당 단계 문서를 연다.
- 편 ID·현재 제작상태·가이드 버전·대본/이미지 버전·WORK_STATE.md를 확인한다.
- 새 편: Notion DB 행 생성 → 자동 ID 확인 → scripts/new_episode.py. workflow_stage=planning, 대본·장면표가 생기면 draft.
- 순서: 경쟁작 조사(기획초안 ‘경쟁작’ 절, stage1_대본 2번) → 조사(history-research) → 대본(history-hook-script) → 대본 학습·옛 버전 정리(history-script-lessons) → 시각 기준·프롬프트(history-video-prompts) → 이미지(history-image-assets, Codex 고정) → 검수(history-image-qa) → 업로드 정보(history-upload-info) → 인계 패키지.
- 시대 고증·기준 이미지는 library/eras·library/refs에서 먼저 찾는다.
- 하위 에이전트는 필요할 때만 쓰고 입력·출력 경로를 분리한다. manifest·Notion 쓰기는 직접 취합한다. Notion은 이정표에서만 갱신한다.
- 사용자가 회수를 요청하면 Notion의 최종 대본·게시 정보를 docs/production/stage5_게시.md로 회수한다.
- 미생성 이미지·미실행 검수를 완료로 보고하지 않는다.
