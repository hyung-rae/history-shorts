# SH-32 작업 인계

- 현재 작업자: 없음 · 인계완료(2026-11-05, Claude Code)
- 마지막 담당 환경: Claude Code
- 현재 공정: handoff / 제작상태 인계완료 · images-v01
- 대본: v1.5 사용자 확정(script-v1-draft.md, 2026-11-05 검수 제안 3건 승인 반영). 사료 검수 pass(qa/history-review-v1.4.md, qa/review.json history)
- 시대 고증: library/eras/joseon-18c.md (2026-11-05 신규, 독립 조사 에이전트)
- 장면표: storyboard.csv 16숏·약 100초(음절 가안). 2026-11-05 사용자 장면 구성 확인 “이대로 진행”
  - 확인 뒤 고증 반영 1건: 3-1c 장소를 편전 → 경모궁 재실(작은 전각, 소수 대신 좌식)로 바꿈(실록 1797.10.7 行次對于齋室)
- 프롬프트: prompts/SH-32_reference-sheet_v01.txt, 숏별 _image/_motion 16쌍, images/SH-32_thumbnail_v01_prompt.txt. `--stage draft` 통과
- 이미지: 기준 6종 승인①, 장면 16장(3-1c v02, 나머지 v01)·썸네일 v02 사용자 승인②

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

## Codex 작업 시작 (2026-11-05)

- 기준 커밋: b12450f. 수정 범위: SH-32 기준 이미지·프롬프트·생성 로그·manifest·작업 기록.
- 기준 이미지 승인① 후 장면 16장 제작. 승인 전 장면 대량 생성하지 않음.
- Notion 갱신 담당: Codex. 현재 단계의 제작상태 확인 후 이정표에서만 갱신.

## 기준 이미지 생성 결과 (2026-11-05 · Codex)

- built-in image_gen 사용, 기준 원본 1536×1024 6종 보존(확대·9:16 강제 없음). 15세기 라이브러리는 시대가 달라 재사용하지 않음.
- 심환지: 경기도박물관 공개 초상을 직접 열람·첨부. v01의 노출 상투를 탕건으로 1회 보정한 v02 선택, v01 보존.
- 모아 보기: images/SH-32_reference-overview_v01.jpg. 프롬프트 전문·해시·생성 원본 경로: images/refs/*_prompt.txt 및 generation-log.json.
- manifest path·sha256 기록, status와 approval_status는 pending 유지. 생성자 육안 확인은 qa/reference-review-v01.md. 최종 승인·전수 검수 통과 기록 아님.
- 다음: 사용자 승인① → 동일 기준 첨부해 storyboard 순서 장면 16장 → 썸네일 문구 확인·생성 → 이미지 검수·승인②.
- Notion 제작상태=이미지 작업중 확인. 단계 변경 없어 쓰기 없음. 작업 담당 해제, 커밋 안 함.

## 기준 승인① 및 장면 작업 시작 (2026-11-05)

- 사용자 승인: “응 확인했어”. 기준 6종 manifest 승인 기록.
- 작업 범위: 장면 16장·모션 보정·생성 로그·점검표·모아 보기. 썸네일 문구 별도 확인 중.
- Notion 갱신 담당 Codex, 제작상태 이미지 작업중 유지.

## 장면·썸네일 제작 결과 (2026-11-05 · Codex)

- 기준 승인①: 사용자 “응 확인했어”. 썸네일 문구 확정: “이 문구로 제작”.
- built-in image_gen: storyboard 순서 장면 16장 생성. 3-1c 왕의 의자형 자리를 1회 보정해 v02 선택, v01 보존. 썸네일 관 위 여백 1회 보정 v02 선택, v01 보존.
- 원본 941×1672 보존, 선택 장면 PNG·썸네일 JPG는 1080×1920. 도구 원본과 선택본을 구분 기록.
- 실제 이미지에 맞춰 모션 보정, 이전 모션 images/sources에 보존. 이미지·프롬프트·참조 해시 생성 로그 및 qa/image-snapshot-v01.json 기록.
- 실제 열람 점검: qa/image-review-v01.md. 장면 전체 보기 images/SH-32_scene-overview_v01.jpg. 썸네일 images/SH-32_thumbnail_v02_1080x1920.jpg.
- 사용자 확인 범위: 장면·썸네일 승인②. 썸네일 헤드라인 위치는 권장보다 조금 아래(약 y71~88%, 하단 여백 12%)인 점 명시. 자동 재생성 횟수 소진, 추가 수정은 사용자 요청 시.
- 라이브러리 승격: 승인②와 함께 JEONGJO·SIMHWANJI·HALL·SIM-STUDY 후보 제시, 결정 대기(아직 승격 없음).
- image·consistency 및 숏 review_status pending. 인계완료 아님. Notion 제작상태 이미지 작업중 유지(단계 변경 없음), 커밋 안 함. 현재 담당 해제.

## 작업 범위 최종 정리 (2026-11-05 · Codex)

- 사용자: “작업 이어서 마무리해줘!” 뒤 “아니 정조편 이미지 + 썸네일 이미지 작업 말한거야”로 범위를 정정함. 이번 마무리는 장면 16장 + 썸네일 1장 제작에 한정.
- 선택 이미지 17개 존재·1080×1920·기록 해시 일치 및 16개 모션 대응을 재확인. 결과 qa/image-production-completion-v01.json. 실제 시각 점검은 qa/image-review-v01.md.
- 이미지 제작 완료. 범위 정정을 최종 시각 승인·검수 생략으로 간주하지 않고 기존 승인② 대기 기록 유지.
- 업로드 정보·인계 패키지·Notion 인계완료·라이브러리 승격은 수행하지 않음. 커밋 안 함. 현재 담당 없음.

## 4단계 인계 (2026-11-05 · Claude Code)

- 승인②: 사용자 “승인”(헤드라인 위치·3-1d 여백·용보 세부 미확인을 알린 뒤). 기록 qa/user-final-approval-v01.json, manifest 16숏 review_status=pass. 라이브러리 승격: 사용자 “이번엔 승격 안 함”.
- 업로드 정보 publish/youtube-upload_v01.md 작성. HANDOFF.md 미확인 범위 정리.
- manifest workflow_stage=handoff, version=images-v01. 지문 58e7f5f2773e…를 qa/review.json 네 역할에 기록(image·consistency=Codex 점검+사용자 승인, handoff=Claude Code 담당자 점검).
- `--stage handoff` pass. 패키지 deliveries/SH-32_images-v01_58e7f5f2773e/ 및 .zip(16숏 이미지+모션, README 확인).
- Notion: 제작상태=인계완료, 인계패키지·인계일·이미지버전·다음작업 갱신, 차단사유 비움. 커밋 안 함.
- 다음: 사용자 외부 영상 제작·업로드 → 최종본 회수(docs/production/stage5_게시.md).

## 2026-11-05 폴더 정리 후 지문 갱신 (Claude Code)

- 저장소 폴더 정리로 지문 대상 파일의 경로 문자열만 바뀌어 지문이 58e7f5f2773e → cc27d1f9d633로 바뀜. 내레이션·claims·이미지·프롬프트는 그대로(git diff 확인). 사용자 결정 “고치고 재검수·재패키징”.
- qa/review.json 네 역할의 지문을 갱신하고 근거를 덧붙임. 검수 판단은 다시 하지 않음.
- `--stage handoff` pass. 새 패키지 deliveries/SH-32_images-v01_cc27d1f9d633/. 이전 패키지 deliveries/SH-32_images-v01_58e7f5f2773e와 shots·README 내용이 같음(diff 확인). 아직 외부에 넘긴 패키지가 없어 이전 패키지와 모든 zip은 사용자 결정으로 삭제. 앞으로 zip은 사용자가 직접 만든다.
- Notion 인계패키지 속성을 새 패키지 폴더 경로로 갱신함(2026-11-05, Claude Code). 4단계 가이드 페이지의 zip 안내도 폴더로 고침.

## 최종본 회수 1·2단계 (2026-11-07 · Claude Code)

- 사용자가 채팅으로 준 최종 영상 대본을 script-final.txt에 저장. 붙여 넣은 글의 첫 줄 “필재”는 내레이션이 아니라고 보고 제외(사용자 확인 필요).
- 실제 내레이션 차이(script-v1-draft.md v1.5 대비): “세손은 조정의 일을 알 필요가 없습니다.” 줄 삭제(C05 인용), “그래서 정조는,” 쉼표 삭제. 새 사실 주장 없음 → claims_rechecked=true.
- completion-record.json(상태 최종본 반영) 생성. 주의: manifest.files.script가 포인터 파일 script.md라서 기록의 script_changes는 포인터 대 최종본 비교로 남음(도구 한계, 미수정).
- `--stage final` pass, `--stage handoff` pass. Notion 갱신·게시 정보(3단계)는 하지 않음. 커밋 안 함.

## 게시·업로드완료 (2026-11-07 · Claude Code)

- 사용자 업로드 확인: https://youtube.com/shorts/K1UNtZgk-ag (oEmbed 제목 일치). completion-record 업로드완료로 재생성(--refresh), claims_rechecked 재표시, `--stage final` pass. publish/youtube-upload_v01.md 게시 줄 기록.
- Notion: 제작상태=업로드완료, 게시제목·업로드URL·완료일(2026-11-07)·대본버전·다음작업 갱신. 커밋 안 함.
- 2026-11-07 인계 패키지 deliveries/SH-32_images-v01_cc27d1f9d633/ 삭제. 사용자 지시: “다시 작업하는 편들 deliveries 패키징한거 다 삭제해주고 (이미 완료된 두편도 제거해줘)” · Claude Code.

## 썸네일 문구 추가본 v03 (2026-11-07 · Codex)

- 사용자 요청 “왜 편지 안태웠냐?”를 원문 그대로 반영. 두 줄 `왜 편지 / 안태웠냐?`, 상단 정조 유지.
- 기존 v02를 편집 대상으로 첨부, built-in image_gen으로 1장 생성. 이미지 실제 열람으로 철자·관 여백·인물·소품·색감 확인.
- images/SH-32_thumbnail_v03_1080x1920.jpg 저장, 원본(941×1672)·프롬프트·asset.json·생성 로그 보존. 기존 썸네일의 추가 선택지, 사용자 이미지 확인 대기.
- manifest·기존 확정본·게시 정보·Notion 변경 없음. 커밋·푸시 없음.

## 썸네일 v03 확정·옛 버전 삭제 (2026-11-07 · Claude Code)

- 사용자 “정조도 확정하고” — v03(“왜 편지 / 안태웠냐?”) 최종 확정, asset.json approval 기록. 사용자 “썸네일 버전이 너무 여러개인데 그냥 다 지우고 최종버전 하나만 남겨줘”에 따라 v01·v02 파일(jpg·source·prompt·asset) 삭제.
- project-settings thumbnail_asset·HANDOFF 썸네일 줄을 v03로 갱신, 업로드 정보 publish/youtube-upload_v02.md(썸네일 문구만 변경, 게시 줄 유지). 게시된 영상 썸네일 교체는 사용자가 YouTube에서 직접. `--stage final` pass.
- 2026-11-07 Claude Code: 사용자가 고정 댓글을 한 줄(“비밀 편지를 받은 사람이 하필 반대편의 심환지였던 이유, 여러분은 뭐라고 생각하시나요?”)로 게시 → publish/youtube-upload_v03.md. Notion 본문 대본을 최종 영상 대본으로 갱신, 이미지버전(썸네일 v03)·인계패키지(삭제된 경로 비움) 정리.

- 2026-11-20 Claude Code: 채널 대조(사용자 “나머지도 맞추고 커밋해줘”) → 게시본 nOa0Vekoj18·제목 ‘정조는 왜 반대편 신하에게 비밀 편지를 썼을까? #역사쇼츠 #한국사 #조선왕조실록’으로 completion-record 갱신(이전 K1UNtZgk-ag는 열리지 않음, 영상 내용 변경 여부는 미확인). 대본 변경 내역이 이전 기록과 같아 claims_rechecked 유지, --stage final pass. Notion 게시제목·URL 갱신.
