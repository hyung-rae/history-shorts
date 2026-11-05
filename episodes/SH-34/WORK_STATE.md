# SH-34 작업 상태 · 의자왕 이미지 재제작

- 현재 작업자: 없음 · 다음은 Codex(이미지 생성) — 아래 ‘Codex 요청’부터
- 현재 공정: draft-01 · 기준 이미지 4종·장면 17숏·썸네일 프롬프트 작성 완료, 이미지 미생성
- 원본 편: SH-2(업로드완료, 종료 기록 보존·수정 금지). 이 편은 이미지와 썸네일만 다시 만든다(사용자 결정 2026-11-05).
- 대본: script-final.txt = 업로드 최종본(자막 OCR 표본을 v5와 대조해 오탈자만 정리). 문구는 고치지 않는다. 22행은 사용자 확인으로 “효심으로 이름을 알렸고”(2026-11-05).
- 시각 고증: library/eras/baekje-7c.md(2026-11-05 첫 정리). 원문 직접 열람은 일부뿐이라 [2차]·[재구성] 비중이 크다.
- 검수 생략: 사용자 “고증은 일단 패스”(2026-11-05) → qa/review.json history=waived, claims C1~C6 waived. 추가 사료·고증 조사 없이 진행. 이미지·일관성·인계 검수는 그대로 남아 있다.
- 장면 구성: SH-33처럼 내레이션 한 덩어리당 한 장. 시간은 업로드본 자막 시각 기준(합계 약 104초).
- 자동 검사: qa/draft-validation-v01.json(draft pass, 이미지 미생성 경고만). 초안 구조 통과이며 승인 아님.
- Notion: 페이지 생성(SH-34). 제작상태 ‘시각 기준’.

공통 절차: docs/협업과_Git.md.

## Codex 요청: 기준 이미지 → 장면 17장 → 썸네일 (2026-11-05 작성)

1. 기준 이미지 4종: prompts/SH-34_reference-sheet_v01.txt
   - 생성 순서는 UJ-MID → UJ-OLD(UJ-MID를 첨부해 같은 골격으로 노화) → CROWN → PALACE-SABI.
   - 모아 보기 한 장으로 사용자 승인을 받는다. 승인되면 images/refs/에 저장하고 manifest reference_assets의 path·sha256·status를 채운다.
   - 관은 ‘검은 라관 + 작은 금꽃’이다. 큰 금관, 신라식 출자형 관, 무령왕릉 관식 복제가 나오면 실패로 본다.
2. 장면 17장: prompts/SH-34_<숏ID>_v01_image.txt를 storyboard.csv 순서대로 생성한다. 승인된 기준을 첨부한다.
   - 의자왕의 관 상태: 2-1a는 즉위 전이라 금꽃 없는 검은 관모, 2-1b는 관을 쓰지 않고 받침대 위에 둔다, 4-1b·4-1c는 관 없음, 나머지는 CROWN.
   - 궁녀는 소수만, 군중 금지. 낙화암 투신 장면 금지(1-1b는 사람 없는 부소산 절벽).
   - 4-1b·4-1c는 피·폭력 없이 그린다.
   - 실제 생성 결과에 맞춰 영상화 프롬프트(_motion.txt)를 고친다. SH-33의 images/sources/·generation-log.json 방식을 따른다.
3. 썸네일 1장: images/SH-34_thumbnail_v01_prompt.txt (docs/production/03 ‘썸네일’)
   - 문구는 SH-2와 같게 “의자왕” / “삼천 궁녀가” / “전부일까?”로 하되, 생성 전에 사용자에게 확인받는다.
   - 업로드된 SH-2 썸네일의 금관·자주 복식은 이번 고증과 다르다. 이번에는 검은 라관 + 금꽃으로 만든다.
4. 마무리
   - images/SH-34_scene-overview_v01.jpg를 장면표 순서로 만든다.
   - `python3 scripts/quality_gate.py validate episodes/SH-34/manifest.json --stage draft`를 통과시킨다.
   - 결과는 이 파일과 HANDOFF.md에 기록하고, 사용자 장면 검토를 요청한다.
