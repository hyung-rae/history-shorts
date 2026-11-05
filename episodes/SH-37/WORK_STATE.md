# SH-37 작업 인계

- 현재 작업자: 없음 · 4단계 인계완료(2026-11-05, Claude Code)
- 기준 커밋: f9b9e7f (main)
- 최근 작업: 4단계 인계 — publish/youtube-upload_v01.md, HANDOFF.md 인계본·미확인 범위, manifest version prompts-v01 → images-v01, review.json 네 역할 지문 2054a3ef4cb2(history는 script·claims 불변 확인 후 기록, 판단 변경 없음), handoff 담당자 점검 pass, 패키지 deliveries/SH-37_images-v01_2054a3ef4cb2/(로컬 폴더), Notion 인계완료
- 다음 작업: 외부 영상 제작·업로드(사용자) → Notion 업로드완료 직접 기록. 로컬 회수는 요청 시(stage5)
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
