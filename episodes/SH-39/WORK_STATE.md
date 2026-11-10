# SH-39 작업 인계

- 현재 작업자: 없음 (4단계 인계 완료)
- 기준 커밋: ed0c10a
- 최근 작업: 기획초안_v01, claims.json(C01~C17, 전부 pending), script-v1.10(전체 다듬기) · v1~v1.9는 history/ (2026-11-09)
- 다음 작업: 외부 영상 제작·업로드(사용자). 썸네일은 장면 이미지 중 사용자 선택.
- Notion 갱신 담당: Codex (현재 제작상태 이미지 작업중 확인, 단계 변경 때만 갱신)

공통 절차: docs/협업과_Git.md

## 시작 경위 (2026-11-09)

- 채널 반응 분석(황희 편만 추가 확산, 사관 편 구독 전환 1위, 의자왕 편 최하위) 뒤 후보 DB에서 사용자 선택
- 후보 DB: ⑤ 한명회(413aeb6ca5a981688ae3f8ffeb5713cc), ⑥ 세조 회식(413aeb6ca5a98154878bdd4848890777, 귀띔 일화만 사용) 모두 제작 전환·SH-39 연결
- 사용자 방향: 눈치 빠르고 지략가였던 모습 중심, 신숙주 귀띔 포함, 압구정으로 시작 가능

## 사용자 결정 (2026-11-09)

- 압구정 제외(주제와 동떨어짐). 조사 기록은 기획초안 ‘남은 확인’의 제외 기록에만 남김
- 훅: 회식 귀띔. 결말: 상승으로 닫기
- 추가: 세조를 왕으로 만든 뒤 세조의 아들(예종)·손자(성종)에게 딸을 시집보냄, 성종이 사위. 사용자 표현 ‘세조 아들들’은 아들·손자로 바로잡음
- 미해결: C08 귀띔 일화 원전(『소문쇄록』 귀속 포함) 한국고전종합DB 본문 미확인

## 1단계 완료 (2026-11-09 · Claude Code)

- 대본 확정 v1.10(사용자 “대본 이걸로 마무리하고 이미지+모션프롬프트 작업 시작하자”) → script.md
- 독립 사료 검수: qa/history-review-v1.10.md, 조건부 통과(수정필요 0, 주의 6), claims pass 11·unused 6, review.json history pass(지문은 인계 때)
- 대본 학습: docs/production/대본_수정_학습.md SH-39 절, 사용자_대본_스타일.md 규칙 3곳에 SH-39 출처 추가. history/(v1~v1.9)는 b1b3b3c에 커밋 뒤 ed0c10a에서 삭제 완료

## 2단계 진행 (2026-11-09 · Claude Code)

- 장면표 18숏(영상화 18, 정지 0, 예상 크레딧 18×18=324), 숏별 image/motion 프롬프트 v01, 기준 시트(SEJO·HMH·SSJ 한 장) v01, `--stage draft` pass. 썸네일은 만들지 않음(사용자 결정 2026-11-09: 장면 이미지 중 사용자가 고름)
- 참조: 이미지 SEJO·HMH·SSJ(신규), BIN-COSTUME(라이브러리 재사용, 4-1b 신부 복식), 나머지 글 참조
- 시대 고증: library/eras/joseon-15c.md ‘세조대 보충’ 추가
- 장면 구성: 사용자 확인 2026-11-09 “그대로 진행할꺼야” (manifest scene_plan_approval)

## Codex 요청 (2026-11-09 · 기준 커밋 964882a + 미커밋 SH-39 2단계 변경. 커밋 후 해시로 갱신)
1. 생성 순서: 기준 이미지(prompts/SH-39_reference-sheet_v01.txt, SEJO·HMH·SSJ 한 장) → 사용자 승인 ① → images/refs/SH-39_REF-CAST_v01.png 저장, manifest SEJO·HMH·SSJ path·sha256·status → 장면 18장(storyboard 순서: 1-1a ~ 5-2a). 썸네일은 만들지 않음(AGENTS.md)
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조만(SEJO·HMH·SSJ는 같은 기준 시트 한 장, 4-1b만 library/refs/joseon-15c/LIB-J15-BIN-COSTUME_v01.png 추가). 나머지(BANQUET·OFFICIALS·PRINCE·SERVANT·EUNUCH·SSJ-HOUSE·HMH-HOUSE·SUYANG-ROOM·THRONE-HALL·WEDDING·YOUNG-KING·GATE-1452·VISITORS)는 프롬프트 안 글 참조
3. 숏별 주의
   - 인물 구별: 세조=대홍 곤룡포·금 용보·익선관·짙은 수염, 한명회=마른 얼굴·가는 눈·염소수염·탁한 짙은 붉은 단령, 신숙주=둥근 얼굴·단정한 수염·짙은 남색 단령. 한명회·신숙주 포 색이 섞이지 않게
   - 연도별 복식: 2-1a·2-1b·5-1a(1452~1453)는 흉배 없음 — 한명회 짙은 녹색 단령, 2-1a 수양대군은 짙은 남색 단령·사모(곤룡포·익선관 아님). 1455 이후 당상관(한명회·신숙주)은 작고 흐릿한 흉배만
   - 나이: 한명회 2-1a·5-1a 30대 후반(마름), 1-1a~4-1a 40대 중반, 4-1c·4-2a·5-1b·5-2a 노년(희끗한 염소수염). 같은 얼굴 골격 유지
   - 1-1a·3-1a·3-1b 팔 장면: 잡는 손·팔뚝만, 비틀린 관절·고통 표정 과장·부상 없음. 3-1b는 신하들 얼굴이 창백하게 굳은 ‘얼어붙은 연회’(사용자 요청 과장)
   - 2-1b 살생부: 종이에는 읽히지 않는 추상 획만. 피·무기 없음
   - 3-2b 신숙주 집: 관 대신 망건·평상복. 3-3a 창은 완전히 캄캄하게
   - 4-1b 신부: 15세기 왕실 여성 복식(BIN-COSTUME), 후기 가체·원삼 금지, 얼굴 작게 숙임
   - 4-1c 성종: 13세 소년 왕, 대홍 곤룡포·익선관
   - 관 보존: 영상화 단계에서 관이 깨지기 쉬움 → 관이 크게 보이는 숏은 얼굴·관을 가장자리에 붙이지 말 것
4. 사용자 확인 지점: 기준 시트 모아 보기(승인 ①) / 장면 18장 모아 보기(승인 ②). 썸네일은 사용자가 장면 이미지 중 고름
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정(인물 이름 대신 겉모습, 관 고정 문장 유지), 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`

## 3단계 시작 (2026-11-09 · Codex)

- 사용자 요청: “sh-39 한명회 편 이미지 제작 들어가자”
- 기준 커밋: 964882a + 기존 미커밋 변경. 수정 범위는 SH-39 기준 시트·생성 로그·승인 전 점검·manifest·이 작업 메모.
- library/refs 검색: 세조·한명회·신숙주 기준 없음 → 요청서대로 신규 통합 시트 생성. BIN-COSTUME은 기존 승인본 재사용.
- 시작 검사: `--stage draft` pass(신규 기준 3명 미확정·장면 18장 미생성 경고).
- Notion 제작상태 확인: 이미지 작업중. 단계 변화가 없어 쓰기 없음.
- 기준 시트 v01 생성·전체 직접 열람 점검 완료. images/refs/SH-39_REF-CAST_v01.png 원본 보존. 사용자 승인 ① 대기.
- 변경 파일: manifest.json, WORK_STATE.md, qa/reference-review-v01.md, images/generation-log.json, images/sources/SH-39_REF-CAST_v01_source.json 및 기준 이미지(로컬 전용). 커밋하지 않음.

## 장면 생성 시작 (2026-11-09 · Codex)

- 사용자 “이걸로 하자” — 기준 시트 v01 승인 ①. manifest 기준 3명 pass, project-settings 승인 반영.
- storyboard 순서로 장면 18장 생성. 이미지 검수·장면 사용자 승인 ②는 아직 미완료.

- 사용자 추가 수정 승인: 결말 5-2a v02 배경 왕 혼입 → “배경 왕을 빼고 1회 추가 수정”. 다른 부분은 보존하는 부분 편집 v03 진행. 자동 재생성 횟수 제한 이후 사용자 명시 승인에 따른 추가 1회.

## 장면 세트 v01 제작 완료 · 승인 ② 대기 (2026-11-09 · Codex)

- 선택본 18장 1080×1920, 원본 images/sources/ 보존. 모아 보기: images/SH-39_scene-overview_v01.jpg.
- 선택 버전: 2-1a·2-1b·3-2a·4-2a v02, 5-2a v03, 나머지 v01. 실패본 로그는 rejected, manifest·storyboard는 선택본만 연결.
- 생성 도구: built-in image_gen. 입력 전문은 prompts/ 현행 image 파일, 원본·선택본·입력 참조·프롬프트 해시는 images/generation-log.json.
- 실제 이미지에 맞춰 영상화 프롬프트 보정: 이름 대신 겉모습·좌우, 왼팔 접촉·손 감춤·고정 등롱·닫힌 부채·빈 결말 배경 등 보존 조건.
- 검수: qa/image-review-v01.md. 전수 생성 출력·최종 모아 보기 직접 점검. 사용자 승인 전이라 숏 review_status와 review.json image·consistency는 pending 유지.
- 기준 이미지 라이브러리 승격: 재사용 계획 답변 대기, 아직 승격하지 않음.
- Notion: 이미지 작업중 유지(단계 변경 없음).
- 변경 범위: manifest.json·project-settings.json·storyboard.csv·prompts/·qa/reference-review-v01.md·qa/image-review-v01.md·qa/review.json·HANDOFF.md·WORK_STATE.md, images/ 생성물·로그(로컬 전용). 커밋하지 않음.
- 완료 검사: `--stage draft` pass(오류 0, 초안 구조 검사 경고만). 선택본 18장 규격·고유 경로·해시, 장면표 연결, 승인 참조, 생성 기록 25건의 해시 검증 완료.

## 3-1b 사용자 수정 요청 (2026-11-09)

- 왕과 신숙주 제외, 신하 수를 줄여 놀라는 반응만 표현. 익명 신하 4명으로 집중한 v02 생성. 다른 숏은 수정하지 않음.

- 3-1b v02 완료: 익명 신하 4명 반응만, 왕·신숙주·세자·팔 잡기 제외. 현재 커밋 ed0c10a + 기존 미커밋 변경 기준. images/SH-39_3-1b_v02.png, image/motion 프롬프트 v02, manifest·장면표·로그·검수 v02·모아 보기 v02·HANDOFF 갱신. 다른 17장 선택본 유지. 커밋하지 않음.
- 3-1b 수정 완료 검사: draft pass(오류 0), 새 이미지 규격·해시 확인. 모아 보기 v02 직접 열람 완료.

## 이미지 확정 · 3단계 완료 (2026-11-09)

- 2026-11-09 사용자 “이렇게 확정할게!” — 3-1b v02 수정 반영한 장면 18장 모아 보기 v02 승인 ②.
- 현행 18숏 review_status 및 qa/review.json image·consistency pass. 생성 로그 선택본 승인 기록.
- 기준 이미지 신규 라이브러리 승격 없음(재사용 계획 미지정, 편 전용 유지).
- 확정 뒤 비현행 이미지 프롬프트 7개·모션 프롬프트 1개 정리. 현행 manifest 연결 파일·대본 원본·이미지 원본은 보존.
- 삭제 파일:
  - episodes/SH-39/prompts/SH-39_2-1a_v01_image.txt
  - episodes/SH-39/prompts/SH-39_2-1b_v01_image.txt
  - episodes/SH-39/prompts/SH-39_3-1b_v01_image.txt
  - episodes/SH-39/prompts/SH-39_3-1b_v01_motion.txt
  - episodes/SH-39/prompts/SH-39_3-2a_v01_image.txt
  - episodes/SH-39/prompts/SH-39_4-2a_v01_image.txt
  - episodes/SH-39/prompts/SH-39_5-2a_v01_image.txt
  - episodes/SH-39/prompts/SH-39_5-2a_v02_image.txt
- 검수 지문과 handoff 담당자 점검은 아직 미완료. 4단계에서 진행. 커밋하지 않음.
- Notion 이미지 확정 이정표 갱신 완료: 이미지버전=장면 18장 확정·모아 보기 v02, 다음작업=4단계. 제작상태는 인계 패키지 미생성이므로 이미지 작업중 유지. draft 검사 pass.

## 4단계 인계 완료 (2026-11-09 · Claude Code)

- 사용자 “코덱스 이미지 작업 다했어 패키징 하자”
- 업로드 정보 publish/youtube-upload_v01.md(썸네일 사용자 선택 대기), HANDOFF.md 미확인 범위 기재
- 3-1b 영상화 프롬프트 v02의 실명 1곳(부정문 “Sin Suk-ju”)을 겉모습 표현으로 교체. 이미지 불변
- 지문 cde508753452…, qa/review.json 네 역할 pass, `--stage handoff` pass(오류·경고 0)
- 패키지: deliveries/SH-39_draft-01_cde508753452/ (18숏 이미지+모션, 약 103.5초). 이전 SH-39 패키지 없음
- Notion: 제작상태 인계완료, 인계패키지·인계일·다음작업 갱신. 커밋하지 않음
- 2026-11-09 Claude Code: 사용자 영상 결과 1-1a에서 왕 익선관·남색 관리 사모에 넓은 반투명 챙·높은 관이 생김(“모자 좀 신경쓰라고, 이미지랑 그대로 변경 없이”) → 1-1a 영상화 프롬프트만 수정: 카메라 고정(푸시인 삭제), 관 이름 대신 인물별 겉모습(작은 밀착 관·뒤 둥근 날개 둘 / 기울어진 낮은 둥근 관·작은 옆날개), 챙·높은 관 없음. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-39_draft-01_5cd06ecdcc2a/로 교체, 이전 패키지 cde508753452 삭제. Notion 인계패키지 갱신.
- 2026-11-09 Claude Code: 사용자 “관 잘 유지됐어 나머지 숏도 똑같이 적용해줘”(1-1a 새 프롬프트로 관 유지 확인, 신숙주 관은 조금 이상하지만 사용) → 나머지 17숏 영상화 프롬프트를 카메라 고정·관 이름 대신 인물별 겉모습·챙 없음으로 교체, 4-1c 실명 Han 제거. stage2_프롬프트 ‘관 이름 대신 모양, 카메라 고정’ 규칙 추가. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-39_draft-01_855c1064e702/로 교체, 이전 패키지 5cd06ecdcc2a 삭제. Notion 인계패키지 갱신.
- 2026-11-09 Claude Code: 사용자 “1-1a … 신숙주 모자가 영상에서 이상하게 나와서 … 프롬프트 수정, 신숙주가 세조의 팔을 들어올리는 모션도” → 1-1a 영상화 프롬프트만 수정: 남색 관리 관을 기울어진 낮은 둥근 관·프레임 오른쪽 날개 하나만·숨은 날개 등장 금지·머리와 한 덩어리로 고정, 동작은 잡은 왕의 왼팔을 손 한 뼘 가슴 높이로 들어올림(비틀기·고통 없음, 두 사람 머리 각도 유지). 이미지 불변. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-39_draft-01_9151aa5e003c/로 교체, 이전 패키지 855c1064e702 삭제.
- 2026-11-09 Claude Code: 사용자 “팔을 잡고 들어올릴때 팔 모양이 망가져 … 그 행동은 좀 최소화” → 1-1a 영상화 프롬프트의 팔 들어올리기를 몇 cm 살짝 미는 정도로 줄이고 팔·손·손가락 모양 보존 문장 추가(관 보존 문장 유지). 이미지 불변. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-39_draft-01_871a1a0ff5b3/로 교체, 이전 패키지 9151aa5e003c 삭제.
- 2026-11-09 사용자 확인: “sh-39 프롬프트 수정해서 영상 잘 나왔어” — 1-1a 현행 영상화 프롬프트(신숙주 관 보강·팔 동작 최소화)로 영상 확인 완료.
- 2026-11-09 사용자: 예약 업로드 완료(공개 2026-11-13 09:00, https://youtube.com/shorts/pi5vqii7Gfw). Claude Code가 Notion 업로드URL·완료일·다음작업 기록. 제작상태 업로드완료는 훅이 회수 기록 없이 작업자 변경을 막아(“최종 대본 회수 기록이 없습니다”) 사용자 직접 변경 대기. 게시제목 미기재.
- 2026-11-10 사용자: 예약 공개를 2026-11-11 08:00으로 변경(“한명회도 11-11 0800 로 변경함”). Claude Code가 Notion 다음작업 갱신(완료일은 이미 2026-11-11).
- 2026-11-10 인계 패키지 deliveries/SH-39_draft-01_871a1a0ff5b3/ 삭제. 사용자 지시: “deliveries 폴더도 완료된건 정리해줘” · Claude Code.
