# SH-32 작업 인계

- 현재 작업자: 없음 · 2단계(프롬프트) 완료, 3단계 Codex 대기
- 마지막 담당 환경: Claude Code
- 현재 공정: draft / 제작상태 이미지 작업중
- 대본: v1.5 사용자 확정(script-v1-draft.md, 2026-11-05 검수 제안 3건 승인 반영). 사료 검수 pass(qa/history-review-v1.4.md, qa/review.json history)
- 시대 고증: library/eras/joseon-18c.md (2026-11-05 신규, 독립 조사 에이전트)
- 장면표: storyboard.csv 16숏·약 100초(음절 가안). 2026-11-05 사용자 장면 구성 확인 “이대로 진행”
  - 확인 뒤 고증 반영 1건: 3-1c 장소를 편전 → 경모궁 재실(작은 전각, 소수 대신 좌식)로 바꿈(실록 1797.10.7 行次對于齋室)
- 프롬프트: prompts/SH-32_reference-sheet_v01.txt, 숏별 _image/_motion 16쌍, images/SH-32_thumbnail_v01_prompt.txt. `--stage draft` 통과
- 이미지: 미생성

이전 기록(2026-11-04~05): 기획 v0.1 → 사료 1차 조사 28건 → 방향 A ‘태워라 했던 편지’ 선택(독살설은 여운만) → v1.4 확정(“이걸로 가자”) → 독립 사료 검수 → v1.5. 수정 이력은 대본 파일 머리말.

공통 절차: docs/협업과_Git.md.

## Codex 요청 (2026-11-05 · 기준 커밋: SH-32 2단계 커밋)

1. 생성 순서: 기준 이미지(prompts/SH-32_reference-sheet_v01.txt) → 사용자 승인 → 장면(storyboard 순서) → 썸네일
   - 기준 이미지 6종: JEONGJO · SIMHWANJI · LETTER · LETTER-BOX · HALL · SIM-STUDY. 서로 의존하지 않으니 동시 생성 후 모아 보기 한 장으로 승인받는다.
   - SIMHWANJI는 보물 심환지 초상(경기도박물관)을 열람할 수 있으면 얼굴 기준으로 첨부한다(화풍은 베끼지 않음). 못 하면 묘사대로 만들고 기록한다.
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조만. 글 참조(SESON-BOY·SESON-YOUNG·JEONGJO-ILL·YEONGJO·OFFICIALS·ROYAL-STUDY·YEONGCHUNHEON·COURTYARD-1762·JIPGYEONGDANG·JAESIL)는 프롬프트 묘사로만.
   - 예외: SESON-YOUNG(2-1b)·JEONGJO-ILL(5-1a)은 JEONGJO 기준 이미지를 얼굴 고정용으로 함께 첨부해 같은 얼굴로 나이·차림만 바꾼다.
3. 숏별 주의
   - 정조 차림: 1790년대는 대홍 곤룡포·오조룡 원보(가슴·등·양어깨)·익선관. 2-1b 세손은 **흑색** 곤룡포·가슴·등 네모 삼조룡보만(붉은 포·어깨 보 금지). 5-1a 병중은 곤룡포·관 없이 옅은 홑 편복·망건.
   - 관복 색: 심환지·신료의 단령은 **짙은 녹색**(새까만 관복 금지), 쌍학흉배·오사모. 1-1b·3-1b·4-1b·6-1a 집안 장면의 심환지는 도포·탕건(정자관 금지).
   - 2-1a: 1762년 아이의 뒷모습만. 뒤주·사도세자·죽음 장면·어른 인물 금지.
   - 3-1c: 큰 정전이 아니라 작은 재실. 신료는 몇 명만, 바닥에 엎드린 좌식.
   - 2-2a·4-1a·6-1b: 소박한 편전(HALL). 수십 명 대열·금빛 어좌·과장된 단청 금지.
   - 1-1b·6-1a: 같은 LETTER-BOX를 같은 SIM-STUDY에 두어 처음과 끝이 이어지게.
   - 5-1b: 사람 없음. 영춘헌은 현존(1834 재건) 건물 복제 금지.
   - 모든 편지·피봉: 흘림 획 질감만, 읽히는 한자·한글 금지. 1-1a 편지는 불에 닿기 직전까지만(타는 장면 금지).
4. 사용자 확인 지점: 기준 이미지 모아 보기 / 장면 모아 보기 / 썸네일 문구(가안: “정조” / “태우라던 편지가” / “왜 남았을까?” — 생성 전에 확인)
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정, 모아 보기 이미지(images/SH-32_scene-overview_v01.jpg), qa/image-review-v01.md, WORK_STATE·HANDOFF, `--stage draft`
