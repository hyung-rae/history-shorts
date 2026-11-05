# SH-37 작업 인계

- 현재 작업자: SH-36 세션으로 인계(2026-11-05, 사용자 지시). 이전: Claude Code(SH-37 1~2단계)
- 기준 커밋: b3de2a7
- 최근 작업: 2단계 초안 — storyboard.csv 9숏(약 76초 추정, 사용자 요청으로 12→9), 숏별 image/motion 프롬프트, 황희는 SH-36 HWANG library 재사용(자체 기준 시트 없음), 썸네일 프롬프트 v01, manifest draft, 15세기 고증 문서 보충. --stage draft pass
- 다음 작업: SH-36 Codex 작업(HWANG 승인·library 승격) 끝난 뒤 아래 Codex 요청 진행. Notion 이미지 작업중으로 갱신함
- Notion 갱신 담당: Claude Code
- 참고: 황희 전체 조사(SH-36과 공유 가능)는 research/topics/2026-11-05_황희_사료조사.json. SH-36 파일은 다른 세션 작업 중이라 건드리지 않음.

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
