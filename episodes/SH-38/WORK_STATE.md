# SH-38 작업 인계

- 현재 작업자: Codex
- 기준 커밋: 0f26b5d
- 최근 작업: 전체 18장 모아 보기 v03 사용자 승인 ② 및 image·consistency pass. 3단계 완료
- 다음 작업: 4단계 업로드 정보 작성·인계 검수·패키지 제작
- Notion 갱신 담당: Claude Code

공통 절차: docs/협업과_Git.md

## 2단계 진행 (2026-11-05 · Claude Code)

- 장면표 12장(1-1a·2-1a·2-2a·2-3a·2-4a·3-1a·3-2a·4-1a·4-2a·4-3a·5-1a·5-2a), 숏별 image/motion 프롬프트, 기준 시트·썸네일 프롬프트 v01, `--stage draft` pass
- 사용자 결정(2026-11-05):
  - 기준 이미지는 동물 3종을 한 장에 담은 ANIMALS로 함(사람은 모두 1회 등장이라 글 참조, 동물은 사용자 지정 예외)
  - 썸네일 주인공은 코끼리
  - 18장 초안을 12장으로 줄임
- 장면 구성·썸네일 문구: 사용자 확인 완료(2026-11-05 “썸네일 문구도 확인 이렇게 하자”)
- Notion: 제작상태 이미지 작업중, 다음작업·이미지버전 갱신함(2026-11-05)

## Codex 요청 (2026-11-05 · 기준 커밋 6559ca7 다음의 SH-38 2단계 커밋)
1. 생성 순서: 기준 이미지(prompts/SH-38_reference-sheet_v01.txt, ANIMALS 1장) → 사용자 승인 ① → images/refs/SH-38_REF-ANIMALS_v01.png 저장, manifest ANIMALS path·sha256·status → 장면 12장(storyboard 순서) → 썸네일(images/SH-38_thumbnail_v01_prompt.txt)
2. 첨부 기준: 이미지 참조는 ANIMALS뿐. 동물이 나오는 장면(1-1a·2-1a·2-2a·2-3a·2-4a·3-1a·3-2a·4-1a·4-3a·5-2a)과 썸네일에 첨부, 4-2a·5-1a에는 첨부하지 않음. 나머지는 프롬프트 안 글 참조
3. 숏별 주의
   - 1-1a: 세 동물이 한 포구에 모인 편집 연출(실제 도착 시기는 따로따로). 원숭이는 상자 틈으로만 보이게
   - 2-2a: 관리 이우가 비웃는 직전 긴장까지만. 접촉·부상·시신·침방울 클로즈업 없음
   - 2-3a: ANIMALS 시트의 여윈 코끼리 삽입 기준. 눈물은 젖은 자국 정도로 절제
   - 1411~1420 장면(2-1a~2-4a): 흉배 없음. 2-1a 태종은 작게 원경에만, 얼굴 클로즈업 없음
   - 4-2a(1477): 손비장만 작고 흐릿한 흉배 허용, 성종은 대홍 곤룡포·금 용보. 병풍에 글자 없음
   - 원숭이 옷(4-1a·4-3a·5-2a)은 같은 갈색 소형 옷 하나, 형태는 단순하게 유지
   - 모든 장면은 상단 22~33%를 자막 여백으로 비움. 현존 경복궁·창덕궁 복제 금지
4. 사용자 확인 지점: ANIMALS 기준 시트 / 장면 12장 모아 보기 / 썸네일 생성 문구 철자(문구 자체는 2026-11-05 확정: 라벨 '조선의 코끼리', 헤드라인 '선물로 온 코끼리 / 왜 섬에 갔을까?')
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정(motion의 Selected image·Starting frame 줄), 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`

## 3단계 기준 이미지 제작 (2026-11-06 · Codex)

- 기준 커밋: 0f26b5d
- ANIMALS 기준 시트 생성 진행. 사용자 승인① 전이며 장면 생성은 승인 후 진행한다.
- 라이브러리에 맞는 동물 참조 없음 확인. 기준 이미지는 도구 원본 크기 그대로 보존한다.

- 기준 시트 생성 완료: images/refs/SH-38_REF-ANIMALS_v01.png (1054×1493, 원본 보존).
- 시각 관찰·한계: qa/reference-review-v01.md. 생성 로그: images/generation-log.json.
- manifest path·sha256 기록, status=pending 유지. 승인 문구는 미기록.

- 2026-11-06 사용자 “승인”: ANIMALS 기준 시트 v01 승인 ①. 장면 12장·확정 문구 썸네일 제작 시작.

## 장면 제작 완료 · 승인 ② 대기 (2026-11-06 · Codex)

- 선택: 12장 중 2-2a·3-1a·4-1a는 v02, 나머지 v01. 썸네일 v02. 미선택 v01은 생성 로그 rejected와 사유로 구분.
- 모아 보기: images/SH-38_scene-overview_v01.jpg
- 점검: qa/image-review-v01.md. 이미지 원본·최종본·해시·실제 제출 프롬프트는 images/generation-log.json과 images/sources/.
- 주의: 2-2a 작은 침방울 흔적, 4-1a 상단 모자와 자막 여백. 사용자 판단 필요, 검수 생략 없음.
- 장면·썸네일 승인 전이므로 숏 및 image·consistency pending. 라이브러리 승격 미결정(재사용 계획 확인 전). Notion 제작상태 이미지 작업중 유지.

## 3단계 완료 (2026-11-06 · Codex)

- 2026-11-06 사용자 “승인” — 장면 모아 보기 v01의 12장(2-2a·3-1a·4-1a는 v02) 및 썸네일 v02 승인 ②. 공개한 2-2a 작은 침방울 흔적·4-1a 자막 여백 주의 포함 승인, 검수 생략 아님.
- 숏 review_status와 qa/review.json image·consistency pass 기록. 지문은 4단계에서 기록.
- 라이브러리 승격 없음: 재사용 계획 별도 확인이 없어 편 전용 참조 유지.
- 이미지 제작 범위 완료. Notion 제작상태는 이미지 작업중 유지하며 인계완료 갱신은 4단계 완료 뒤 수행.
- 커밋하지 않음.

## 재분할 적용 (2026-11-07 · Claude Code)

- 사용자 결정: "토큰 절약용 숏 합치기 중단, 1~2줄=1장". 제안서(2026-11-07 "이대로 진행") + 추가 승인 2건(3-1a에서 3-1b 분리, 2-4a에서 2-4b 분리) 적용. 대본 문구는 그대로, 줄 단위로만 분할.
- 숏 수 12 → 20, 예상 약 108초(한글 음절 ÷ 5.3, 숫자 제외). 기존 이미지 12장 재사용, 새 이미지 8장.
- 재번호: 5-1a → 5-1b (이미지 images/SH-38_5-1b_v01.png, prompts/SH-38_5-1b_v01_image·motion.txt, 영상화 프롬프트 Selected image 경로 갱신). 이미지 내용·sha256 그대로. images/generation-log.json은 과거 기록이라 옛 이름(5-1a)을 그대로 둠.
- 새 숏(이미지 없음, review_status pending): 1-1b, 2-2b, 2-3b, 2-4b, 3-1b, 3-2b, 4-2b, 5-1a(새 실록 장면).
- 기존 숏 12장은 장면표가 바뀌어 review_status를 pending으로 돌리고 approval_note에 "재승인 대기"를 남김. qa/review.json의 이미지·일관성 pass는 12장 기준 기록이라 재검수 필요.
- 영상화 프롬프트: 전 숏 길이를 새 예상 초로 맞춤. 4-2a는 왕의 답을 4-2b로 넘겨 손비장 동작·왕은 가만히 듣는 끝 상태로 수정. 2-2a는 귀 펴짐 하나로 축소, 3-1a는 물소 걸음·고개 흔듦 하나로 축소, 2-4a는 걸음을 천천히 이어 감. 새 숏 영상화 프롬프트의 Starting frame은 PENDING(생성 후 실제 이미지에 맞춰 보정).
- 짧은 숏: 3-1a 약 2초, 2-4b 약 2.5초. 영상 생성기 최소 길이에 못 미치면 앞뒤 클립 연장 또는 편집 홀드로 처리(외부 영상 지침).
- `--stage draft` pass(새 이미지 8장 미생성 경고만).

## Codex 요청 (2026-11-07 · 기준 커밋 4cf80f3 이후 미커밋 작업트리)
1. 생성 순서: 새 숏 이미지 8장만, storyboard 순서대로: 1-1b → 2-2b → 2-3b → 2-4b → 3-1b → 3-2b → 4-2b → 5-1a. 프롬프트는 prompts/SH-38_<숏>_v01_image.txt. 기존 12장 이미지는 재생성 금지(파일명 변경 5-1a→5-1b만 있음). 기준 이미지·썸네일은 다시 만들지 않음. 저장 이름 images/SH-38_<숏>_v01.png.
2. 첨부 기준: ANIMALS(images/refs/SH-38_REF-ANIMALS_v01.png)는 동물이 나오는 1-1b·2-2b·2-3b·2-4b·3-1b·3-2b에 첨부. 4-2b·5-1a에는 첨부하지 않음. 인접 기존 이미지를 구도·빛·체형 참고로 함께 첨부 권장(동일 구도 반복 금지):
   - 1-1b: 1-1a / 2-2b: 2-2a(v02) / 2-3b: 2-3a / 2-4b: 2-4a / 3-1b: 3-1a(v02) / 3-2b: 3-2a / 4-2b: 4-2a(성종 얼굴·곤룡포·편전 연속성) / 5-1a: 5-1b(겨울 저녁 팔레트)
3. 숏별 주의
   - 1-1b: 뒷모습 와이드, 세 동물이 조선 쪽 기와 창고·산을 마주 봄(편집 연출). 1-1a의 정면 구도 반복 금지
   - 2-2b: 사람·접촉·부상·시신·침방울 없음. 떨어진 검은 사모는 흐리게 아래쪽에만. 코끼리 눈 클로즈업
   - 2-3b: 2-3a와 같은 여윈 체형(ANIMALS 시트 삽입 기준), 눈물은 젖은 자국 정도로 절제
   - 2-4b: 고을 경계석에서 몰이꾼이 밧줄을 넘기는 장면. 채찍·쇠사슬·학대 묘사 없음. 흉배 없음(1411~1420)
   - 3-1b: 1462년 유구 물소. 유구 몰이꾼 복식은 ENVOYS 기준, 3-1a의 널판 하선 구도 반복 금지
   - 3-2b: 3-2a의 금빛 오후·짙은 녹색 관복 수령 유지. 필은 무늬·글자 없는 무명
   - 4-2b: 성종 상반신, 대홍 곤룡포·금 용보, 병풍 글자 없음. 손비장은 흐린 어깨만(흉배는 작고 흐릿한 사각형만). 4-2a 이미지로 얼굴 맞춤
   - 5-1a: 실록 필체는 모두 판독 불가한 추상 획. 등잔 불빛과 푸른 저녁 창
   - 모든 장면 상단 22~33% 자막 여백, 현존 경복궁·창덕궁 복제 금지
4. 사용자 확인 지점: 새 장면 포함 전체 장면(20숏) 모아 보기 v02 새로 만들기(images/SH-38_scene-overview_v02.jpg) → 사용자 승인. 승인 전까지 숏 review_status는 pending 유지.
5. 끝난 뒤 기록: 새 이미지 generation-log·images/sources, manifest 8숏의 image·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정(motion의 Selected image 경로 표기·Starting frame의 PENDING 문구), 모아 보기 v02, 승인 후 기존 12장 포함 review_status·approval_note·qa/review.json 갱신(재검수), WORK_STATE·HANDOFF, `--stage draft`

## 새 숏 제작 완료 · 전체 20장 승인 대기 (2026-11-07 · Codex)

- 기준: 4cf80f3 이후 재분할 작업트리 및 위 Codex 요청. 지정 8숏만 생성, 기존 12장·ANIMALS·썸네일 사전 해시 대조 결과 변경 0건.
- 새 8장 선택본 1080×1920, 도구 원본 941×1672 보존. 2-2b 모자·귀 및 2-3b 눈물에 각 1회 보정, 미선택 사유·원본·제출 프롬프트는 generation-log 및 sources에 기록.
- 새 실록 5-1a 소스는 `_resplit` 이름으로 옛 동명 5-1a 소스와 구분. 옛 이미지의 현행 이름 5-1b 및 과거 로그 보존.
- 모아 보기: images/SH-38_scene-overview_v02.jpg (전체 20장, 새 8장 NEW 표시). 점검: qa/image-review-v02.md.
- 주의: 2-2b 눈 클로즈업보다 넓은 정면 구도·자막 상단 약 20% 이내 권장. 3-2b 새끼는 얕은 진흙에 서 있음. 기존 2-2a 침방울·4-1a 모자 여백 주의 유지.
- manifest 8숏 이미지·해시 연결, 새 8숏 motion Selected image·Starting frame 및 실제 위치·보존 조건 보정.
- 전체 숏 pending 유지. qa/review.json image·consistency도 20장 사용자 재승인 pending. 이전 12장 승인은 qa/review-pre-20shots-v01.json과 image-review-v01.md에 보존.
- `--stage draft` pass. 사용자 승인 전이며 검수 생략 없음. Notion 상태 변경·커밋 없음.

## 2장 제외 반영 (2026-11-07 · Codex)

- 사용자 “2-4b , 3-2b 는 제거해도 될듯” 반영. 현행 20→18장, 두 생성 이미지는 미선택 기록으로 보존.
- 대본 원문·cut narration 변경 없음. 장면표의 해당 문장을 2-4a·3-2a로 연결, 예상 길이 각각 8초·13초 및 motion 갱신. 전체 길이 동일.
- 현행 모아 보기 images/SH-38_scene-overview_v03.jpg, 점검 qa/image-review-v03.md. 기존 v02는 수정 이력으로 보존.
- manifest·storyboard 이미지 경로 동기화. 전체 18숏 및 image·consistency pending 유지. 최종 승인 대기, 커밋 없음.

## 18장 승인 완료 (2026-11-07 · Codex)

- 2026-11-07 사용자 “응 승인해줘” — 2-4b·3-2b를 제외한 전체 18장 모아 보기 v03 승인 ②. 2-2b 넓은 정면 구도·상단 약 20% 자막 여백 및 기존 2-2a 침방울·4-1a 모자 여백 주의 포함. 검수 생략 아님.
- 전체 18숏 review_status·approval_note 및 qa/review.json image·consistency pass 갱신. 선택 이미지 크기·해시 재확인.
- 썸네일 v02 이전 승인 유지. 제외한 2-4b·3-2b 미선택 유지. 라이브러리 승격 없음, 편 전용 ANIMALS 유지.
- 3단계 완료. 지문은 4단계에서 기록. Notion 제작상태 이미지 작업중 유지, 인계완료 갱신은 4단계 완료 뒤. 커밋하지 않음.

## 2026-11-07 · 4단계 인계 (Claude Code)

- 사용자: “sh-38 도 작업 완료된듯 ! 그거부터 마무리하고 이어가자”. Codex 생성 + 사용자 승인 ②(모아 보기 v03, 2-4b·3-2b 제외 18장) 확인, 미생성 0.
- 업로드 정보 publish/youtube-upload_v01.md 새로 작성(비어 있었음). 고정 댓글은 짧은 버전, ‘궁에서 기르던’ 표현 배제.
- HANDOFF.md에 현재 상태·업로드 정보 경로·미확인 범위 절 추가. 지문 1dd5f1e062b3로 qa/review.json 네 역할 기록(history·image·consistency 기존 판단 유지, handoff pass 담당자 점검).
- `--stage handoff` pass. 패키지 deliveries/SH-38_draft-01_1dd5f1e062b3/ (README + shots/ 18폴더, 각 png+motion).
- Notion: 제작상태=인계완료, 인계패키지·인계일(2026-11-07)·이미지버전·다음작업 갱신. 커밋 안 함.

## Codex 요청 · 썸네일 문구 교체 v03 (2026-11-07 · Claude Code)

- 사용자: 정조 v03(“왜 편지 / 안태웠냐?”)처럼 짧고 살짝 자극적인 문구로 교체. 지정 문구 “코끼리한테 / 침 뱉으면?”(원문 그대로, 띄어쓰기 포함).
1. 생성: images/SH-38_thumbnail_v03_prompt.txt 전문으로, 기존 images/SH-38_thumbnail_v02_1080x1920.jpg를 편집 대상으로 첨부해 문구만 교체. 선택본 images/SH-38_thumbnail_v03_1080x1920.jpg, 원본 _source.png, _asset.json(문구·라벨·해시·검수 메모), generation-log.
2. 점검: 철자·띄어쓰기를 직접 읽어 확인, 얼굴·관(머리)·라벨 “조선의 코끼리” 유지, 문구가 눈·관을 가리지 않음, 아래 12% 여백.
3. 업로드 정보는 publish/youtube-upload_v02.md(썸네일 문구·경로만 바뀜)를 쓴다. 썸네일은 검수 지문·인계 패키지 밖이라 패키지 재생성 없음.
4. 사용자 확인 후 asset.json approval_note 기록. 커밋은 사용자 확인 뒤.
- 2026-11-07 Claude Code: 사용자 지시 “썸네일 … 최종버전 하나만 남겨줘”로 현행보다 옛 썸네일 버전 파일 삭제(현행 버전은 유지SH-38). 

## 2026-11-07 · 썸네일 문구 교체 v03 · 사용자 승인 대기 (Codex)

- 기준 HEAD 531c70f, 지정 프롬프트 전문 + 하단 12% 무문자 조건으로 기존 v02를 built-in image_gen 편집. 새 문구: “코끼리한테 / 침 뱉으면?”, 라벨 “조선의 코끼리”.
- 저장: images/SH-38_thumbnail_v03_1080x1920.jpg, SH-38_thumbnail_v03_source.png, SH-38_thumbnail_v03_asset.json. generation-log에 원본·선택본·입력·프롬프트 해시 및 점검 기록. 전체 프레임 크롭 없이 1080×1920 리샘플링, 도구 원본 보존.
- 생성자 직접 열람: 철자·띄어쓰기·색상·라벨, 얼굴·관 가림/잘림 없음, 하단 12% 문구 없음 확인. 생성 편집의 미세 질감 차이 가능.
- 네 장 모아 보기로 사용자 승인 대기. approval_status=pending. 승인 전 최종본으로 확정하지 않음. 이전 버전 삭제·manifest/HANDOFF 참조 변경·패키지 재생성·커밋·Notion 변경 없음.

## 2026-11-07 · 썸네일 v03 최종 승인·구버전 정리 (Codex)

- 2026-11-07 사용자 “응 이걸로 확정 / 썸네일 최종버전들만 남기고 나머지들은 다 제거해줘” — SH-36 v03 및 수정 없는 SH-33·SH-37·SH-38 v03 최종 확정.
- 최종: images/SH-38_thumbnail_v03_1080x1920.jpg 및 같은 버전 _source.png·_prompt.txt·_asset.json만 보존. asset.json approval_status=approved, 승인 문구·시각 기록. generation-log 승인·삭제 파일 경로/해시 기록.
- 사용자 지시로 구버전 4개 파일 삭제: SH-38_thumbnail_v02_1080x1920.jpg, SH-38_thumbnail_v02_asset.json, SH-38_thumbnail_v02_prompt.txt, SH-38_thumbnail_v02_source.png.
- manifest·HANDOFF·업로드 정보의 옛 썸네일 참조 정리는 앞선 사용자 지시대로 Claude Code 후속 작업. 본 작업에서는 참조 변경·인계 패키지 재생성·Notion 변경·커밋 없음.
- 2026-11-07 Claude Code: 최종 썸네일 v03로 manifest·HANDOFF·업로드 정보 v02 참조 갱신, review.json 네 역할 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-38_draft-01_9584fc6d9f47/ 재생성(shots는 이전 패키지와 동일, README의 썸네일·업로드 정보 경로만 변경), Notion 인계패키지·이미지버전 갱신.
- 2026-11-07 인계 패키지 deliveries/SH-38_draft-01_1dd5f1e062b3/ 삭제. 사용자 지시: “옛 패키지 4개랑 SH-35 패키지 지워줘” · Claude Code.
- 2026-11-07 Claude Code: 사용자 지시 “모션 프롬프트에 영상 길이를 2-3초씩만 더 여유롭게”로 영상화 프롬프트에 Target clip length 줄 추가. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-38_draft-01_3067882a2c43/로 교체(이전 패키지 삭제, 이미지 동일).
- 2026-11-08 Claude Code: 사용자 선택 “프롬프트 새 규칙으로 변환” → 영상화 프롬프트 18개를 짧은 형식·클립 최대 8초(3-2a 13초·2-4a 8초는 8초 생성 + 편집에서 끝 프레임 유지)·사모/익선관 모양 고정 문장으로 교체, 4-2a 고개 동작 제거. 원문은 Git 기록으로만 남김(백업 파일 정리, 사용자 지시 “예전 버전은 그냥 정리해주고”). review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-38_draft-01_8b13a70beefe/로 교체, 이전 패키지 3067882a2c43 삭제(재패키징 규칙).

## 최종본 회수 (2026-11-08 · Claude Code)

- 사용자: 영상 작업하며 고친 최종 대본 붙여 넣음. 맨 앞 “필재”는 내레이션이 아닌 것으로 보고 제외(사용자 확인 대상).
- script-final.txt 저장(원문 그대로), completion-record 최종본 반영(줄 변경 8곳: 질문 3줄·안내 줄 2개·전라도 순번 삭제, 코끼리 장면 문장 교체, ‘조정에서는’), 바뀐 줄 claims 대조 → 새 사실 주장 없음, claims_rechecked true, --stage returned pass.
- 검토 의견(문구 유지): “일본에서,”가 빠져 “세조, 1461년. / 이듬해엔 유구…에서도”의 기준 사건(WC01 1461 일본 물소)이 문장에 없음. “그 즉시”는 EC03 원문에 없는 편집 강조.
- 업로드 정보 v03(고정 댓글 새 형식, EC02 근거), 학습 기록(대본_수정_학습 SH-38 최종본 절)·사용자_대본_스타일 규칙 2건 반영. Notion 제작상태 최종본 반영·대본 본문·대본버전·다음작업 갱신.

## 게시 (2026-11-08 · Claude Code)

- 사용자 “업로드완료” + URL https://youtube.com/shorts/WmG28dxm8oA. 제목은 YouTube oEmbed로 확인(원문 그대로, 공백 포함).
- completion-record 업로드완료(--refresh 후 claims_rechecked true 재표시), --stage final pass, 업로드 정보 v03 게시 줄, Notion 업로드완료·게시제목·업로드URL·완료일.
- 2026-11-08 인계 패키지 deliveries/SH-38_draft-01_8b13a70beefe/ 삭제. 사용자 지시: “딜리버리 폴더에서 제거 필요” · Claude Code.
