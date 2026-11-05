# SH-36 작업 인계

- 현재 작업자: 없음 · 4단계 인계완료(2026-11-05, Claude Code)
- 현재 공정: 4단계 인계완료(2026-11-05) · 패키지 deliveries/SH-36_images-v01_54aa7a6afc3c/(로컬 폴더) · handoff pass · Notion 인계완료 · 다음: 사용자 외부 영상 제작 → Notion 업로드완료 직접 기록
- 출발: 사용자 지시(2026-11-05) — 세종 대 황희의 거듭된 사직·은퇴 거절(웃음 포인트) + 덜 알려진 사실(고려 때 관직 진출 등)
- Notion: SH-36 (제작상태 인계완료, 인계일 2026-11-05) https://app.notion.com/p/40faeb6ca5a981a7ae9afd56da9fbb14
- 근거: claims.json C01~C45 · 대본 연결 25 pass, 20 unused · C35 text 안건 오기 정정(주 조율자)
- 다음 작업: 외부 영상 제작·업로드(사용자). 로컬 회수는 요청 시(stage5)
- 4단계(2026-11-05): publish/youtube-upload_v01.md, HANDOFF.md 인계본·미확인 범위, review.json 네 역할 지문 daed42… → manifest version images-v01 통일 후 54aa7a6afc3c로 갱신(사료·이미지 판단 변경 없음, script·claims 불변 확인), handoff 담당자 점검 pass
- 2단계 진행(2026-11-05): storyboard·프롬프트 v01 작성, draft pass. 사용자 요청으로 17장→12장(옛안 history/). 썸네일 문구 A 확정(황희 / 일흔에 낸 사직서 / 왜 안 받아줘?). manifest 갱신으로 history 검수 지문은 인계 전 재기록 필요(대본·claims 불변)
- 검수 주의(프롬프트·설명란): C10 소환 주체는 상왕 태종(세종이 불렀다 금지) · C25 시는 도승지 김돈에게 부침(왕에게 바치는 장면 금지)
- 사용자 결정(2026-11-05): 훅 A, 서달 사건·황금 대사헌 제외 · library/eras/joseon-15c.md의 SH-36·SH-37 보충 절은 커밋할 때 함께 넣음(사용자 확인)
- Notion 갱신 담당: 작업자

## 장면·썸네일 실행 결과 (2026-11-05)

- 기본 제공 image_gen으로 장면 12장·썸네일 1장 생성, 승인 기준 HWANG·SEJONG만 숏별 manifest에 따라 첨부. 6-1b는 이미지 첨부 없이 글 참조 사용.
- 기준 승인 ①: 사용자 “응 이걸로하자”. LIB-J15-HWANG v01 승격 완료. SH-37 파일은 수정하지 않았고 같은 library를 사용할 수 있음.
- 선택본: images/SH-36_<숏ID>_v01.png(5-1b만 v02), 장면 모아 보기: images/SH-36_scene-overview_v01.jpg. 전부 1080×1920, 원본 941×1672 별도 보존.
- 썸네일: images/SH-36_thumbnail_v01_1080x1920.jpg. 실제 문구 “황희 / 일흔에 낸 사직서 / 왜 안 받아줘?” 확인.
- 점검표: qa/image-review-v01.md. 실제 좌우·소품 시작 상태로 motion 12종 보정. manifest path·sha256, storyboard 선택본/프롬프트 경로, project-settings 현황 갱신.
- 5-1b의 불필요 안석·보따리로 1회 재생성, v01 rejected 보존 → v02 선택. 다른 숏 재생성 없음.
- 한계: 2-1a의 27세는 성숙하게 표현, 2-1b·5-1b 측후면 얼굴 확인 제한, 글 참조 소품의 작은 문양·방석 주름 차이. 용보 발톱 수 미확정. 자세한 범위는 점검표.
- 사용자 승인 ②: 2026-11-05 사용자 “응 확정할게” — 장면 모아 보기 v01의 12장(5-1b는 v02) 및 문구 A 썸네일 v01 승인 ②. 점검표에 기록한 재구성·판독 한계 유지, 검수 생략 결정 아님.
- review image·consistency와 숏별 review_status pass 확정. history 기존 검수는 보존(인계 전 입력 지문 변화 재확인 필요).
- draft 검사 pass. 3단계 완료 기록만 확정, Notion은 인계완료 이정표 전이라 이미지 작업중 유지. 커밋·푸시 없음.

## Codex 실행 기록 (2026-11-05 · 최초 기준 생성 시점)

- 후속 승인: 2026-11-05 사용자 “응 이걸로하자” — HWANG 기준 v01 승인 ① 및 SH-37 공유용 library 승격 진행
- 승격 완료: LIB-J15-HWANG v01 (원본 SHA256 유지). 아래 승인 대기 문구는 최초 생성 시점 기록.

- HWANG 기준 v01: images/refs/SH-36_REF-HWANG_v01.png. 원본 해상도 유지. 모아 보기: images/SH-36_reference-overview_v01.jpg.
- 기본 제공 image_gen 사용. 생성 로그·제출 프롬프트·원본 위치·해시: images/generation-log.json, images/sources/.
- 실제 시각 점검: qa/reference-review-v01.md. 50세·70세·80대 후반 얼굴 선명·골격 유사. 3/4 확대 사모 상단이 화면 경계에 근접/일부 잘리나 정면 전신에서 전체 관 확인 가능. 재생성 0회.
- manifest HWANG path·sha256 기록, status는 pending(사용자 승인 ① 전). library 승격 미실행. image·consistency 최종 pass 미기록.
- Notion 조회 결과 이미지 작업중 확인. 단계 변경이 없어 쓰기 없음.
- draft 검사 pass(공정 구조 검사). 장면 12장·썸네일은 승인 ① 뒤 진행. 커밋 없음.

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
