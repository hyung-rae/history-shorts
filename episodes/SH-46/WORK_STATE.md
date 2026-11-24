# SH-46 작업 인계

- 현재 작업자: 없음 — 인계완료(2026-11-16, 재인계 handoff-02 2026-11-21, handoff-04 2026-11-22), 외부 영상 제작용 재인계 완료
- 기준 커밋: 0b1c4e2
- 최근 작업: 2026-11-16 대본 v2 확정(사용자 “대본 이걸로 확정”, 약 93초 추정) — script.md(확정 내레이션)·script-v2.md(근거표·수정 기록). claims.json에 K24·E06~E09·U17 추가. 학습 기록 docs/production/대본_수정_학습.md SH-46 절, 스타일 규칙 3곳 출처 추가. 삭제: history/script-v1-draft.md(옛 초안, 원본 Git fb5a1b0), script-v2-draft.md → script-v2.md로 이름 변경. 후속 주제 후보 Notion 주제 후보 DB에 등록(광해군 즉위 뒤 — 임해군·영창대군·인목대비)
- 최종 대본: 2026-11-16 사용자 최종본 “이게 sh-46 최종 대본이야 일단은” 반영(약 458음절·87초 추정). ‘위상’ 줄 삭제 → C09·P16 unused, 4단락 첫 줄을 4-1a(왕)+3-1c(세자)로 나눔(사용자 결정), 3-1c를 4-1 컷으로 이동. 변경 표는 script-v2.md ‘확정 뒤 최종 수정’, 학습 기록 행 추가
- 사료 검수: 2026-11-16 기본 검수 pass(qa/history-review-v2.md, 조건부 통과·주의 9, 수정필요 0). claims 연결 47 pass·미사용 30 unused, K24 출처 U18(백과 의인왕후) 추가
- 2단계: 2026-11-16 장면 18숏(전부 영상화, 약 324크레딧)·참조(기준 시트 1장 SEONJO·GWANGHAE·INMOK, 나머지 글 참조 16) 사용자 확인 “이대로 진행”, 고증은 library/eras/joseon-16c.md 선조대 보충 절(연장, [재구성]). prompts/ 기준 시트 1 + 숏별 _prompt·_motion 36, storyboard.csv, manifest(draft) 작성, `--stage draft` pass
- 이미지: 2026-11-16 Codex 기준 시트(승인 ① “응 이모습으로 확정”)·장면 18장 생성, 사용자 피드백 4차 보정, 6-1a v06 사용자 확정. Claude Code 확인 뒤 영상화 프롬프트 18개 stage2 양식 복원(아래)
- 장면 승인 ②: 2026-11-16 사용자 “승인할게”(모아 보기 images/SH-46_scene-overview_v05.jpg). 18숏 review_status·qa/review.json image·consistency pass(지문은 4단계)
- 라이브러리 승격: LIB-J16-GWANGHAE-INMOK v01(기준 시트 원본 그대로, 사용자 선택 “광해군·인목왕후 승격”, 후속 편 ‘광해군 즉위 뒤’ 재사용 계획). 선조는 승격하지 않음(같은 시트에 있으나 index에 대상 아님으로 명시). manifest GWANGHAE·INMOK 참조에 library_id·library 경로
- 업로드 정보: 2026-11-16 publish/youtube-upload_v01.md 작성(사용자 확인 대기). 고정 댓글은 미사용 C21·C22·C24(명의 세자 책봉 거부) 근거, 횟수 4/5 엇갈림 기록
- 업로드 정보 사용자 확인: 2026-11-16 “응 확인했어”
- 인계: 2026-11-16 HANDOFF.md 미확인 범위 작성, manifest handoff-01, 지문 8daa9c0aa4743c3f963c236f142a8466495a0970f726a59d1f034e76b8fc6ef4로 review.json 네 역할 pass, `--stage handoff` pass. 패키지 deliveries/SH-46_handoff-01_8daa9c0aa474/(README + shots 18폴더, 이전 패키지 없음). Notion 인계완료
- 재인계: 2026-11-21 사용자 요청 “이 기준으로 sh-46 패키징 다시”(stage2 ‘카메라가 이야기하고 인물은 멈춘다’, SH-32 방식). 영상화 프롬프트 18개의 Motion·Camera 줄만 다시 씀(파일명 유지, 옛 내용은 Git 75c8b5e), 이미지·대본 변경 없음. HANDOFF.md 카메라 안내 갱신, manifest handoff-02, 지문 6c1ee631b4fe…로 review.json 네 역할 갱신(history·image·consistency 판정 유지), `--stage handoff` pass. 패키지 deliveries/SH-46_handoff-02_6c1ee631b4fe/, 이전 패키지 SH-46_handoff-01_8daa9c0aa474 삭제. Notion 인계패키지·이미지버전·인계일 갱신(Claude Code)
- 재인계 handoff-03: 2026-11-22 사용자 요청 “sh-46 패키징 다시”(stage2 ‘숏별 모델’ 신설 뒤). 영상화 프롬프트 18개 첫 줄에 `Flow model:` 줄만 추가(본문 변경 없음): Veo 3.1 Lite 2-1c 1숏, Omni 1.2 Flash 17숏, 예상 418크레딧. 작성 세션 초안은 3-1b도 Veo였으나 독립 검수(Claude Code 서브에이전트, 이미지 18장 열람)가 수행원 관이 화면 1/3로 커서 ‘애매하면 Omni’로 지적 → Omni로 수정. 지문 갱신은 사용자 선택 “2번(독립 검수)”으로 검수 에이전트가 review.json 기록(a525ae50…), `--stage handoff` pass. HANDOFF.md 모델 안내, manifest handoff-03. 패키지 deliveries/SH-46_handoff-03_a525ae50e2d4/, 이전 패키지 SH-46_handoff-02_6c1ee631b4fe 삭제
- 다음 작업: 편 이미지 zip을 구글 드라이브에 백업(docs/협업과_Git.md) → 외부 영상 제작(6-1a·6-1b 영상 툴 통과 여부를 stage2 예외 줄에 기록) → 업로드 뒤 stage5
- Notion 재인계: Codex가 인계패키지·이미지버전·다음작업을 handoff-04로 갱신(2026-11-22)


## Codex 요청 (2026-11-22 · 기준 커밋 38a02bd) — 3-1a 관원 사모 재보정

사용자 지적(외부 영상 작업 중): “SH-46_3-1a_v02 이미지 지금 보니깐 신하들 모자가 이상하네 코덱스에서 이미지 다시 만들어야할것 같아”. 원인 분석은 docs/production/이미지_수정_학습.md ‘인계 뒤 발견: 3-1a v02 관원 사모’.

1. 생성: `prompts/SH-46_3-1a_v03_prompt.txt`로 편집 보정. 바탕 이미지는 `images/SH-46_3-1a_v02.png`, Image 2(사모 형태 참조)는 `images/SH-46_5-1a_v04.png`. 기준 시트는 첨부하지 않는다(익선관이 섞이지 않게).
2. 숏별 주의: 고칠 곳은 왼쪽 관원 둘의 사모뿐이다. 앞 관체, 더 높은 뒤 관체, 뒤쪽 아래에 붙은 날개로 만들고 챙과 원판은 없게 한다. 왕·세자 익선관, 얼굴, 손, 인원 4명, 붉은 하늘은 v02 그대로 둔다. ‘낮게·돌출 제거’ 같은 부정 지시는 쓰지 않는다(이번 실패의 원인).
3. 자체 확인: 원본 크기로 열어 관원 두 사람의 사모를 5-1a v04 승지 사모와 대조한다. 확인할 것은 앞·뒤 관체, 날개 위치, 챙 없음이다. 익선관 쌍뿔이 관원에게 옮겨 가지 않았는지도 본다. 안 되면 1회 더 보정하고, 그래도 안 되면 멈추고 보고한다.
4. 사용자 확인: 3-1a v02와 v03을 나란히 보여 준다. 5-1c v02도 같은 증상(낮은 두건 + 귀 같은 날개)이 약하게 있다. 고칠지는 사용자에게 묻는다. 고친다면 같은 방식으로 `SH-46_5-1c_v03_prompt.txt`를 만든다.
5. 끝난 뒤 기록: generation-log, images/sources, manifest 3-1a의 image·image_prompt·image_sha256 갱신. 글 참조 OFFICIALS의 설명도 ‘low’ 대신 구조 설명으로 바꾼다. 3-1a 영상화 프롬프트의 관원 관 문장을 새 이미지에 맞추되 `low, smooth` 표현은 빼고 앞·뒤 관체로 적는다. 이어서 qa/image-review, 모아 보기, 이 파일, HANDOFF, `--stage draft`를 갱신한다. 이미지가 바뀌면 지문이 바뀌므로, 이미지·일관성 검수를 다시 하고 handoff-04로 재인계한다(작업자).
6. 사용자 진행 중 작업: handoff-03 패키지의 05_3-1a는 영상화를 미룬다. 나머지 숏은 그대로 진행한다.

### 3-1a·5-1c 보정 결과

- v02와 5-1a v04를 첨부해 한 번 보정했다. 이미지 원본·선택본과 로그를 저장하고 manifest·장면표·영상화 프롬프트를 갱신했다.
- 비교: images/SH-46_3-1a_compare_v02-v03.jpg. 전체 모아 보기: images/SH-46_scene-overview_v09.jpg.
- 3-1a v03은 사용자 “응 다 보정해줘”로 확정. 5-1c v03은 사모 보정본. v04에서는 사용자 지시에 따라 이 컷에 엎드린 광해군의 익선관만 편집했다. 비교: images/SH-46_5-1c_compare_v03-v04.jpg. 사용자가 v04 형태를 거절했다. 원래 두 갈래 길이가 짧아 보였다고 설명한 뒤 “두갈래말고 합쳐서 하자”로 결정했다. v05는 v03에서 두 갈래 외곽만 하나로 합쳤다. 비교: images/SH-46_5-1c_compare_v03-v05.jpg. v05 사용자 승인 “그래 일단 이걸로하고 마무리하자”.
- 3-1a v03·5-1c v05 이미지·일관성 재검수, handoff 검사 통과. 현행 패키지 deliveries/SH-46_handoff-04_2983621d7a84/ (README·18숏 이미지/모션 쌍 확인). 이전 패키지 SH-46_handoff-03_a525ae50e2d4 삭제. 두 컷의 구버전 프롬프트를 정리했으며 로컬 생성 원본·선택 이력은 보존했다.

## 영상화 프롬프트 수정 — 인물 걷기 (2026-11-22, Claude Code)

- 사용자 보고: 4-1c를 영상화했더니 “신하가 갑자기 화면에 중앙으로 걸어다니는거야”. 원인(추정)은 handoff-02의 옆 이동 카메라였다. 출발점(세자)과 도착점(왕)이 이미 화면 안에 있어 이동할 거리가 없었고, 화면 가운데는 빈 마루였으며, 인물을 제자리에 묶는 문장이 없었다.
- 대화로 준 수정본(다가가기 카메라 + 두 사람 제자리 고정)을 사용자가 Flow에서 시험했다. 결과 “응 제대로 나왔어”. 같은 내용을 4-1c_v01_motion에 반영했다.
- 옆 이동을 쓰는 2-1a·3-1a(v03)·3-1c·6-1c 모션에 인물별 자세 유지 + `Nobody walks …` 문장을 추가했다(카메라는 유지). stage2 규칙 ‘옆 이동은 이동할 거리가 있을 때만, 인물은 제자리 고정’ 신설.
- 이 변경도 handoff-04에 포함한다(3-1a·5-1c 이미지 교체와 함께). 이미 만든 클립은 다시 만들 필요가 없다.

## 이미지 단계 기록 (2026-11-16)

Codex 요청(기준 커밋 941adf2)은 완료됐다. 요청 원문은 Git 0b1c4e2의 이 파일에 있다.

- 기준 시트 `images/SH-46_reference-sheet_v01.png` → 승인 ① 뒤 SEONJO·GWANGHAE·INMOK status pass. 생성 로그 generation-log-reference-v01.json.
- 장면 18장: 네이티브 941×1672 원본은 images/sources, 선택본은 1080×1920(project-settings.json image_output). 3-1a·3-1c·5-1c는 작업자 보정 v02(사모 높이·먼 의병 뒷모습). 로그 generation-log-scenes-v01·v02.json.
- 사용자 피드백 보정: 5-1a v04(사모 앞·뒤 관체), 6-1b v02(강보 아기), 6-1a v06(왼손 소매→손목→손등 연속, v05 손 숨김은 거절). 로그 generation-log-feedback-v01~v04.json. 차수별 내용은 qa/image-review-v01.md, 원인·재발 방지는 docs/production/이미지_수정_학습.md.
- 6-1a v06 사용자 확정(“그래 이제 자연스럽다 확정해주고 …”) → manifest 6-1a pass. 다른 숏과 qa/review.json image·consistency는 승인 ② 전까지 pending. 확정된 6-1a의 v01~v05 프롬프트는 정리, 이미지·로그는 보존.
- 승인 ② 뒤 미선택 프롬프트 14개(3-1a·3-1c·5-1c v01, 5-1a v01~v03, 6-1b v01) 삭제, 원본은 Git 580c54d. 미선택 이미지는 로컬 images/·images/sources에 보존(Git 제외라 지우지 않음).
- 사료 검수 지문은 이미지·프롬프트 입력이 늘어 현행과 달라질 수 있다. 4단계 최종 검수 때 범위 확인 후 재기록.

## Claude Code 확인·모션 복원 (2026-11-16)

- Codex 결과 확인: 18장·기준 시트 열람(6-1a·5-1a·7-1a·3-1b·6-1b 원본 크기), manifest·장면표·해시 연결 정상, `--stage draft` pass.
- 영상화 프롬프트 18개가 stage2 규칙과 어긋났다: 내레이션 길이 줄 재도입, 관 ‘한 덩어리’·머리 고정·Motion 끝 문장 축소·누락, 6-1a·6-1b에 baby·infant. 원인은 history-video-prompts 스킬 11줄의 옛 양식.
- 사용자 결정 “stage2 양식 복원”: Codex가 이미지에 맞춘 장면 문장·동작·인원·손/소품 보존은 유지하고 18개를 stage2 양식으로 다시 씀. 5-1a 승지 사모는 보이는 날개 1개로, 3-1b 수행원 관 모양 추가. 스킬 11줄 수정.
- 사용자 결정 “이미지 유지, 단어만 뺌”: 6-1a v06·6-1b v02 강보 아기 이미지 유지, 모션은 겉모습 표현. stage2 아기 규칙에 SH-46 예외 줄, 이미지_수정_학습 1번 보강, joseon-16c 영창대군 행 갱신. 영상 툴 차단 시 꾸러미 이미지로 재생성하고 결과를 stage2 예외 줄에 기록.
- 기록 정리: HANDOFF·qa/image-review-v01.md·이 파일의 영어 중복 기록과 옛 해시·메모를 한국어 현행 상태로 정리. Notion 제작상태·다음작업·이미지버전 갱신.

공통 절차: docs/협업과_Git.md

## 6-1d 영상화 재시도 · 2026-11-22

- 외부 영상에서 신하 사모가 변형됐다. 사용자가 신하 머리를 숙인 채 고정하도록 요청했다. 6-1d v01 모션에서 신하 네 명의 고개·목·어깨를 시작 각도와 위치로 고정하고 카메라도 고정했다. 왕의 호흡과 등불만 움직인다.
- 원본 모션만 갱신했다. 6-1d 재시도는 현행 prompts 파일을 사용한다. handoff-04 패키지는 보정 전 모션이라, 재패키징 시 변경 지문으로 재검수한다.

## 최종 대본 회수 · 2026-11-22

- 사용자 메시지의 대본 본문을 script-final.txt에 원문 그대로 저장. completion-record.json에 인계 대본과의 변경을 기록하고, 바뀐 주장·해석을 qa/history-review-v2.md에 대조했다.
- returned 검사 통과. 게시 제목·URL·실제 공개 여부 확인 뒤 게시 기록을 채운다.
- 회수본 편집 학습을 대본_수정_학습.md의 SH-46 절에 추가했다. 전망을 단정형으로 바꾼 사례를 기존 스타일 규칙에 추가했다.

## 업로드 예약 · 2026-11-22

- 사용자 예약 완료 알림과 영상 URL https://youtube.com/shorts/1aB4byFVZ2c를 기록했다. Notion 제작상태를 업로드 예정으로 갱신했다. 기존 공개 예정일 2026-11-27 유지, 실제 예약 시각과 게시 제목은 확인 대기. 최종 대본은 회수 완료(returned pass).
- 2026-11-22 사용자 승인 “응 삭제해줘”에 따라 로컬 deliveries/SH-46_handoff-04_2983621d7a84/ 삭제. 작업자 Codex.
