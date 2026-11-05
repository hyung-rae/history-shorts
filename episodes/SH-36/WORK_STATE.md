# SH-36 작업 인계

- 현재 작업자: 없음(Codex 대기) · 기준: main의 feat(SH-36) 2단계 커밋
- 현재 공정: 2단계 완료 · 장면 12장 사용자 확정(2026-11-05) · draft pass · Codex 요청 절 작성 → 3단계 이미지(Codex) 대기 · Notion 이미지 작업중
- 출발: 사용자 지시(2026-11-05) — 세종 대 황희의 거듭된 사직·은퇴 거절(웃음 포인트) + 덜 알려진 사실(고려 때 관직 진출 등)
- Notion: SH-36 (제작상태 프롬프트 작성) https://app.notion.com/p/40faeb6ca5a981a7ae9afd56da9fbb14
- 근거: claims.json C01~C45 · 대본 연결 25 pass, 20 unused · C35 text 안건 오기 정정(주 조율자)
- 다음 작업: Codex가 아래 요청대로 HWANG 기준 이미지 생성 → 사용자 승인 ① → 장면 12장·썸네일
- 2단계 진행(2026-11-05): storyboard·프롬프트 v01 작성, draft pass. 사용자 요청으로 17장→12장(옛안 history/). 썸네일 문구 A 확정(황희 / 일흔에 낸 사직서 / 왜 안 받아줘?). manifest 갱신으로 history 검수 지문은 인계 전 재기록 필요(대본·claims 불변)
- 검수 주의(프롬프트·설명란): C10 소환 주체는 상왕 태종(세종이 불렀다 금지) · C25 시는 도승지 김돈에게 부침(왕에게 바치는 장면 금지)
- 사용자 결정(2026-11-05): 훅 A, 서달 사건·황금 대사헌 제외 · library/eras/joseon-15c.md의 SH-36·SH-37 보충 절은 커밋할 때 함께 넣음(사용자 확인)
- Notion 갱신 담당: 작업자

공통 절차: docs/협업과_Git.md

## Codex 요청 (2026-11-05 · 기준: main의 feat(SH-36) 2단계 커밋)

사용자 장면 구성 확정(2026-11-05, 12장). 썸네일 문구 A 확정.

1. 생성 순서: 기준 이미지(prompts/SH-36_reference-sheet_v01.txt: **HWANG 1종만**) → 모아 보기 → 사용자 승인 ① → **library 승격**(아래) → 장면 12장(storyboard.csv 순서) → 썸네일(images/SH-36_thumbnail_v01_prompt.txt)
1-1. **HWANG 공유(사용자 2026-11-05)**: 이 편의 HWANG 기준을 SH-37(황희 47~54세)도 쓴다. 시트에 50세 전후·80대 후반 얼굴 삽입을 넣었고 얼굴·관복 색(탁한 짙은 붉은 단령)은 SH-37 HWANGHUI 묘사와 맞췄다. 승인 ① 뒤 기준 점검(qa/reference-review-v01.md)까지 마치면 library/refs/joseon-15c/LIB-J15-HWANG_v01.png로 복사하고 library/refs/index.json에 항목을 추가한 뒤, SH-36 manifest HWANG에 library_id·path·sha256을 적는다(library/refs/README.md). SH-37은 그 library 파일을 첨부해 나이를 바꾼다
1-2. **삽입 3개 대응(사용자 2026-11-05 권장안 수용)**: 생성 결과에서 70세 정면·3/4 얼굴이나 50세·80대 삽입 얼굴이 흐리거나 서로 달라 보이면, 집 차림 삽입을 빼고 1회만 다시 생성한다(집 차림은 장면 프롬프트의 글 묘사로 대신). 그래도 문제면 사용자 판단을 받는다
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조(HWANG·SEJONG)만. SEJONG은 library/refs/joseon-15c/LIB-J15-SEJONG_v01.png(승인본, sha256 고정) 그대로 첨부하고 다시 만들지 않는다. HALL·HOME·GIFT·MEMORIAL·GORYEO·NAMWON·OFFICE·GATE·RUNNER는 글 참조
3. 숏별 주의:
   - 황희 나이: 1-1a·1-1b·3-1a는 70세 전후, 4-1a·4-1b는 77~78세, 5-1a·5-1b·6-1a는 HWANG 시트의 80대 후반 변형. 2-1a는 같은 얼굴의 27세(고려 말 녹색 단령·사모), 2-1b는 50대 후반(관모 없이 망건·평상복). 얼굴 골격은 모두 같게
   - 1-1a는 황희·세종 두 얼굴이 다 보이는 대각 구도. 1-1b·4-1b·6-1b의 지팡이·안석(GIFT)은 같은 모양 유지
   - 2-1b: 왕을 그리지 않는다. 멀리 오는 사람은 누가 보냈는지 드러나지 않게(사료 검수 주의 C10: 소환 주체는 상왕 태종)
   - 4-1a: 시는 도승지에게 부친 것. 왕에게 바치는 장면 금지(검수 주의 C25). 밥상과 접힌 종이만
   - 3-1b: 번개는 문밖의 자연스러운 섬광 한 번. 발광 효과 금지
   - 6-1b: 사람 없음. 임종·시신 묘사 금지
   - 흉배 없음(1454 이전). 모든 문서 글자는 판독 불가 획. 상단 22~33% 자막 여백
   - 고증: library/eras/joseon-15c.md ‘황희편 보충’(대부분 [재구성])
4. 사용자 확인 지점: 기준 이미지 모아 보기(HWANG) / 장면 모아 보기 / 썸네일(문구 A: 황희 · 일흔에 낸 사직서 · 왜 안 받아줘? 철자 직접 확인)
5. 끝난 뒤 기록: HWANG library 승격(index.json), images/generation-log.json·images/sources, manifest path·sha256, 실제 이미지에 맞춘 _motion.txt 보정, 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`
