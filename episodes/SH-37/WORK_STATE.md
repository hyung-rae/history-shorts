# SH-37 작업 인계

- 현재 작업자: 없음 · 3단계 이미지 18장 승인 ② 완료(2026-11-07, Codex)
- 기준 커밋: f9b9e7f (main)
- 이전 작업: 4단계 인계 — publish/youtube-upload_v01.md, HANDOFF.md 인계본·미확인 범위, manifest version prompts-v01 → images-v01, review.json 네 역할 지문 2054a3ef4cb2(history는 script·claims 불변 확인 후 기록, 판단 변경 없음), handoff 담당자 점검 pass, 패키지 deliveries/SH-37_images-v01_2054a3ef4cb2/(로컬 폴더), Notion 인계완료
- 다음 작업: 4단계 인계 — 업로드 정보·담당자 점검 → 지문 갱신 → handoff 검사 → 패키지 재생성 → Notion 이정표 갱신
- Notion 갱신 담당: 작업자(이정표에서만)
- 참고: 황희 전체 조사(SH-36과 공유 가능)는 research/topics/2026-11-05_황희_사료조사.json. SH-36 파일은 다른 세션 작업 중이라 건드리지 않음.

## Codex 실행 결과 (2026-11-05)

- SH-36 LIB-J15-HWANG v01 파일·sha256 확인, SH-37 manifest 연결 완료. 50세 전후 삽입 얼굴 사용. 별도 기준 생성·승인 요청·신규 library 승격 없음(공유 승인 재사용).
- 기본 제공 image_gen으로 장면9장·썸네일 생성. HWANG 첨부는 4-1a와 썸네일만, 나머지는 글 참조. 이전 장면은 시각적으로 비교하되 첨부하지 않음.
- 선택본: 1-1a·3-1a·4-1a는 v02, 나머지6장은 v01. 썸네일 v02. 각 1회 재생성 이력·실패본·정확한 제출 프롬프트·해시·첨부 기준은 images/generation-log.json 및 images/sources/.
- 장면 모아 보기: images/SH-37_scene-overview_v01.jpg. 썸네일: images/SH-37_thumbnail_v02_1080x1920.jpg. 라벨 “육조판서 황희”, 문구 “600년 전에도 / 여기로 출근했다” 직접 확인.
- 최종 장면9장 1080×1920 PNG, 썸네일1080×1920 JPG. 원본941×1672 보존 후 소폭 확대·미세 비율 조정. 공유 기준 원본은 변형 없음.
- 실제 좌우/손/문서 위치에 맞춰 motion9종 보정. manifest·storyboard 선택 경로와 해시·project-settings 현황 갱신.
- 점검표: qa/image-review-v01.md, 공유 기준 확인: qa/reference-review-v01.md. 현대/역사 건물과 산은 재구성. 높은 시점 대응쌍(2-1a↔5-1a)은 정문 높이·배율 차이가 있어 정밀 겹침 전환이 아닌 북향 축의 컷 대응. 사용자에게 고지한 구도 차이를 유지해 승인 ② 수령.
- 승인 ②: 2026-11-05 사용자 “이걸로 하자 고생했어!” — 장면9장(1-1a·3-1a·4-1a v02, 나머지 v01)과 썸네일 v02 승인 ②. 고지한 높은 시점 대응쌍의 정문 높이·크기 차이 유지, 컷 전환 권장. 검수 생략 아님.
- image·consistency 및 숏 review_status pass. 기존 history 검수 보존(지문은 4단계), handoff 미완료.
- --stage draft pass. 단계 변경 없어 Notion 쓰기 없음. 커밋·푸시 없음.

공통 절차: docs/협업과_Git.md

## Codex 요청 (2026-11-05 · 기준: main의 feat(SH-37) 2단계 커밋, SH-36 Codex 작업 뒤)
0. 선행 조건: **SH-36 Codex 작업을 먼저 한다.** SH-36의 HWANG 기준 이미지(50세 전후 얼굴 삽입 포함)가 사용자 승인 ①을 받고 library/refs/joseon-15c/LIB-J15-HWANG_v01.png로 승격된 뒤 시작한다. SH-37은 황희 기준 이미지를 따로 만들지 않는다.
1. 생성 순서: SH-37 manifest HWANG에 library_id·path(library/refs/joseon-15c/LIB-J15-HWANG_v01.png)·sha256·status 기록 → 장면 9장(storyboard 순서 1-1a·1-1b·2-1a·3-1a·3-1b·3-1c·4-1a·5-1a·5-1b) → 썸네일(images/SH-37_thumbnail_v01_prompt.txt)
2. 첨부 기준: 이미지 참조는 HWANG(LIB-J15-HWANG_v01)뿐, 4-1a와 썸네일에만 첨부. 나머지는 글 참조라 첨부하지 않는다.
3. 숏별 주의
   - 4-1a·썸네일의 황희는 판서 시절 약 50세: 시트의 50세 전후 삽입 얼굴 기준, 골격은 시트와 같게. 흉배 없는 탁한 짙은 붉은 단령·사모.
   - 1-1a↔1-1b, 2-1a↔5-1a는 같은 카메라 높이·방향(북향, 정문·북악산 중앙)으로 맞춘다. 앞 장을 구도 참고로 함께 보면서 만든다.
   - 조선 장면(1-1b·2-1a·3-1a·3-1b·4-1a): 흉배 없음, 현존 복원 광화문·경복궁 복제 금지, 흙길 대로·긴 단층 행랑.
   - 3-1b 예조 관원은 황희가 아니다. 제기·봉한 외교 문서·과거 답안지 세 묶음이 구분되어 보이게.
   - 현대 장면(1-1a·3-1c·5-1a·5-1b): 간판·건물명·국기·로고·번호판·모니터 내용 없음. 사람은 뒷모습·실루엣·흐림. 정부서울청사는 왼쪽(서쪽)의 밝은 직사각형 고층, 창 격자.
   - 모든 장면 상단 22~33% 자막 여백, 문서 글씨는 판독 불가 획.
4. 사용자 확인 지점: 장면 9장 모아 보기 / 썸네일 문구 '600년 전에도 / 여기로 출근했다'·라벨 '육조판서 황희' 철자 (기준 이미지 승인은 SH-36에서 끝남)
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정(motion의 Starting frame 줄), 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`
- 2026-11-07 인계 패키지 deliveries/SH-37_images-v01_2054a3ef4cb2/ 삭제. 사용자 지시: “다시 작업하는 편들 deliveries 패키징한거 다 삭제해주고 (이미 완료된 두편도 제거해줘)” · Claude Code.

## 재분할 적용 (2026-11-07 · Claude Code)
- 사용자 결정: "토큰 절약용 숏 합치기 중단, 1~2줄=1장". 제안서 "이대로 진행"(1-1b 3줄 6초 유지, 4-1a·3-1a 기존 이미지 유지: 황희 얼굴 선공개 허용, 3-1a는 영상화 동작을 이조·호조로 좁힘).
- 숏 수: 9숏 → 18숏(기존 이미지 9장 재사용, 새 이미지 9장 필요). 예상 총 약 83초. 대본 문구·cut_id·claim 연결 변경 없음.
- 재번호(이미지 내용·sha256 그대로, prompts는 git mv, images는 mv): 3-1b→3-1d, 3-1c→3-1f, 5-1b→5-1d (image·motion 프롬프트와 motion 안 Selected image 경로 포함). images/generation-log.json은 과거 기록이라 옛 이름 그대로 둔다.
- 기존 숏 영상화 길이·동작 수정: 2-1a 8→6초, 3-1a 8→4초(동작 쌀가마+서리 하나), 3-1d 9→4.5초, 4-1a 12→4.5초(시선 이동 최소), 5-1a 12→4초(버스 정지), 5-1d 11→4초.
- 새 숏 9개(프롬프트 v01 작성 완료, 이미지 없음): 2-1b, 3-1b, 3-1c, 3-1e, 4-1b, 4-1c, 5-1b, 5-1c, 5-1e. 영상화 프롬프트의 Starting frame 줄은 계획 기준이라 생성 뒤 보정한다.
- manifest: 모든 숏 review_status pending(재사용 숏은 "재분할로 재승인 대기" 메모), 새 숏 image·sha256 null, workflow_stage draft. 인계완료·handoff 검사는 재검수 전까지 깨진 상태가 정상. 썸네일 v02는 그대로.
- `--stage draft` pass(미생성 경고 9건).

## Codex 요청 (2026-11-07 · 기준 커밋 4cf80f3 이후 미커밋 작업트리)
1. 생성 순서: **새 숏 이미지 9장만** storyboard 순서로 — 2-1b → 3-1b → 3-1c → 3-1e → 4-1b → 4-1c → 5-1b → 5-1c → 5-1e (각 prompts/SH-37_<숏>_v01_image.txt). 기존 이미지 9장(1-1a v02·1-1b·2-1a·3-1a v02·3-1d·3-1f·4-1a v02·5-1a·5-1d)은 재생성하지 않는다. 썸네일은 다시 만들지 않는다. 기준 이미지 새로 만들지 않음.
2. 첨부 기준: HWANG(library/refs/joseon-15c/LIB-J15-HWANG_v01.png)은 황희 얼굴이 보이는 **4-1c에만** 첨부(4-1b는 익명 뒷모습이라 불필요). 나머지는 글 참조라 첨부하지 않는다. 구도·빛 참고로 인접한 기존 숏 이미지를 첨부하길 권장(사람은 복제하지 않음): 2-1b←2-1a, 3-1b·3-1c←3-1a, 3-1e←3-1d, 4-1b←4-1a, 4-1c←4-1a(구도는 다르게), 5-1b←3-1f, 5-1c←1-1a(같은 방향·아침빛), 5-1e←5-1d.
3. 숏별 주의
   - 2-1b: 같은 모양 대문이 줄지은 한 줄. 대문 개수를 6으로 맞추려 하지 않는다. 현판은 글자 없는 나무판.
   - 3-1b: 병조(창을 든 군사)·형조(서리가 두루마리 법전 묶음). 형벌·잔혹 묘사 금지. 3-1c: 목재 멘 일꾼이 마지막 문을 지나고 안쪽에 표시 없는 다음 문. 3-1a와 같은 대로·낮 빛.
   - 3-1e: 3-1d와 같은 예조 마루를 와이드로, 서리 셋이 제기·봉한 서신·시험지를 각각 다룸. 황희 아님, 글자 판독 불가.
   - 4-1b: 판서급 관원 뒷모습(암적색 단령·날개 작은 사모), 얼굴 비공개, 황희로 읽히면 안 됨. 4-1c: 약 50세 황희 가슴 위 클로즈업, 4-1a(반신)·썸네일과 시선·구도 다르게, 흉배 없음, 50세 전후 삽입 얼굴(나이 보정 문단 포함).
   - 조선 장면: 흉배 없음, 단령에는 날개 달린 사모(챙 모자 금지), 현존 복원 광화문 복제 금지. 현대 장면(5-1b·5-1c·5-1e): 간판·건물명·국기·로고·번호판·모니터 내용 없음, 사람은 뒷모습·익명. 5-1b는 3-1f와 다른 건물이 보이게. 5-1e는 얼굴 없이 손·소품만.
   - 모든 장면 상단 22~33% 자막 여백, 문서 글씨는 판독 불가 획.
4. 사용자 확인 지점: 새 장면 포함 **전체 18장 모아 보기**(images/SH-37_scene-overview_v02.jpg 새로 만들기, 기존 v01은 옛 9장이라 대체) → 사용자 승인. 승인 전 manifest review_status를 pass로 바꾸지 않는다(재사용 숏도 재승인 대기).
5. 끝난 뒤 기록: generation-log·images/sources(새 9장만 추가), manifest 새 숏 image·sha256·review_status, 실제 이미지에 맞춘 영상화 프롬프트 보정(새 숏 motion의 Starting frame 줄), 전체 모아 보기 이미지, WORK_STATE·HANDOFF(숏 18개 반영), `--stage draft`


## Codex 실행 결과 (2026-11-07 · 18숏 모아 보기 v02 승인 대기)

- 기본 제공 image_gen으로 요청 순서 2-1b → 3-1b → 3-1c → 3-1e → 4-1b → 4-1c → 5-1b → 5-1c → 5-1e의 새 9장만 생성. 기준·기존 9장·썸네일 재생성 없음. 기존 파일 10개 해시 불변 확인.
- HWANG 시트는 신규 4-1c에만 첨부(좌하단 약 50세 얼굴); 다른 첨부는 요청된 인접 장면의 구도·빛 참조이며 인물 복제 지시 없음. 2-1b 사모, 4-1c 가슴 위 구도 각각 1회 보정, 미선택본·원본·제출 프롬프트 보존.
- 신규 선택본 images/SH-37_<숏>_v01.png, 1080×1920. 원본 941×1672, 크롭 없이 LANCZOS 확대·미세 비율 보정. images/generation-log.json은 새 기록만 추가, 과거 재번호 전 기록은 유지.
- manifest 새 image·sha256, storyboard 파일명, 신규 motion 9개 Starting frame을 실제 배치로 보정. 5-1e는 뚜껑 있는 컵이라 김 동작 삭제. project-settings·HANDOFF 18숏 현황 반영.
- 전체 모아 보기: images/SH-37_scene-overview_v02.jpg. 실제 점검 qa/image-review-v02.md, 선택본 해시·보존 확인 qa/image-assets-v02.json.
- 차이: 3-1b 법전은 두루마리보다 책 묶음, 3-1c 가까운 문은 왼쪽, 5-1e 손목 주변 소매 일부가 보임. 건축·산·현대 청사는 재구성, 기존 북향 대응쌍의 정문 높이·배율 차이는 그대로.
- 전체 18장 사용자 승인 ② 대기. 모든 숏 pending 유지; 현행 review.json image·consistency·handoff도 pending. 과거 9숏 pass·승인 기록은 qa/review-pre-resplit-v01.json에 보존. 사료 원문·기존 지문은 새 승인으로 바꾸지 않음.
- 커밋·푸시·Notion 갱신·인계 패키지 생성 없음.
- 최종 공정 검사: `python3 scripts/quality_gate.py validate episodes/SH-37/manifest.json --stage draft` pass(errors 0, 초안 구조 검사 안내만). 18장 규격·manifest 해시·기존 10개 파일 보존 확인. 사용자 승인과 구분.


## Codex 피드백 반영 (2026-11-07 · 세 숏 구분 개선)

- 사용자: “2-1b , 3-1a, 3-1b … 이미지가 다 같아보여 좀 명확하게 구분”. 대본·주장·숏 수·순서 변경 없이 이미지 3장과 짝 프롬프트만 수정.
- 2-1b v02: 대문 거리 원근 대신 관청 정면을 넓게 본 건축 전경. 3-1a v03: 인사 명부·기다리는 관원 왼쪽 / 쌀가마·곡물 되·재정 장부 오른쪽 실내. 3-1b v02: 군사 왼쪽 / 법전·재판 관원·청원인 오른쪽 마당.
- 기본 제공 image_gen, 기준 이미지·인접 장면 첨부 없음. 다른 15장·썸네일 재생성 없음 및 해시 불변. 새 3장 원본 보존, 최종 1080×1920.
- manifest·storyboard·project-settings·HANDOFF·generation-log 갱신. 새 버전 image/motion 프롬프트 작성 및 실제 배치 반영. 사용자 승인 전이므로 옛 선택본은 보존.
- images/SH-37_scene-overview_v03.jpg 전체 18장 / images/SH-37_revision-comparison_v03.jpg 수정 3장. qa/image-review-v03.md·qa/image-assets-v03.json.
- 업무를 한 프레임에 압축한 재구성이며 실제 관청 공간 공유를 뜻하지 않음. 3-1b 군사는 재판 경비로도 읽힐 수 있어 외부 자막을 병조(왼쪽)·형조(오른쪽)에 맞춤.
- 전체 사용자 승인 대기, 모든 숏 및 image·consistency·handoff pending. 커밋·푸시·Notion 갱신·패키징 없음.

## 사용자 승인 ② 확정 (2026-11-07)

- 사용자 “이걸로 확정하자!” — 모아 보기 v03 전체 18장 확정. 2-1b v02·3-1a v03·3-1b v02 포함, 그 외 15장·기존 승인 썸네일 v02 유지.
- manifest images-v02, 숏 18개 review_status pass. qa/review.json image·consistency pass(Codex 점검 + 사용자 승인), handoff pending. 사료 검수 원문 보존, 현행 인계 지문은 4단계에서 갱신.
- 승인 증거 qa/user-image-approval-v03.json, 점검표 qa/image-review-v03.md, 모아 보기 images/SH-37_scene-overview_v03.jpg.
- 현행 manifest에 없는 옛 image/motion 프롬프트 정리(상세 승인 JSON). 이미지·생성 원본·실패본·기준·모아 보기 보존. 대본 변경 없음, 대본 학습 기록 작업 없음.
- 신규 라이브러리 승격 없음: 기존 LIB-J15-HWANG 재사용, 새 기준 이미지 없음. 현재 작업자 해제.
- 커밋·푸시·Notion 쓰기·인계 패키지 생성 없음. 3단계 승인 완료와 4단계 인계완료를 구분.

## 2026-11-07 · 재인계 (Claude Code)

- 사용자: “sh-37 도 완료된거 같아”. Codex 생성·피드백 반영 + 사용자 승인 ②(모아 보기 v03, “이걸로 확정하자!”) 확인, 18숏 이미지 미생성 0.
- HANDOFF.md 현재 상태 문구를 재인계로 갱신. 지문 e0da3a7197df로 qa/review.json 네 역할 기록: history pass 유지(대본·claims 변경 없음), image·consistency pass(승인 뒤 HANDOFF 문구만 바뀜), handoff pass(담당자 점검).
- `--stage handoff` pass. 패키지 deliveries/SH-37_images-v02_e0da3a7197df/ (README + shots/ 18폴더, 각 png+motion).
- Notion: 제작상태=인계완료, 인계패키지·인계일(2026-11-07)·이미지버전·다음작업 갱신. 커밋 안 함.

## Codex 요청 · 썸네일 문구 교체 v03 (2026-11-07 · Claude Code)

- 사용자: 정조 v03(“왜 편지 / 안태웠냐?”)처럼 짧고 살짝 자극적인 문구로 교체. 지정 문구 “600년 째 / 같은 출근길”(원문 그대로, 띄어쓰기 포함).
1. 생성: images/SH-37_thumbnail_v03_prompt.txt 전문으로, 기존 images/SH-37_thumbnail_v02_1080x1920.jpg를 편집 대상으로 첨부해 문구만 교체. 선택본 images/SH-37_thumbnail_v03_1080x1920.jpg, 원본 _source.png, _asset.json(문구·라벨·해시·검수 메모), generation-log.
2. 점검: 철자·띄어쓰기를 직접 읽어 확인, 얼굴·관(머리)·라벨 “육조판서 황희” 유지, 문구가 눈·관을 가리지 않음, 아래 12% 여백.
3. 업로드 정보는 publish/youtube-upload_v02.md(썸네일 문구·경로만 바뀜)를 쓴다. 썸네일은 검수 지문·인계 패키지 밖이라 패키지 재생성 없음.
4. 사용자 확인 후 asset.json approval_note 기록. 커밋은 사용자 확인 뒤.
- 2026-11-07 Claude Code: 사용자 지시 “썸네일 … 최종버전 하나만 남겨줘”로 현행보다 옛 썸네일 버전 파일 삭제(현행 버전은 유지SH-37). 

## 2026-11-07 · 썸네일 문구 교체 v03 · 사용자 승인 대기 (Codex)

- 기준 HEAD 531c70f, 지정 프롬프트 전문 + 하단 12% 무문자 조건으로 기존 v02를 built-in image_gen 편집. 새 문구: “600년 째 / 같은 출근길”, 라벨 “육조판서 황희”.
- 저장: images/SH-37_thumbnail_v03_1080x1920.jpg, SH-37_thumbnail_v03_source.png, SH-37_thumbnail_v03_asset.json. generation-log에 원본·선택본·입력·프롬프트 해시 및 점검 기록. 전체 프레임 크롭 없이 1080×1920 리샘플링, 도구 원본 보존.
- 생성자 직접 열람: 철자·띄어쓰기·색상·라벨, 얼굴·관 가림/잘림 없음, 하단 12% 문구 없음 확인. 생성 편집의 미세 질감 차이 가능.
- 네 장 모아 보기로 사용자 승인 대기. approval_status=pending. 승인 전 최종본으로 확정하지 않음. 이전 버전 삭제·manifest/HANDOFF 참조 변경·패키지 재생성·커밋·Notion 변경 없음.

## 2026-11-07 · 썸네일 v03 최종 승인·구버전 정리 (Codex)

- 2026-11-07 사용자 “응 이걸로 확정 / 썸네일 최종버전들만 남기고 나머지들은 다 제거해줘” — SH-36 v03 및 수정 없는 SH-33·SH-37·SH-38 v03 최종 확정.
- 최종: images/SH-37_thumbnail_v03_1080x1920.jpg 및 같은 버전 _source.png·_prompt.txt·_asset.json만 보존. asset.json approval_status=approved, 승인 문구·시각 기록. generation-log 승인·삭제 파일 경로/해시 기록.
- 사용자 지시로 구버전 4개 파일 삭제: SH-37_thumbnail_v02_1080x1920.jpg, SH-37_thumbnail_v02_asset.json, SH-37_thumbnail_v02_prompt.txt, SH-37_thumbnail_v02_source.png.
- manifest·HANDOFF·업로드 정보의 옛 썸네일 참조 정리는 앞선 사용자 지시대로 Claude Code 후속 작업. 본 작업에서는 참조 변경·인계 패키지 재생성·Notion 변경·커밋 없음.
- 2026-11-07 Claude Code: 최종 썸네일 v03로 manifest·HANDOFF·업로드 정보 v02 참조 갱신, review.json 네 역할 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-37_images-v02_1bccdaaa275c/ 재생성(shots는 이전 패키지와 동일, README의 썸네일·업로드 정보 경로만 변경), Notion 인계패키지·이미지버전 갱신.
- 2026-11-07 인계 패키지 deliveries/SH-37_images-v02_e0da3a7197df/ 삭제. 사용자 지시: “옛 패키지 4개랑 SH-35 패키지 지워줘” · Claude Code.
- 2026-11-07 Claude Code: 사용자 지시 “모션 프롬프트에 영상 길이를 2-3초씩만 더 여유롭게”로 영상화 프롬프트에 Target clip length 줄 추가(이미 영상화한 1-1a~2-1b 제외). review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-37_images-v02_0ce9d7cfc138/로 교체(이전 패키지 삭제, 이미지 동일).

## 대본 v1.3 (2026-11-07 · Claude Code)

- 사용자: “각 조마다 내용을 균등하게” → 수정안 A·B 제시 → “수정안 B로 갈게 영상, 이미지 수정은 필요 없어”. 육조 업무 단락 12줄 → 14줄(여섯 조 모두 하는 일 + 지금으로 치면).
- script-v1.3.md(근거표 갱신)·script.md·manifest 3-1 컷 내레이션·storyboard 줄 배분(3-1a 4줄 8초, 3-1b 4줄 8초, 3-1c 2줄 5초, 3-1d 1줄 4초, 3-1e 1줄 3초, 3-1f 그대로)·3-1a~e 영상화 길이(Approximate·Target) 갱신. 이미지 변경 없음.
- 바뀐 문장 claims 재대조(YC02·03·06·07, 현대 부처는 편집 비유), docs/production/대본_수정_학습.md 기록 후 script-v1.2.md 삭제(Git 40d27db에 보존).
- review.json 지문 갱신, `--stage handoff` pass, 패키지 deliveries/SH-37_images-v02_2a9d7f884417/로 교체(01~04 그대로). Notion 대본 본문·대본버전·인계패키지·다음작업 갱신.
- 업로드 정보 v02 설명의 예조 문장(‘학교’ 포함)은 사료 범위 안이라 그대로 둠.
- 2026-11-07 추가(같은 v1.3): 사용자 수정 2건 반영 — ‘지금의’ 반복 정리(3-1a~3-1c), 육조 소개 4줄 → 2줄 이름 나열(안 C, 2-1a·2-1b 각 5초). 사용자 “앞 구간은 C로 함 그리고 이거 수정한걸로 반영했어!”. 01~04 영상화 프롬프트는 이미 영상화돼 그대로 둠. 대본 수정 학습 기록 갱신.
- 2026-11-07 추가(같은 v1.3): 사용자 “이 황희부분은 통째로 날릴꺼야 / 썸네일도 그래서 수정필요해”. 4-1 컷(4-1a~c) 삭제 → 15숏, expected_cut_ids에서 4-1 제거, 4-1 image/motion 프롬프트 삭제(이미지 파일은 로컬 보존). HC01~HC07 unused. 업로드 정보 v03(황희 문구·태그 제거, 썸네일 v04). 썸네일은 사용자 선택 “육조거리 풍경”.

## Codex 요청 · 썸네일 v04 육조거리 풍경 (2026-11-07 · Claude Code)

1. 생성: images/SH-37_thumbnail_v04_prompt.txt 전문으로 새로 생성(문구 교체가 아닌 새 그림). 첨부는 images/SH-37_2-1a_v01.png·images/SH-37_2-1b_v02.png(시대 건축·색감 참고만). 황희·특정 인물 얼굴 없음.
2. 문구: 라벨 ‘육조거리’, 헤드라인 ‘600년 째 / 같은 출근길’(띄어쓰기 그대로). 철자 직접 확인, 아래 12% 여백, 현판·간판 글자 금지, 문은 단층 문루 하나(현대 2층 광화문 금지).
3. 저장: images/SH-37_thumbnail_v04_1080x1920.jpg, _source.png, _asset.json, generation-log. 사용자에게 보여 승인받고 asset.json에 기록.
4. 승인 뒤 v03(황희 얼굴) 파일 삭제와 manifest·HANDOFF 참조 갱신·재패키징은 Claude Code가 한다. 커밋·Notion 변경 없음.
- 2026-11-07 Claude Code: 썸네일 v04(육조거리) 확정 확인·직접 열람, 사용자 지시로 v03(황희 얼굴) 파일 삭제, manifest·HANDOFF·project-settings·업로드 정보 v03 참조를 v04로 정리.
- 2026-11-07 Claude Code: 사용자 “3-1c 모션 프롬프트 내용 줄여줘, 영상 생성할 때 계속 에러” → 3-1c motion을 핵심 6줄(약 480자)로 축약. 원문은 images/sources/SH-37_3-1c_v01_motion-before-short.txt.

## Codex 요청 · 3-1a2 보충 컷 병조 1장 (2026-11-07 · Claude Code)

- 사용자: “병조 대본에 추가할 이미지가 없는것 같은데 이것좀 추가해서 패키지에 추가해줄래? (추가자료로)”. 내레이션 “병조는 군사와 무관 인사를 맡았습니다. / 국방부가 하는 일이죠.”(약 4초)용. 3-1a(이조·호조)와 3-1b(병조·형조) 사이에 두려고 3-1a2로 이름 붙임 → 3-1b는 형조 두 줄에 쓰면 됨.
- 빠른 추가: storyboard·manifest·지문 변경 없음, 검수 기록 밖 보충 컷. 확인 후 인계 패키지에 `추가_` 이름으로 넣는다.
1. 생성: prompts/SH-37_3-1a2_v01_image.txt → images/SH-37_3-1a2_v01.png(1080×1920). 영상화는 짧게 쓴 _motion.txt(오류 대응 축약형).
2. 첨부: 인물 기준 없음(HWANG 금지). images/SH-37_3-1b_v02.png를 복식·빛·건축 참고로 첨부.
3. 주의: 병조 관원은 익명, 흉배 없음, 사모는 작은 날개·챙 없음. 무관 후보는 짧게 줄 선 대기 장면, 싸움·겨눈 무기 없음. 글자는 판독 불가 획.


## Codex 실행 · 3-1a2 병조 보충 컷 (2026-11-07 · 사용자 확인 대기)

- 기준 HEAD a2574cf. 지정 image 프롬프트 전문과 참조 용도 보충문으로 built-in image_gen 1장 생성. 첨부는 3-1b v02 한 장(복식·빛·건축 참고), 황희 기준 첨부 없음.
- 선택본 images/SH-37_3-1a2_v01.png(1080×1920), 원본 images/sources/SH-37_3-1a2_v01_native.png(941×1672). 크롭 없이 LANCZOS 리샘플링. generation-log에 프롬프트·참조·원본·선택본 해시와 직접 열람 기록.
- 무관 후보 네 명과 암적색 관원, 뒤 보조 관원 한 명. 흉배·챙·겨눈 무기·판독 가능한 글자 없음, 상단 자막 여백 확인. 왼쪽 마지막 후보 일부는 프레임 밖. 기존 짧은 motion 프롬프트는 실제 장면과 맞아 유지.
- 사용자 확인 대기. storyboard·manifest·검수 지문 변경 및 패키지 추가 없음. 확인 뒤 추가_ 이름으로 인계 패키지에 추가. 커밋·Notion 변경 없음.


## 3-1a2 병조 보충 컷 확정·추가자료 인계 (2026-11-07 · Codex)

- 사용자 “응 이걸로 확정”으로 images/SH-37_3-1a2_v01.png 승인. generation-log에 승인 문구·시각·인계 파일 해시 기록.
- 현행 패키지 deliveries/SH-37_images-v02_8b0e544f372f/ 루트에 추가_SH-37_3-1a2_v01.png와 추가_SH-37_3-1a2_v01_motion.txt 추가. 3-1a와 3-1b 사이 병조 내레이션용, 약 4초/영상 생성 6~7초.
- 두 추가 파일 원본 해시 일치 및 기존 패키지 파일 해시 불변 확인. 검수 기록 밖 보충 자료이며 storyboard·manifest·HANDOFF·검수 지문 변경, 재패키징, Notion·커밋 없음.
- 2026-11-07 Claude Code: 사용자 안 A 반영 — “조선의 장관들입니다.” → “조선의 공무원, 관리들입니다.”(2-1a). YC12 unused, 대본 수정 학습 기록.
- 2026-11-07 Claude Code: 사용자 요청으로 3-1d motion도 짧은 형식(약 500자)으로 축약. 원문 images/sources/SH-37_3-1d_v01_motion-before-short.txt.
- 2026-11-07 Claude Code(같은 v1.3 추가): 사용자 “육조에 대한 간단설명으로 한문장 정도 추가” → 안 3개 중 “판서 소개형” 선택. 2-1b에 “나랏일을 여섯 갈래로 나눠 맡았고, 각 조의 우두머리는 판서였습니다.” 추가(script·script-v1.3 근거표·storyboard 2-1b 8초·manifest 2-1 narration·claim YC12 pass 재연결·HANDOFF). 2-1b 이미지·영상화 프롬프트는 이미 영상화돼 그대로 둠. 대본 수정 학습 기록 갱신.
- 2026-11-07 Claude Code(같은 v1.3 추가): 사용자 “조선의 공무원 관리들입니다 랑 광화문 앞 길 … 이음이 좀 부자연스러워” → 안 3개 중 “출근길 잇기” 선택. 2-1a 둘째 줄을 “그들이 향한 곳은 광화문 앞 길 양쪽의 관청들, 그중에서도 여섯 곳.”으로(script·script-v1.3·storyboard·manifest). 2-1a 이미지·영상 그대로, 예상 길이 5초 유지.
- 2026-11-07 Claude Code(같은 v1.3 추가): 사용자 “좀만 더 짧고 간결하게 (그리고 앞에 문맥하고 잘이어지게)” → 2-1b 추가 문장을 “나랏일을 나눠 맡았고, 우두머리는 판서였죠.”로 축약(“나눠 맡았고형” 선택). storyboard 2-1b 8초 유지.
- 2026-11-07 Claude Code: 사용자 “그렇게 해줘” → 남은 긴 영상화 프롬프트 9개(3-1a·3-1b·3-1e·3-1f·5-1a~5-1e)를 짧은 형식(500~600자)으로 변환, 원문 images/sources/*-before-short.txt. 01~04는 이미 영상화돼 그대로. 규칙(stage2·history-video-prompts)을 짧은 형식 기본으로 변경.
- 2026-11-07 Claude Code: 재패키징 때 빠진 병조 보충 컷을 현행 패키지 deliveries/SH-37_images-v02_ea62a93f8948/shots/05b_추가_3-1a2/에 다시 넣고 README 숏 표·안내 추가. (재패키징하면 다시 넣어야 함)

## 게시·회수 (2026-11-07 · Claude Code)

- 사용자 “육조도 동영상 업로드 완료했어” + URL https://youtube.com/shorts/UZzK-CLjHM8. 제목은 YouTube oEmbed로 확인.
- 최종 대본: 사용자가 이 세션에서 확정한 로컬 v1.3 내레이션(Notion 본문은 2-1a·2-1b 최종 수정 전이라 로컬을 원본으로 함)을 script-final.txt로 저장. 인계 대본과 내레이션 동일(머리말만 차이) → 재대조할 새 주장 없음, claims_rechecked true.
- completion-record 업로드완료, --stage final pass, 업로드 정보 v03 게시 줄 기록, Notion 업로드완료·게시제목·업로드URL·완료일·대본 본문 갱신.

- 2026-11-20 Claude Code: 채널 대조 → 게시본 ubnHxlRp5CQ로 completion-record 갱신(이전 UZzK-CLjHM8는 열리지 않음, 영상 내용 변경 여부는 미확인). 대본 변경 내역 동일, claims_rechecked 유지, --stage final pass. Notion URL 갱신.
