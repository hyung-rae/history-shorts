# SH-43 작업 인계

- 현재 작업자: 없음 (2026-11-12 Claude Code 인계완료)
- 기준 커밋: 88be35c
- 최근 작업 (2026-11-11 · Claude Code): 사용자 결정으로 문정왕후 편을 1부(SH-42)·2부(SH-43)로 분할. Notion 행 생성(ID 43, 제작상태 대본 작업중) → new_episode.py, manifest notion_page_id. claims.json은 SH-42 것을 복사(S01~S21·C01~C33, 전부 pending) — 대본 확정 때 각 편에서 안 쓰는 claim은 unused로
- 최근 작업 (2026-11-11 · Claude Code): 2부 대본 v1 초안 script-v1-draft.md(약 523음절·약 99초 추정, 인용 2개), Notion 본문 게시
- 피드백 반영 (2026-11-11, 같은 v1 초안 파일): 을사사화·정미사화 이름 추가(C21 보강·C36), ‘외척의 세상’ 단락(C37 윤원형 졸기·C38 임꺽정 사신 평), 5·6단락 순서 교체, ‘처음 친 발’·‘남겨진 발’ 단락(C39·C40, 백과 요약 → 검수 때 본문 대조), 옛 7·8단락(글을 아는 왕비·마지막 당부) 삭제. 약 625음절·약 118초 추정(목표 초과). 사용자가 Notion에서 읽는 중
- 2부 대본 v1 확정(2026-11-11 사용자 “대본 마무리하자 이걸로”): script-v1.md(원본·근거표)·script.md, 약 559음절·약 106초 추정, 인용 2개. claims C36~C41 추가(실록·백과 web-fetch). 사료 검수 qa/history-review-v1.md 조건부 통과(연결 16 pass·주의 6, 수정필요 0, 같은 세션 가벼운 검수). 대본 학습 SH-43 절·스타일 출처 3곳 추가. Notion 제작상태 프롬프트 작성
- 다음 작업: 2단계 장면표·프롬프트(SH-42와 기준 이미지 공유 검토: 문정왕후·명종·윤원형)
- 기획: episodes/SH-42/기획초안_v01.md 공유(따로 만들지 않음). 분할 조건·첫 줄은 episodes/SH-42/WORK_STATE.md ‘사용자 결정 (2026-11-11)’
- 2부 첫 줄(사용자 확정): “열두 살 왕의 뒤에, 발이 드리워집니다.” · 결말 틀: ‘치맛바람’(v1 훅·결말에서 넘김)
- 2부 소재: 수렴청정(C18~C20), 을사사화(C21), 양재역 벽서(C22), 호통 인용(C24), 왕이 마음대로 못 함(C26), 성격·글(C23), 사직의 죄인(C25), 불교(C28~C30), 한글 유언(C27), 윤원형 몰락(C31). 1부에서 성격(剛狠, C23)을 이미 씀 → ‘글을 알았다’가 2부 반전
- 미확인: 언서 유교를 직접 썼는지(C27), 을사사화·승과 실록 본문(백과 2차)
- Notion 갱신 담당: 현재 이정표 작업자
- Notion 페이지: 415aeb6ca5a9818bae4ccfa1fc28b2a3

공통 절차: docs/협업과_Git.md

## 2단계 · 장면표·프롬프트 (2026-11-11 · Claude Code)

- 사용자 결정: 장면 구성 “이대로 진행”(v1 19숏), 16세기 고증은 15세기 기준 연장(library/eras/joseon-16c.md). SH-42와 함께 진행.
- 사용자 지시 “1부와 2부에 겹치는 등장인물이 많은데 … 이미지로 만들때 고려되게” → 기준 이미지는 **SH-42 소유 시트를 공용**(MUNJEONG·MYEONGJONG-CHILD·MYEONGJONG·YUNIM·YUNWONHYEONG, manifest reference_assets의 `shared`·`prompt`가 SH-42 파일을 가리킴). SH-43 전용 기준 이미지 없음.
- 대본 v2(2026-11-11 사용자 직접 수정본 “sh-43 대본은 아래 처럼 수정했어 다시”, 첫 줄 ‘필재’ 제외 원문 그대로): script-v2.md·script.md, 약 471음절·약 89초. 대본 학습 SH-43 절에 v1→v2 추가, 스타일 규칙(전언형→단정형) 1개 추가·곁가지 출처 추가, script-v1.md 삭제(원본 Git bda98ab). 사료 변경분 qa/history-review-v2-delta.md pass(주의 3: 단정형 2곳·결말 ‘나라와 백성’ → 검토 의견만), C39 unused.
- 장면표 v2 반영: 19→18숏(수렴청정 설명 2숏 삭제, 을사사화 숏은 윤원형 없이 귀양 행렬, 결말 8-1b ‘나라와 백성’ 추가). storyboard.csv·prompts 36개 재생성, manifest cuts·참조(CITY-GATE 추가, EARLIER-KING 삭제). `--stage draft` pass(경고: 기준·장면 이미지 미생성).

## Codex 요청 (2026-11-11 · 기준 커밋 bda98ab + 2단계 커밋)

- **공통 절차·인물 일관성 규칙은 episodes/SH-42/WORK_STATE.md ‘Codex 요청 — SH-42·SH-43 공통’을 따른다.** 기준 시트는 SH-42에서 승인된 것을 그대로 첨부하고, 승인 뒤 이 편 manifest에도 같은 path·sha256을 기록한다. SH-42 장면 19장 다음에 같은 세션에서 이어서 18장을 생성하고, 두 편 같은 인물 합본 모아 보기로 확인받는다.
- 숏별 주의(SH-43):
  - 1-1a·2-1a: SH-42 8-1a와 같은 편전·대나무 발·소년 왕(헐렁한 대홍 곤룡포). 1-1b: 흰 상복·흰 삼베 머리띠, 빈소 시신 보이지 않게.
  - 2-1b: 윤임 관은 벗겨져 바닥에, 폭력·피 없음. 2-1c: 귀양 행렬은 흰옷·관 없음, 포박·사슬·폭력 없음, 윤원형 등장 없음.
  - 3-1a: 윤원형 집안 차림(아이보리 모시 직령·망건), 엽전 없음. 4-1a·4-1b·7-1a: 종이 글씨는 판독 불가 획만.
  - 5-1b 이후 명종은 청년(20~30대) 시트, 그 전은 소년 시트. 8-1a: SH-42 3-2a 치맛자락 모티프와 호응. 8-1b: 백성 상징 장면(특정 인물·관리 없음). 8-1c: 내레이션 짧음(약 2초), 8초 클립에서 끝 프레임 유지.
- 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 영상화 프롬프트 보정, 모아 보기, WORK_STATE·HANDOFF, `--stage draft`.

## Codex 기준 시트 생성 · 2026-11-11

- 공용 기준 시트 3장 생성·원본 크기로 SH-42/images/refs 저장. 생성 도구 image_gen, 프롬프트는 기존 reference-sheet v01.
- 모아 보기: episodes/SH-42/images/SH-42_reference-overview_v01.jpg. 로그: episodes/SH-42/images/generation-log-refs-v01.json.
- 시각 확인: 인물별 색·수염·연령 구분 및 관의 챙 없음 확인. 왕 시트는 즉위 전 소년 복건·청록 포를 별도 도해하지 않아 장면 생성 때 명시 필요.
- 승인 ① 대기. manifest pass·장면 생성은 승인 후 진행. 커밋하지 않음.

- 2026-11-11 사용자 “응 확인했어”: 공용 기준 승인 ①. Codex 장면 생성 진행.

## Codex 장면 생성 · 2026-11-11

- 기준 커밋: 2929d6e. 공용 기준 승인 ①: 사용자 “응 확인했어”.
- 18장 생성 및 선택본 1080×1920 저장. 원본·이전 생성본 로컬 보존, 생성 도구 image_gen.
- 점검: qa/image-review-v01.md. 영상화 프롬프트 실제 이미지에 맞게 보정.
- 사용자 승인 ② 대기. 공통 인물 합본은 episodes/SH-42/images/SH-42_SH-43_character-overview_v01.jpg.
- 자동 보정 1회 뒤 남은 항목은 점검표에 △ 표시. 추가 자동 재생성 안 함.
- 커밋 안 함. 라이브러리 승격은 승인 ②에서 재사용 계획 확인 후 결정.

- 검사: `quality_gate validate --stage draft` pass(구조 검사; 최종 승인과 구분).

## 사용자 피드백 · 2026-11-11

- 2026-11-11 사용자 “8-1b 만 수정하고 나머지는 좋아 / 다음편에도 재사용할 수도 있어”
- 17장 승인, 8-1b만 v02 재생성·영상화 프롬프트 보정, 사용자 재확인 대기. 수정 첫 시도 도구 출력 거절 후 성인 농민 장면으로 생성.
- 기준 시트 LIB-J16-QUEEN·KINGS·YUN_v01 승격(원본 크기·해시 유지), 두 manifest 경로 동시 고정. 커밋 안 함.

## 이미지 확정 · 2026-11-12

- 2026-11-12 사용자 “응 이걸로 하자” — SH-43 8-1b v02 수정본 승인, 두 편 전체 장면 승인 ② 완료
- 18장(8-1b v02 포함) 확정, image·consistency pass. 공용 기준 시트 라이브러리 승격 완료.
- 다음: 4단계 업로드 정보·인계 검수·패키지 작성. 아직 인계완료 아님. 커밋하지 않음.

## 4단계 인계 · 2026-11-12 (Claude Code)

- 사용자 지시 “sh-42, 43 편 이미지 제작 완료했어 다음단계 진행하자”.
- 작성: publish/youtube-upload_v01.md(제목·설명·고정 댓글·태그·AI 공개 설정, 썸네일 사용자 선택 대기), HANDOFF.md 인계본(미확인 범위), qa/handoff-review-v01.md.
- 정리: storyboard.csv 이미지·이미지 프롬프트 경로가 v02 교체 숏(5-1b·6-1a·7-1a·7-1b·8-1b)에서 v01을 가리켜 manifest에 맞춤, 대체된 v01 이미지 프롬프트 삭제(원문 Git). manifest version handoff-01·workflow_stage handoff.
- 지문 510a3900a72b… 네 검수 역할 기록(history는 대본·claims 불변, 판단 유지), `--stage handoff` pass.
- 패키지: deliveries/SH-43_handoff-01_510a3900a72b/ (shots 18개, 이미지 18+모션 18+README, 원본 해시 전부 일치). 이전 패키지 없음.
- Notion: 제작상태 인계완료, 인계패키지·인계일·이미지버전·다음작업 갱신. 커밋하지 않음.
- 다음: 사용자 외부 영상 제작(시작 시 Notion 영상 작업중).
- 2026-11-12 재인계(Claude Code): 사용자 지시(익선관·사모 영상화 변형 재발 방지)로 모자가 나오는 숏의 영상화 프롬프트에 ‘단단한 한 덩어리·머리와 함께만 움직임’ 문장 추가(SH-43은 2-1b·2-1c·3-1b 모자 고정 문장 신규), HANDOFF 모자·카메라 안내 갱신. 동작·카메라·이미지 불변. 지문 8776fa10549c, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_510a3900a72b/ 삭제 → deliveries/SH-43_handoff-01_8776fa10549c/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 사용자 지시(말하는 장면·입술 움직임 자제, 입 모양 최소)로 모든 영상화 프롬프트에 입 모양 유지 문장 추가, 대사 장면 동작을 표정·손 동작으로 교체, 공통 규칙(stage2) 추가. 지문 3549e8cba284, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_8776fa10549c/ 삭제 → deliveries/SH-43_handoff-01_3549e8cba284/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 사용자 피드백(2-2a 인물 독백 영상)으로 모든 영상화 프롬프트에서 narration 줄 제거·무음·작은 연속 움직임·아주 느린 푸시인, 공통 규칙(stage2) 갱신. 지문 86699affa07e, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_3549e8cba284/ 삭제 → deliveries/SH-43_handoff-01_86699affa07e/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 눈물 제외 지시로 7-1b 모션 수정, 공통 규칙(stage2 ‘눈물 표현 제외’) 추가. 지문 c28b05f81968, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_86699affa07e/ 삭제 → deliveries/SH-43_handoff-01_c28b05f81968/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 걷는 인물 관 변형 보고로 2-1c·3-1b 모션 수정(관 전원 묘사·느린 수평 걸음/정지·카메라 고정), 공통 규칙 추가. 지문 d39f91537379, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_c28b05f81968/ 삭제 → deliveries/SH-43_handoff-01_d39f91537379/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 관 숏 머리 정지 문장 추가·머리 움직임 동작 교체(4-1a·6-1a·7-1b(동작 교체)), 공통 규칙 추가. 지문 38e3210719ad, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_d39f91537379/ 삭제 → deliveries/SH-43_handoff-01_38e3210719ad/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 익선관 뒤 꼬리 챙 보고로 익선관 숏 관 문장 교체·카메라 고정, 사모 날개 묘사 정정, 공통 규칙 추가. 지문 7891b102a633, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_38e3210719ad/ 삭제 → deliveries/SH-43_handoff-01_7891b102a633/ 생성, Notion 인계패키지 갱신.
- 2026-11-12 재인계(Claude Code): 4-1c 사모 턱끈 보고로 사모 숏 모션에 턱끈 없음 문장 추가, 공통 규칙 갱신. 지문 74912c768e67, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_7891b102a633/ 삭제 → deliveries/SH-43_handoff-01_74912c768e67/ 생성, Notion 인계패키지 갱신.
- 2026-11-13 재인계(Claude Code): SH-42 규칙 반영 점검 → 1-1a·2-1a·1-1b 모션의 ‘boy’ 제거(1-1b는 죽음 암시 단어 제거·뒷모습 유지 문장). 지문 914c593f43e3, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_74912c768e67/ 삭제 → deliveries/SH-43_handoff-01_914c593f43e3/ 생성, Notion 인계패키지 갱신.
- 남은 위험(외부 영상화 때 확인): 1-1b 이미지에 아이 뒷모습과 흰 천 덮인 빈소가 한 화면(미성년자 정책 위험, 막히면 이미지 교체). 6-1a는 입 벌린 말하는 모습(오디오 실패 시 무음 설정 또는 이미지 교체).

## Codex 요청 · 6-1b v02 (2026-11-13 · Claude Code 작성)

- 경위: SH-42 6-1b가 입을 벌린 ‘말하는 순간’ 이미지 때문에 외부 툴 오디오 생성이 계속 실패했고, 입 다문 이미지로 바꾸자 해결됨(공통 규칙 stage2 ‘말하기·입 모양 최소’). SH-43 6-1b v01은 문정왕후가 이를 드러내고 소리치는 클로즈업이라 같은 실패 위험이 큼. 사용자 결정 “6-1b만 미리 교체”(6-1a는 먼저 영상 시도).
- 생성: `prompts/SH-43_6-1b_v02_image.txt` → `images/SH-43_6-1b_v02.png`(1080×1920, 원본 images/sources/). 첨부: 공용 LIB-J16-QUEEN·KINGS 시트 + 구도 참고로 현행 `images/SH-43_6-1b_v01.png`(편집 가능하면 v01에서 입·표정만 바꾸는 방식 우선).
- 꼭 지킬 것: 입을 꼭 다물고 턱에 힘을 준 분노(벌린 입·보이는 이 없음), 내려다보는 매서운 눈빛과 내린 눈썹. 눈물 없음. 얼굴·쪽머리·비녀·자줏빛 저고리·방·촛불·앞쪽 흐릿한 명종의 익선관과 붉은 어깨는 v01 그대로. 자동 재생성 1회.
- 끝난 뒤: 사용자 확인 → manifest 6-1b image·image_prompt·sha256·storyboard.csv를 v02로, v01 이미지 프롬프트 삭제, `SH-43_6-1b_v01_motion.txt`를 실제 이미지에 맞춰 보정(입 다문 채 정지·‘open mouth’·‘shouting’ 문구 삭제, 눈썹·어깨만 미세, 오디오 줄은 `Silent clip: no dialogue, no voices, no breathing, sighing or other vocal sounds. Audio: soft, quiet room tone only, no music.`, 익선관 고정·카메라 고정 유지), 점검표 절·모아 보기, 재인계(지문·review·패키지·Notion).

## Codex 추가작업 · 2026-11-13 · 6-1b v02

- 기준 커밋 dd9dcc2. 사용자 “sh-43 추가작업 진행해”에 따라 요청된 6-1b만 편집 생성(image_gen, 1회).
- 입 다문 분노 표정 후보: images/SH-43_6-1b_v02.png. 원본 sources/·generation-log-6-1b-v02.json 보존, 점검 qa/image-review-v01.md 추가.
- 사용자 승인 대기. 승인 후 manifest·storyboard·모션·모아 보기·인계 지문·패키지·Notion 갱신. 현행 인계본 유지, 커밋 안 함.

## 6-1b v02 확정·재인계 · 2026-11-13 · Codex

- 사용자 “응 이걸로 하자” 승인. manifest·storyboard·입 다문 모션·HANDOFF·모아 보기 v03·검수 기록 반영, 대체된 v01 이미지 프롬프트 삭제(Git 기록 보존).
- handoff 검사 pass(경고 0), 지문 5487d41c43d5. 패키지 `deliveries/SH-43_handoff-01_5487d41c43d5/`: 18개 이미지·18개 모션 원본 바이트 일치 확인.
- 이전 패키지 삭제: deliveries/SH-43_handoff-01_914c593f43e3.
- Notion 인계패키지·이미지버전·다음작업 갱신 완료. 현재 작업자 없음. 커밋하지 않음.
- 2026-11-13 재인계(Claude Code): 사용자 결정으로 1-1a는 SH-42 8-1a 영상 클립 재사용(HANDOFF 안내, 01_1-1a는 예비). 지문 1202fea5bef2, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_5487d41c43d5/ 삭제 → deliveries/SH-43_handoff-01_1202fea5bef2/ 생성, Notion 인계패키지 갱신.
- 2026-11-13 재인계(Claude Code): 2-1c 새로 들어온 죄인 모자 보고 → 모션의 잘못된 ‘포졸 관’ 묘사 삭제, 모두 맨머리·상투·머리쓰개 없음, 짧은 걸음·새 인물 진입 없음. 지문 fc2553b48dec, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_1202fea5bef2/ 삭제 → deliveries/SH-43_handoff-01_fc2553b48dec/ 생성, Notion 인계패키지 갱신.
- 2026-11-13 영상 결과(사용자): 2-1c 수정본으로 생성됨. 사용자 판단: 프롬프트를 길게 해도 큰 의미 없음 → 앞으로 이미지에 있는 인원만으로 동작을 짜는 쪽(stage2 ‘이미지에 있는 인원만으로’ 규칙 초안, 사용자 검토 예정).
- 2026-11-13 재인계(Claude Code): ‘이미지에 있는 인원만으로’ 초안을 3-1b·8-1b·4-1a에 적용(짧은 걸음·새 인물 없음·맨머리 명시, 4-1a 관 묘사를 실제 천 관으로 정정). 지문 457b0cbd5968, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_fc2553b48dec/ 삭제 → deliveries/SH-43_handoff-01_457b0cbd5968/ 생성, Notion 인계패키지 갱신.
- 2026-11-13 재인계(Claude Code): 5-1a 품질 저하 보고 → 5-1a·5-1b·7-1a 모션을 자세 유지·작은 움직임으로 교체, stage2 ‘어려운 동작은 자세 유지와 주변 움직임으로’ 초안 추가. 지문 926edbae97f0, handoff pass. 이전 패키지 deliveries/SH-43_handoff-01_457b0cbd5968/ 삭제 → deliveries/SH-43_handoff-01_926edbae97f0/ 생성, Notion 인계패키지 갱신.

## Codex 요청 · 5-1a v02 (2026-11-13 · Claude Code 작성)

- 경위: 5-1a 영상 품질이 나쁨(발 말기·일어서기·두 궁녀 동시 동작). 모션을 ‘모두 자세 유지’로 바꾸자 v01의 반쯤 일어선 자세·발을 들어 올리는 팔이 8초 내내 멈춰 어색할 수 있음. 사용자 결정 “이미지도 고쳐야할것 같은데”.
- 생성: `prompts/SH-43_5-1a_v02_image.txt` → `images/SH-43_5-1a_v02.png`(1080×1920, 원본 images/sources/). 첨부: 공용 LIB-J16-QUEEN 시트 + 구도 참고로 현행 `images/SH-43_5-1a_v01.png`(편집 가능하면 v01에서 자세·발만 바꾸는 방식 우선).
- 꼭 지킬 것: 발은 이미 끝까지 말려 들보 아래 묶여 있음. 문정왕후는 낮은 단 위에 똑바로 선 정지 자세, 두 손 앞에 모음, 차갑고 위엄 있는 정면 시선. 궁녀 둘은 단 양 끝에서 손 모으고 고개 살짝 숙인 채 발에 손대지 않음. 움직이는 중인 사람 없음. 빈 어좌·병풍·편전·빛·얼굴·복식은 v01 그대로. 자동 재생성 1회.
- 끝난 뒤: 사용자 확인 → manifest 5-1a image·image_prompt·sha256·storyboard.csv를 v02로, v01 이미지 프롬프트 삭제, `SH-43_5-1a_v01_motion.txt`를 실제 이미지에 맞춰 보정(모두 선 자세 유지, 술·옷자락·먼지·빛만 움직임, 느린 푸시인, 무음 유지; stage2 ‘어려운 동작은 자세 유지와 주변 움직임으로’), 점검표 절·모아 보기, 재인계(지문·review·패키지·Notion).

## Codex 추가작업 · 2026-11-13 · 5-1a v02

- 기준 커밋 80faa21. 사용자 “sh-43 추가 작업 진행해줘” → 최신 Codex 요청 5-1a v02 편집 생성 1회.
- images/SH-43_5-1a_v02.png(1080×1920), 원본 sources/·generation-log-5-1a-v02.json 보존. 점검표 추가. 발 완전히 말림·세 사람 모두 선 정지 자세 확인.
- 사용자 승인 대기. 승인 후 manifest·storyboard·모션·모아 보기·인계 검수·패키지·Notion 갱신. 현행 인계본 유지. 현재 작업자 없음, 커밋하지 않음.

## 5-1a v02 확정·재인계 · 2026-11-13 · Codex

- 사용자 “응 확정” 승인. manifest·storyboard·모션·HANDOFF·검수 기록·모아 보기 v04 갱신. 대체된 v01 이미지 프롬프트 삭제(원문 Git).
- handoff 검사 pass(경고 0), 지문 ba4d8489511e. 패키지 `deliveries/SH-43_handoff-01_ba4d8489511e/`: 이미지 18개·모션 18개 원본 바이트 일치, README 숏 순서 확인.
- 이전 패키지 삭제: deliveries/SH-43_handoff-01_926edbae97f0.
- Notion 인계패키지·이미지버전·다음작업 갱신 완료. 현재 작업자 없음, 커밋하지 않음.

## 업로드 예약 · 2026-11-16 (Claude Code 기록)

- 사용자 업로드·예약: 2026-11-22 20:00 공개, https://youtube.com/shorts/gieTimOTfHs (길이 1:42, 제목 앞부분 “조선에서 가장 센 치맛바람? 문정왕후와 아들 명종”).
- Notion 업로드 예정·업로드URL·완료일 2026-11-22·다음작업 기록. 로컬 인계 패키지 deliveries/SH-43_handoff-01_ba4d8489511e/ 삭제(stage5).
- 다음: 공개 후 Notion 업로드완료·게시제목(사용자), 회수는 요청 시.

- 2026-11-20 Claude Code: 사용자 “업로드일은 월 수 금 저녁 8시로 고정, 문정왕후2부는 일요일에서 월요일로 바꿨어” → 공개 2026-11-23(월) 20:00, 업로드 정보·Notion 완료일·다음작업 갱신. 공개 후 최종 업로드 대본 회수 필수(작업자가 먼저 물음, stage5).

## 최종본 회수 (2026-11-21 · Claude Code)

- 사용자 붙여 넣기 최종본을 script-final.txt에 저장(맨 앞 ‘필재’는 내레이터 이름이라 제외). 바뀐 곳은 3단락 ‘탐관오리가 판을 치면서’ 삭제 1곳, 새 주장 없음 → claims_rechecked true.
- 게시 기록: 제목 ‘조선에서 가장 센 치맛바람? 문정왕후와 아들 명종’(publish/ 기록의 앞부분, 전체는 YouTube Studio 기준), https://youtube.com/shorts/gieTimOTfHs, 2026-11-23(월) 20:00 예약 공개. completion-record 업로드완료(공개일 기준), `--stage final` pass.
- 학습: 대본_수정_학습.md ‘SH-43 · v2 → 업로드 최종본’, 스타일 규칙 사례 추가. Notion 게시제목·대본버전·다음작업 갱신(제작상태는 공개 전이라 업로드 예정 유지).

## 공개 확인 · 2026-11-26 (Codex)

- YouTube 채널 Shorts 탭에서 해당 영상의 공개와 전체 게시 제목을 확인했다. 예약 기록의 공개일을 유지하고 완료 기록과 업로드 정보의 게시 줄에 전체 제목을 반영했다.
- 최종 검사 통과 후 Notion 제작상태를 업로드완료로 갱신하고 게시제목·업로드URL·완료일·다음작업을 반영했다.
