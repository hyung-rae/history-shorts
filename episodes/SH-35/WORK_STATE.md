# SH-35 작업 인계

- 현재 작업자: 없음 · Codex 장면·썸네일 생성 및 점검·기록 완료(2026-11-05), 기준 커밋 4406254 + 기존 미커밋 변경 보존
- 현재 공정: 4단계 인계완료(2026-11-05, Claude Code) · 패키지 deliveries/SH-35_images-v01_ef382db37c8e/(로컬 폴더) · 다음: 사용자 외부 영상 제작 → Notion 업로드완료 직접 기록
- 출발: Notion 주제 후보 「태종 — 비밀로 하랬더니 실록에 남았다」 + 사용자 댓글(사관·실록, 오늘날 의미)
- 구성(v2, 사용자 지정): 민인생(1401) 오프닝 → 사관 소개(국편 해설) → 태종 낙마(1404, 웃음) → 연산군 김일손 사초(1498, 무거움) → 472년 실록·세계기록유산·오늘 우리. 원본: history/script-v2-draft.md
- 근거: claims.json C01~C22(실록 원문 5건·국편 소개 1건 직접 확인, 사료 검수 전). 세종(C04~C07)·사초 절취(C10)·수사관 파직(C13)은 unused
- 다음 작업: 외부 영상 제작·업로드(사용자). 로컬 회수는 요청 시(stage5)
- Notion 갱신 담당: 작업자

공통 절차: docs/협업과_Git.md

## Codex 요청 (2026-11-05 · 기준 커밋 a623b14 + SH-35 미커밋 작업본)

사용자 장면 구성 OK(2026-11-05, 12장). 검수자 문구 제안 2건은 사용자 결정으로 미반영(대본 v2.4 유지).

1. 생성 순서: 기준 이미지(prompts/SH-35_reference-sheet_v01.txt: TAEJONG·MININ·YEONSAN, 서로 독립이라 동시 생성) → 모아 보기 → 사용자 승인 ① → 장면 12장(storyboard.csv 순서) → 썸네일(images/SH-35_thumbnail_v01_prompt.txt, 문구 사용자 확인 후)
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조(TAEJONG·MININ·YEONSAN)만. SAGWAN·HALL·SILLOK 등은 글 참조
3. 숏별 주의:
   - 1-1a·1-1b·5-1d 민인생은 같은 얼굴. 2-1a·3-1b·5-1a의 사관은 **민인생과 다른 익명 사관**(얼굴 작게·돌린 채)
   - 3-1a 낙마는 넘어지기 시작하는 순간까지. 부상·충돌 묘사 금지. 3-1b는 가벼운 웃음 톤
   - 4-1a·4-1b 연산군 1498년 22세, 대홍 곤룡포·오조룡보. 4-1c는 사람 없음, 시신·처형·피 금지(검수 주의 C11)
   - 5-1c만 현재(현대 열람실). 화면·로고 금지
   - 모든 장면 문서·책 글자는 판독 불가 획. 상단 22~33% 자막 여백
   - 고증: library/eras/joseon-15c.md ‘태종 초·연산군대 보충’(대부분 [재구성])
4. 사용자 확인 지점: 기준 이미지 모아 보기 / 장면 모아 보기 / 썸네일 문구(후보 A ‘민인생 / 왕에게도 / 안 보여준 기록?’, 후보 B ‘민인생 / 위에 하늘이 / 있습니다’)
5. 끝난 뒤 기록: images/generation-log.json·images/sources, manifest path·sha256, 실제 이미지에 맞춘 _motion.txt 보정, 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`

## Codex 실행 기록 (2026-11-05)

- 기준 커밋: 4406254. 시작 시 WORK_STATE.md만 기존 미커밋 변경, 보존함.
- built-in image_gen으로 독립 기준 3종 동시 생성, images/refs/SH-35_REF-{TAEJONG,MININ,YEONSAN}_v01.png에 원본 복사. 생성 원본 삭제·확대·크롭 없음.
- 모아 보기: images/SH-35_reference-overview_v01.jpg. 점검: qa/reference-review-v01.md.
- 실제 제출 프롬프트: images/sources/*_submitted.txt. 생성 로그: images/generation-log.json.
- manifest에 경로·SHA256 기록, status=pending 및 사용자 승인 ① 대기. image·consistency 최종 검수 pending 유지.
- Notion 제작상태는 이미지 작업중으로 확인. 같은 단계이므로 쓰기 없음.
- 사용자 요청에 따라 승인 전 장면·썸네일 생성하지 않음. 커밋하지 않음.

## 승인 ① 및 후속 작업 (2026-11-05)

- 2026-11-05 사용자 “승인할게” — 기준 이미지 모아 보기 v01의 TAEJONG·MININ·YEONSAN 3종 승인 ①
- 썸네일 문구 사용자 선택: B “민인생 / 위에 하늘이 / 있습니다”.
- 장면 12장은 storyboard 순서대로 생성, 이미지 참조만 첨부.

## 장면·썸네일 실행 결과 (2026-11-05)

- 기준 3종 사용자 승인 ① “승인할게”를 manifest·로그·기준 점검표에 반영. 같은 기준 이미지만 참조로 첨부.
- storyboard 순서대로 장면 12장 생성. 선택본: images/SH-35_<숏ID>_v01.png, 4-1b만 v02 선택.
- 4-1b는 관과 자막 여백 때문에 1회 보정, v01도 보존. 최신 모아 보기 images/SH-35_scene-overview_v02.jpg.
- 썸네일: 사용자 선택 B “민인생 / 위에 하늘이 / 있습니다”. images/SH-35_thumbnail_v01_1080x1920.jpg, 전문·원본·asset.json 보존.
- 모든 장면·썸네일 원본 941×1672 보존, 1080×1920 선택본은 LANCZOS 확대·극소 가장자리 center-fit. 기준 이미지는 원본 그대로.
- 실제 이미지 위치·손·붓·자세에 맞춰 _motion.txt 보정. 기존 영상화 프롬프트는 images/sources/*_motion-before-image.txt로 보존. 4-1b 새 이미지·영상화 프롬프트 경로와 storyboard 갱신.
- 점검 qa/image-review-v01.md. image·consistency와 숏별 review_status는 사용자 승인 ② 전이므로 pending.
- 미확인: 연산군 용보 모든 발톱이 정확히 5개인지 판독하지 못함. 사용자에게 공개하고 최종 고증 pass 처리하지 않음. 재구성·미확인 세부는 점검표 참조.
- 검사: quality_gate validate --stage draft → pass, 경고는 초안 검사/실제 승인 구분 1건. 선택 장면 12장·기준 3종·썸네일 경로/치수/해시 일치 확인.
- 생성·보정 로그 images/generation-log.json, 실제 제출 프롬프트·원본·이전 영상화 프롬프트 images/sources/. 이미지 강제 Git 추가·삭제·커밋 없음.
- Notion은 같은 이미지 단계로 쓰기 없음. 현재 작업자 해제, 사용자 승인 ② 대기.

## 이미지 세트 최종 확정 (2026-11-05)

- 2026-11-05 사용자 “이대로 확정할게 수고했어” — 장면 모아 보기 v02 12장 및 B 문구 썸네일 v01 승인 ②. 고지된 연산군 용보 발톱 수 미확인 한계를 남긴 채 현재 세트 확정.
- 장면 12장 review_status와 image·consistency 역할, 썸네일을 pass로 갱신. 미확인 발톱 수는 검증됐다고 기록하지 않음.
- 라이브러리 미승격(재사용 계획·승격 요청 미확인), 기준 원본은 편 폴더 보존.
- 인계완료로 변경하지 않음. 다음은 4단계 인계이며 영상 생성·업로드는 외부 사용자 작업.
- 커밋·푸시 없음.

## 2026-11-05 · 인계완료 (Claude Code)

- 업로드 정보 publish/youtube-upload_v01.md 작성(사료 검수 주의 C08·C12·C15 반영: 김일손 직함 미기재, 처벌 순화, ‘모든 걸 기록’ 일반화 금지).
- HANDOFF.md 미확인 범위 정리, manifest version images-v01·workflow_stage handoff·thumbnail_asset.
- 지문 44adea04… 로 네 역할 갱신, handoff 담당자 점검 pass, --stage handoff pass.
- 패키지 deliveries/SH-35_images-v01_44adea04beca/ + .zip(README + shots/ 12폴더, 약 30MB). Notion 제작상태 인계완료·인계패키지·인계일·이미지버전 기록.

## 2026-11-05 폴더 정리 후 지문 갱신 (Claude Code)

- 저장소 폴더 정리로 지문 대상 파일의 경로 문자열만 바뀌어 지문이 44adea04beca → ef382db37c8e로 바뀜. 내레이션·claims·이미지·프롬프트는 그대로(git diff 확인). 사용자 결정 “고치고 재검수·재패키징”.
- qa/review.json 네 역할의 지문을 갱신하고 근거를 덧붙임. 검수 판단은 다시 하지 않음.
- `--stage handoff` pass. 새 패키지 deliveries/SH-35_images-v01_ef382db37c8e/. 이전 패키지 deliveries/SH-35_images-v01_44adea04beca와 shots·README 내용이 같음(diff 확인). 아직 외부에 넘긴 패키지가 없어 이전 패키지와 모든 zip은 사용자 결정으로 삭제. 앞으로 zip은 사용자가 직접 만든다.
- Notion 인계패키지 속성을 새 패키지 폴더 경로로 갱신함(2026-11-05, Claude Code). 4단계 가이드 페이지의 zip 안내도 폴더로 고침.

## Codex 요청 · 2-1b 추가 장면 1장 (2026-11-07 · Claude Code)

- 배경: 사용자 외부 영상 제작 중 “2-1a 대목(13초) 이미지가 너무 모자라다”. 사용자 결정 “3번만 빠르게 추가”: 마지막 줄 “그리고 사초는, 왕조차 볼 수 없게 했습니다.”에 봉인 상자 + 멀리 흐린 왕 장면 1장만 추가.
- 빠른 추가라 storyboard.csv·manifest·인계 패키지는 고치지 않음(지문 ef382db37c8e 유지, --stage handoff pass). 이 숏은 검수 기록 밖의 보충 컷이다.
1. 생성: prompts/SH-35_2-1b_v01_image.txt → images/SH-35_2-1b_v01.png(1080×1920). 영상화는 prompts/SH-35_2-1b_v01_motion.txt.
2. 첨부: 인물 기준 이미지 첨부 없음. images/SH-35_2-1a_v01.png만 구도·빛 참고로 첨부(같은 전각·색감).
3. 주의: 왕은 작고 흐린 실루엣, 상자는 닫히고 봉인 그대로, 사관은 소매와 손만. 글자·읽히는 문서 없음.
4. 결과는 images/generation-log.json과 이 파일에 짧게 기록. 사용자 확인 후 사용자가 직접 편집에 넣는다.

## 2-1b 생성 진행 (2026-11-07 · Codex)

- 현재 작업자: 없음 · Codex 보충 컷 생성·확인 완료. 기준 커밋 4cf80f3, 기존 미커밋 변경 보존.
- 2-1a만 전각·색감·빛 참고로 첨부. manifest·storyboard·기존 인계 패키지는 수정하지 않음.

- built-in image_gen으로 지정 이미지 프롬프트를 그대로 제출, 2-1a만 구도·전각·빛 참고로 첨부. images/SH-35_2-1b_v01.png(1080×1920), 원본 images/sources/SH-35_2-1b_v01_native.png(941×1672) 보존. LANCZOS center-fit 확대, 극소 가장자리 크롭.
- 실제 이미지 확인(Codex): 닫힌 상자·온전한 봉인·뚜껑 위 묶인 사초, 오른쪽 녹색 소매와 손 1개, 먼 흐린 왕, 상단 자막 여백 확인. 판독 가능한 글자는 보이지 않음. 건축·봉인 소품은 재구성.
- 약 3초 영상화 프롬프트는 실제 이미지와 맞아 수정 없음. 생성 로그에 경로·해시·점검 기록. 기존 검수 밖 보충 컷이며 사용자 확인 대기. manifest·storyboard·HANDOFF·인계 패키지·Notion 수정 없음. 커밋·푸시 없음.
- 사용자 요청으로 인계 패키지 deliveries/SH-35_images-v01_ef382db37c8e/shots/03b_추가_2-1b/에 추가_SH-35_2-1b_v01.png·_motion.txt 복사, README 숏 표·‘급히 추가한 컷’ 절 추가(2026-11-07, Claude Code). 패키지 폴더 이름(지문)은 그대로.
