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

## Codex 요청 · 1-1c 보충 컷 1장 (2026-11-07 · Claude Code)

- 사용자: 외부 제작 중 “그의 이름은 민인생. 하는 일은, 사관이었습니다.” 구간에 새 이미지(4초) 추가 요청. 1-1b(태종 뒷모습 너머로 마당의 민인생)는 앞 두 줄에 쓰고, 이름 소개 두 줄에 민인생 클로즈업 1-1c를 붙인다.
- 2-1b와 같은 빠른 추가: storyboard·manifest·지문 변경 없음, 검수 기록 밖 보충 컷.
1. 생성: prompts/SH-35_1-1c_v01_image.txt → images/SH-35_1-1c_v01.png(1080×1920). 영상화 prompts/SH-35_1-1c_v01_motion.txt(약 4초, 생성 후 Starting frame 보정).
2. 첨부: MININ 기준 이미지(images/refs/SH-35_REF-MININ_v01.png) + images/SH-35_1-1b_v01.png(역방향 연속성·빛 참고).
3. 주의: 민인생 얼굴·옅은 수염·흉배 없는 짙은 녹색 단령·작은 날개 사모는 기준과 같게. 종이는 백지 또는 판독 불가 획. 태종은 뒤 문 안의 작고 흐린 형체만.
4. 결과는 images/generation-log.json과 이 파일에 짧게 기록. 사용자 확인 후 인계 패키지에 `추가_` 이름으로 넣는다.

## Codex 요청 · 3-1c·3-1d 보충 컷 2장 (2026-11-07 · Claude Code)

- 사용자: “‘사관이 알게 하지 말라.’ ~ ‘하지만 이 기록이, 늘 웃을 일만 만든 건 아니었습니다.’ 부분 9초 분량” 새 이미지 요청. 3줄 9초라 1~2줄=1장 규칙대로 2장으로 나눔.
  - 3-1c(약 5초): “사관이 알게 하지 말라.” / “그런데 이 말까지, 실록에 그대로 적혔습니다.” — 사관 어깨 너머 붓 클로즈업, 뒤에 쉿 하는 태종이 흐리게.
  - 3-1d(약 4초): “하지만 이 기록이, 늘 웃을 일만 만든 건 아니었습니다.” — 사람 없는 문서 책상, 촛불과 번지는 푸른 그림자로 4-1a 밤 장면에 넘어가는 분위기 전환. 내레이션은 4-1 컷 첫 줄이지만 4-1a 앞에 오도록 3-1d로 이름 붙임.
- 빠른 추가: storyboard·manifest·지문 변경 없음, 검수 기록 밖 보충 컷.
1. 생성: prompts/SH-35_3-1c_v01_image.txt → images/SH-35_3-1c_v01.png, prompts/SH-35_3-1d_v01_image.txt → images/SH-35_3-1d_v01.png (각 1080×1920). 영상화는 같은 이름 _motion.txt(생성 후 Starting frame 보정).
2. 첨부: 3-1c는 TAEJONG 기준 + images/SH-35_3-1b_v01.png(연속성). 3-1d는 인물 기준 없음, images/SH-35_4-1a_v01.png만 팔레트·빛 참고.
3. 주의: 3-1c 사관은 익명(얼굴 안 보임, 민인생 아님), 태종은 작고 흐리게 손가락을 입에. 3-1d는 사람 없음, 불이 번지거나 종이가 타는 연출 금지. 두 장 모두 글자는 판독 불가 획(한글 자모처럼 보이는 획도 피함).
4. 결과는 images/generation-log.json과 이 파일에 짧게 기록. 사용자 확인 후 인계 패키지에 `추가_` 이름으로 넣는다.

## Codex 요청 · 4-1b2 보충 컷 1장 (2026-11-07 · Claude Code)

- 사용자: “김종직은 무덤까지 파헤쳐졌고 약 3초 분량” 새 이미지 요청. 4-1b(연산군이 사초를 읽음)와 4-1c(빗속 빈 사관 책상) 사이에 넣으려고 이름을 4-1b2로 붙임.
- 장면: 흐린 하늘 아래 잔디 봉분 옆구리를 일꾼들이 삽으로 파기 시작하고 하급 관원 둘이 지켜봄. 흙과 잔디만 드러나고 무덤 안은 보이지 않음(부관참시의 시신·관·뼈 묘사 금지).
- 빠른 추가: storyboard·manifest·지문 변경 없음, 검수 기록 밖 보충 컷.
1. 생성: prompts/SH-35_4-1b2_v01_image.txt → images/SH-35_4-1b2_v01.png(1080×1920). 영상화 _motion.txt(약 3초, 생성 후 Starting frame 보정).
2. 첨부: 인물 기준 없음. images/SH-35_4-1c_v01.png만 색감·날씨 참고.
3. 주의: 관·뼈·시신·열린 무덤 내부 금지, 비석 글자 금지, 흉배 없음. 김종직 무덤의 실제 위치·모양은 재구성.
4. 결과는 images/generation-log.json과 이 파일에 짧게 기록. 사용자 확인 후 인계 패키지에 `추가_` 이름으로 넣는다.

## Codex 요청 · 5-1n1~5-1n6 보충 컷 6장 (2026-11-07 · Claude Code)

- 사용자: “‘사관이 죽은 뒤에도,’ ~ ‘우리가 그 시대를 이렇게 가까이 볼 수 있는 건,’ 까지 약 24초 분량” 새 이미지 요청. 8줄이라 1~2줄=1장으로 6장. 기존 5-1a(붓끝 먹물)·5-1b(사고 서가)·5-1c(현대 열람 손)와 겹치지 않게 구성. 5-1 컷 안 새 숏이라 5-1n1~n6로 이름 붙임(5-1d 앞에 둠).
  - 5-1n1(약 5초): “사관이 죽은 뒤에도, / 붓은 멈추지 않았습니다.”
  - 5-1n2(약 3.5초): “태조부터 철종까지, 472년.”
  - 5-1n3(약 3.5초): “수많은 사관이 그 자리를 지켰고,”
  - 5-1n4(약 4.5초): “그 기록은 지금, 유네스코 세계기록유산이 되었습니다.”
  - 5-1n5(약 4초): “왕의 실수도, 왕의 잘못도 감추지 않은 기록.”
  - 5-1n6(약 4초): “600여 년이 지난 지금, / 우리가 그 시대를 이렇게 가까이 볼 수 있는 건,”
- 빠른 추가: storyboard·manifest·지문 변경 없음, 검수 기록 밖 보충 컷.
1. 생성 순서: 5-1n1 → n2 → n3 → n4 → n5 → n6. prompts/SH-35_<숏>_v01_image.txt → images/SH-35_<숏>_v01.png(1080×1920). 영상화는 같은 이름 _motion.txt(생성 후 Starting frame 보정).
2. 첨부: 인물 기준 이미지 없음(사관은 모두 익명, 5-1n5의 왕도 특정 왕이 아닌 흐린 형체). 5-1n1만 images/SH-35_4-1c_v01.png를 연속성 참고로 첨부.
3. 주의: 사관 얼굴은 보이지 않게(민인생 아님). 5-1n4는 현판·안내판·유네스코 로고 금지, 5-1n6은 전시 라벨·화면·로고 금지. 모든 문서 글자는 판독 불가 획(한글 자모처럼 보이는 획 금지).
4. 결과는 images/generation-log.json과 이 파일에 짧게 기록. 사용자 확인 후 인계 패키지에 `추가_` 이름으로 넣는다.

## 보충 컷 10장 생성 진행 (2026-11-07 · Codex)

- 현재 작업자: Codex. 기준 커밋 14ab056, 기존 미커밋 변경 보존. 요청된 순서와 숏별 첨부 기준으로 생성 시작.
- 기존 manifest·storyboard·검수 지문·인계 패키지는 유지. 사용자 확인 전 보충 컷을 패키지에 추가하지 않음.

### 보충 컷 10장 생성 결과 (2026-11-07 · Codex)

- 현재 작업자: 없음 · 요청 순서 1-1c → 3-1c → 3-1d → 4-1b2 → 5-1n1~n6 생성·저장·실물 점검 완료, 사용자 확인 대기.
- 숏별 요청된 첨부만 사용. 5-1n2~n6은 첨부 없음. built-in image_gen 사용. 선택본 images/SH-35_<숏>_v01.png 10장(1080×1920), 원본 images/sources/*_native.png 보존. 기존 방식 LANCZOS center-fit 확대·극소 가장자리 크롭.
- 4-1b2 관원 모자를 갓→사모로 1회 재생성했으나 테두리 형태가 남음. 엄밀한 사모 일치는 미통과, 사용자 확인 필요. 첫 시도는 sources/*_attempt01_rejected.png 보존. 시신·관·뼈·무덤 내부는 없음.
- 실제 구도에 맞춰 새 10개 _motion.txt의 Starting frame 보정, 이전 전문은 sources/*_motion-before-image.txt.
- 모아 보기: images/SH-35_supplement-overview_v01.jpg. 점검: qa/supplement-image-review-2026-11-07.md. 제출 전문·원본·해시는 images/sources/ 및 generation-log.json.
- manifest·storyboard·HANDOFF·기존 검수·인계 패키지·Notion 변경 없음. 사용자 확인 후 패키지 추가 예정. 커밋·푸시 없음.
- 완료 검사: 기존 `--stage handoff` pass(오류·경고 없음). 보충 10장 파일·1080×1920 규격·원본/이미지/프롬프트/영상화 해시 일치. 이 검사는 보충 컷의 최종 사용자 승인을 뜻하지 않음.

## 보충 컷 10장 확정 및 패키지 추가 (2026-11-07 · Codex)

- 2026-11-07 사용자 “좋아 이걸로 확정할게!” — 보충 컷 10장 현 상태 확정. 고지된 4-1b2 모자의 테두리 형태 한계를 수용한 사용 승인이며, 엄밀한 사모 일치가 검증됐다는 뜻은 아님.
- generation-log.json과 보충 점검표에 확정 기록. 4-1b2의 모자 형태 일치만 waived로 기록.
- deliveries/SH-35_images-v01_ef382db37c8e/shots/에 이미지 10장과 영상화 프롬프트 10개를 `추가_` 이름으로 복사, README 순서·내레이션 배분·한계 안내 갱신. 복사본 20개 바이트 일치 확인.
- manifest·storyboard·기존 검수·Notion 변경 없음. 현재 작업자 없음. 커밋·푸시 없음.
- 2026-11-07 Claude Code: 패키지 README ‘급히 추가한 컷’ 절에 보충 10장과 5-1 구간 내레이션 배분(5-1a/5-1n1~n6/대체 5-1b·5-1c/5-1d) 안내 추가. 파일 20개 원본 대조 일치, --stage handoff pass(지문 불변).

## 업로드완료·최종본 회수 (2026-11-07 · Claude Code)

- 사용자 업로드 URL https://youtube.com/shorts/6k3WrYSgXMY (oEmbed 제목 확인: “위에 하늘이 있습니다” 왕 앞에서 이렇게 말한 사람 #역사쇼츠 #한국사 #백제). 게시 제목에 #백제 해시태그가 들어가 있어 사용자 확인 필요(조선 편).
- 최종 대본은 사용자가 따로 주지 않아 확정 v2.4 내레이션을 script-final.txt로 저장(영상 낭독과 직접 대조하지 않음). completion-record 업로드완료, claims_rechecked=true(대본 변경 없다고 봄), `--stage final` pass. script_changes는 포인터 파일 script.md 대비라 노이즈(도구 한계, SH-32와 같음).
- publish/youtube-upload_v01.md 게시 줄 기록. Notion 제작상태=업로드완료·게시제목·업로드URL·완료일 갱신. 보충 컷 11장은 장면표 밖 추가 컷으로 영상에 사용.
- 2026-11-07 Claude Code: 사용자가 고정 댓글 A를 게시 → publish/youtube-upload_v02.md(고정 댓글만 변경).
- 2026-11-07 인계 패키지 deliveries/SH-35_images-v01_ef382db37c8e/ 삭제. 사용자 지시: “옛 패키지 4개랑 SH-35 패키지 지워줘” · Claude Code.

- 2026-11-20 Claude Code: 채널 대조 → 게시 제목에서 #백제 삭제 확인, completion-record 제목 갱신(대본 변경 내역 동일, claims_rechecked 유지), --stage final pass. Notion 게시제목 갱신.
