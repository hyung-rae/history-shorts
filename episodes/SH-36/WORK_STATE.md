# SH-36 작업 인계

- 현재 작업자: 없음 · 4단계 인계완료(2026-11-05, Claude Code)
- 현재 공정: 4단계 인계완료(2026-11-05) · 패키지 deliveries/SH-36_images-v01_54aa7a6afc3c/(로컬 폴더) · handoff pass · Notion 인계완료 · 다음: 사용자 외부 영상 제작 → Notion 업로드완료 직접 기록
- 출발: 사용자 지시(2026-11-05) — 세종 대 황희의 거듭된 사직·은퇴 거절(웃음 포인트) + 덜 알려진 사실(고려 때 관직 진출 등)
- Notion: SH-36 (제작상태 인계완료, 인계일 2026-11-05) https://app.notion.com/p/40faeb6ca5a981a7ae9afd56da9fbb14
- 근거: claims.json C01~C45 · 대본 연결 25 pass, 20 unused · C35 text 안건 오기 정정(주 조율자)
- 다음 작업: 외부 영상 제작·업로드(사용자). 로컬 회수는 요청 시(stage5)
- 4단계(2026-11-05): publish/youtube-upload_v01.md, HANDOFF.md 인계본·미확인 범위, review.json 네 역할 지문 daed42… → manifest version images-v01 통일 후 54aa7a6afc3c로 갱신(사료·이미지 판단 변경 없음, script·claims 불변 확인), handoff 담당자 점검 pass
- 2단계 진행(2026-11-05): storyboard·프롬프트 v01 작성, draft pass. 사용자 요청으로 17장→12장(옛안 history/). 썸네일 문구 A 확정(황희 / 일흔에 낸 사직서 / 왜 안 받아줘?). manifest 갱신으로 history 검수 지문은 인계 전 재기록 필요(대본·claims 불변)
- 검수 주의(프롬프트·설명란): C10 소환 주체는 상왕 태종(세종이 불렀다 금지) · C25 시는 도승지 김돈에게 부침(왕에게 바치는 장면 금지)
- 사용자 결정(2026-11-05): 훅 A, 서달 사건·황금 대사헌 제외 · library/eras/joseon-15c.md의 SH-36·SH-37 보충 절은 커밋할 때 함께 넣음(사용자 확인)
- Notion 갱신 담당: 작업자

## 장면·썸네일 실행 결과 (2026-11-05)

- 기본 제공 image_gen으로 장면 12장·썸네일 1장 생성, 승인 기준 HWANG·SEJONG만 숏별 manifest에 따라 첨부. 6-1b는 이미지 첨부 없이 글 참조 사용.
- 기준 승인 ①: 사용자 “응 이걸로하자”. LIB-J15-HWANG v01 승격 완료. SH-37 파일은 수정하지 않았고 같은 library를 사용할 수 있음.
- 선택본: images/SH-36_<숏ID>_v01.png(5-1b만 v02), 장면 모아 보기: images/SH-36_scene-overview_v01.jpg. 전부 1080×1920, 원본 941×1672 별도 보존.
- 썸네일: images/SH-36_thumbnail_v01_1080x1920.jpg. 실제 문구 “황희 / 일흔에 낸 사직서 / 왜 안 받아줘?” 확인.
- 점검표: qa/image-review-v01.md. 실제 좌우·소품 시작 상태로 motion 12종 보정. manifest path·sha256, storyboard 선택본/프롬프트 경로, project-settings 현황 갱신.
- 5-1b의 불필요 안석·보따리로 1회 재생성, v01 rejected 보존 → v02 선택. 다른 숏 재생성 없음.
- 한계: 2-1a의 27세는 성숙하게 표현, 2-1b·5-1b 측후면 얼굴 확인 제한, 글 참조 소품의 작은 문양·방석 주름 차이. 용보 발톱 수 미확정. 자세한 범위는 점검표.
- 사용자 승인 ②: 2026-11-05 사용자 “응 확정할게” — 장면 모아 보기 v01의 12장(5-1b는 v02) 및 문구 A 썸네일 v01 승인 ②. 점검표에 기록한 재구성·판독 한계 유지, 검수 생략 결정 아님.
- review image·consistency와 숏별 review_status pass 확정. history 기존 검수는 보존(인계 전 입력 지문 변화 재확인 필요).
- draft 검사 pass. 3단계 완료 기록만 확정, Notion은 인계완료 이정표 전이라 이미지 작업중 유지. 커밋·푸시 없음.

## Codex 실행 기록 (2026-11-05 · 최초 기준 생성 시점)

- 후속 승인: 2026-11-05 사용자 “응 이걸로하자” — HWANG 기준 v01 승인 ① 및 SH-37 공유용 library 승격 진행
- 승격 완료: LIB-J15-HWANG v01 (원본 SHA256 유지). 아래 승인 대기 문구는 최초 생성 시점 기록.

- HWANG 기준 v01: images/refs/SH-36_REF-HWANG_v01.png. 원본 해상도 유지. 모아 보기: images/SH-36_reference-overview_v01.jpg.
- 기본 제공 image_gen 사용. 생성 로그·제출 프롬프트·원본 위치·해시: images/generation-log.json, images/sources/.
- 실제 시각 점검: qa/reference-review-v01.md. 50세·70세·80대 후반 얼굴 선명·골격 유사. 3/4 확대 사모 상단이 화면 경계에 근접/일부 잘리나 정면 전신에서 전체 관 확인 가능. 재생성 0회.
- manifest HWANG path·sha256 기록, status는 pending(사용자 승인 ① 전). library 승격 미실행. image·consistency 최종 pass 미기록.
- Notion 조회 결과 이미지 작업중 확인. 단계 변경이 없어 쓰기 없음.
- draft 검사 pass(공정 구조 검사). 장면 12장·썸네일은 승인 ① 뒤 진행. 커밋 없음.

공통 절차: docs/협업과_Git.md

## Codex 요청 (2026-11-05 · 기준: main의 feat(SH-36) 2단계 커밋)

사용자 장면 구성 확정(2026-11-05, 12장). 썸네일 문구 A 확정.

1. 생성 순서: 기준 이미지(prompts/SH-36_reference-sheet_v01.txt: **HWANG 1종만**) → 모아 보기 → 사용자 승인 ① → **library 승격**(아래) → 장면 12장(storyboard.csv 순서) → 썸네일(images/SH-36_thumbnail_v01_prompt.txt)
1-1. **HWANG 공유(사용자 2026-11-05)**: 이 편의 HWANG 기준을 SH-37(황희 47~54세)도 쓴다. 시트에 50세 전후·80대 후반 얼굴 삽입을 넣었고 얼굴·관복 색(탁한 짙은 붉은 단령)은 SH-37 HWANGHUI 묘사와 맞췄다. 승인 ① 뒤 기준 점검(qa/reference-review-v01.md)까지 마치면 library/refs/joseon-15c/LIB-J15-HWANG_v01.png로 복사하고 library/refs/index.json에 항목을 추가한 뒤, SH-36 manifest HWANG에 library_id·path·sha256을 적는다(library/refs/README.md). SH-37은 그 library 파일을 첨부해 나이를 바꾼다
1-2. **삽입 3개 대응(사용자 2026-11-05 권장안 수용)**: 생성 결과에서 70세 정면·3/4 얼굴이나 50세·80대 삽입 얼굴이 흐리거나 서로 달라 보이면, 집 차림 삽입을 빼고 1회만 다시 생성한다(집 차림은 장면 프롬프트의 글 묘사로 대신). 그래도 문제면 사용자 판단을 받는다
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조(HWANG·SEJONG)만. SEJONG은 library/refs/joseon-15c/LIB-J15-SEJONG_v01.png(승인본, sha256 고정) 그대로 첨부하고 다시 만들지 않는다. HALL·HOME·GIFT·MEMORIAL·GORYEO·NAMWON·OFFICE·GATE·RUNNER는 글 참조
3. 숏별 주의:
   - 황희 나이: 1-1a·1-1b·3-1a는 70세 전후, 4-1a·4-1b는 77~78세, 5-1a·5-1b·6-1a는 HWANG 시트의 80대 후반 변형. 2-1a는 같은 얼굴의 27세(고려 말 녹색 단령·사모), 2-1b는 50대 후반(관모 없이 망건·평상복). 얼굴 골격은 모두 같게
   - 1-1a는 황희·세종 두 얼굴이 다 보이는 대각 구도. 1-1b·4-1b·6-1b의 지팡이·안석(GIFT)은 같은 모양 유지
   - 2-1b: 왕을 그리지 않는다. 멀리 오는 사람은 누가 보냈는지 드러나지 않게(사료 검수 주의 C10: 소환 주체는 상왕 태종)
   - 4-1a: 시는 도승지에게 부친 것. 왕에게 바치는 장면 금지(검수 주의 C25). 밥상과 접힌 종이만
   - 3-1b: 번개는 문밖의 자연스러운 섬광 한 번. 발광 효과 금지
   - 6-1b: 사람 없음. 임종·시신 묘사 금지
   - 흉배 없음(1454 이전). 모든 문서 글자는 판독 불가 획. 상단 22~33% 자막 여백
   - 고증: library/eras/joseon-15c.md ‘황희편 보충’(대부분 [재구성])
4. 사용자 확인 지점: 기준 이미지 모아 보기(HWANG) / 장면 모아 보기 / 썸네일(문구 A: 황희 · 일흔에 낸 사직서 · 왜 안 받아줘? 철자 직접 확인)
5. 끝난 뒤 기록: HWANG library 승격(index.json), images/generation-log.json·images/sources, manifest path·sha256, 실제 이미지에 맞춘 _motion.txt 보정, 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`
- 2026-11-07 인계 패키지 deliveries/SH-36_images-v01_54aa7a6afc3c/ 삭제. 사용자 지시: “다시 작업하는 편들 deliveries 패키징한거 다 삭제해주고 (이미 완료된 두편도 제거해줘)” · Claude Code.

## 재분할 적용 (2026-11-07 · Claude Code)

- 사용자 결정(2026-11-07): "토큰 절약용 숏 합치기 중단, 1~2줄=1장". 제안서(resplit_SH-36)를 "이대로 진행"으로 승인. 3~4초 짧은 숏(3-1d·5-1b 등)은 합치지 않고 유지, 5-1a 이미지(여든 후반)·5-1c(3줄) 그대로.
- 숏 수 12 → 24. 기존 이미지 12장 전부 재사용(바이트·sha256 불변), 새 이미지 12장 생성 대기. 합계 약 121초(가안, 낭독 실측 전). 내레이션은 확정 대본 그대로, 줄 단위로만 분할, cut_id 유지.
- 재번호(이미지 png·image/motion 프롬프트 이름 변경, 영상화 프롬프트 Selected image 경로 갱신): 1-1b→1-1c, 2-1b→2-1c, 3-1b→3-1e, 4-1b→4-1c, 5-1b(v02)→5-1c(v02), 6-1b→6-1c. 구 5-1b v01 프롬프트 2개(폐기본)는 그대로 둠. images/generation-log.json·qa/image-review-v01.md는 과거 기록이라 고치지 않음(옛 숏 ID로 적힘, 위 대응표로 읽을 것).
- 새 숏(12): 1-1b, 1-1d, 2-1b, 2-1d, 3-1b, 3-1c, 3-1d, 4-1b, 4-1d, 5-1b(v03), 6-1b, 6-1d. 프롬프트 `_image.txt`·`_motion.txt` 작성 완료(motion 시작 프레임은 계획 구도라 생성 뒤 보정).
- 기존 영상화 프롬프트 수정: 길이 전부 새 초로, 1-1a·6-1a 주 동작 변경, 4-1c 동작 한 가지, 3-1e 고개 기울임 삭제, 2-1c 기수 전진 명확히.
- manifest: 24숏 모두 review_status pending(재사용 숏은 approval_note에 재승인 대기 기록), workflow_stage draft. draft 검사 pass(새 이미지 12장 미생성 경고만). handoff 검수 지문은 깨진 상태가 정상 — 이미지 생성·점검·사용자 승인 ② 뒤 재검수 필요. 인계는 다시 해야 함.
- 낭독 실측 뒤 확인: 5-1c(3줄·8초 경계). 모아 보기(scene-overview_v01.jpg)·점검표·review.json·library는 이번에 고치지 않음.

## Codex 요청 (2026-11-07 · 기준 커밋 4cf80f3 이후 미커밋 작업트리)

사용자 결정: 숏 합치기 중단, 내레이션 1~2줄=이미지 1장. 새 이미지 12장만 만든다. 기존 12장(재번호됨)·썸네일·기준 이미지는 다시 만들지 않는다(재생성 금지, 삭제 금지).

1. 생성 순서: 새 숏 이미지 12장만, storyboard.csv 순서대로: 1-1b → 1-1d → 2-1b → 2-1d → 3-1b → 3-1c → 3-1d → 4-1b → 4-1d → 5-1b(v03) → 6-1b → 6-1d. 파일명은 프롬프트와 같은 이름(images/SH-36_<숏ID>_v01.png, 5-1b만 v03). 기존 이미지(1-1a, 1-1c, 2-1a, 2-1c, 3-1a, 3-1e, 4-1a, 4-1c, 5-1a, 5-1c(v02), 6-1a, 6-1c)와 썸네일은 건드리지 않는다.
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조(HWANG·SEJONG, library 승인본)만. 새 숏: 1-1b SEJONG(손만 나오면 생략 가능) / 1-1d HWANG·SEJONG / 2-1b·2-1d·3-1b·3-1d·5-1b·6-1d HWANG / 3-1c·4-1b SEJONG / 4-1d·6-1b 첨부 없음(글 참조). 연속성: 이어지는 인접 기존 숏 이미지를 구도·빛 참고용으로 추가 첨부 권장(예: 1-1b→1-1a·1-1c, 2-1b→2-1a, 2-1d→2-1c, 3-1b→3-1a, 3-1c→3-1e, 4-1b→4-1a, 4-1d→4-1c, 5-1b→5-1a·5-1c, 6-1b→6-1a·6-1c, 6-1d→6-1c). 참고용이라 구도·인물을 복제하지 않는다.
3. 숏별 주의:
   - 황희 나이: 1-1d·3-1b·3-1d는 70세 전후, 2-1b는 27세(뒷모습), 2-1d는 2-1c와 같은 58~62세(평상복·망건), 5-1b는 여든 후반(손만), 6-1d는 여든 후반 가슴 위 정면(관 없이 상투, 살아 있는 조용한 쓴웃음). 얼굴 골격은 모두 같게
   - 2-1b 젊은 황희: 별도 기준 이미지 없음. 얼굴이 거의 안 보이는 뒷모습·원경, 2-1a와 복식(짙은 녹색 단령·사모) 일치
   - 2-1d: 왕을 그리지 않는다. 문서를 건네는 관원의 발신자를 드러내지 않음(소환 주체는 상왕 태종, C10)
   - 1-1b: 세종은 손·붓만(얼굴 없음), 글자는 판독 불가 획. 1-1d는 SEJONG 기준 대홍 곤룡포 고정(흔한 사극식 곤룡포 금지)
   - 3-1c: 세종 측면 반신(3-1e의 정면 구도와 다르게). 3-1b·3-1d는 사랑방, 반려 문서·귀에 댄 손으로 웃음 포인트
   - 4-1b: 관원은 뒷모습, 얼굴 안 보임. 4-1d: 관원 전원 뒷모습·얼굴 없음, 맨 앞 한 자리만 비어 있음
   - 6-1b: 문서 꾸러미를 든 관원이 사립문으로 향함, 황희는 안 나옴. 6-1d: 임종·누운 자세·시신·형체 묘사 금지
   - 흉배 없음(1454 이전). 모든 문서 글자는 판독 불가 획. 상단 22~33% 자막 여백. 같은 편 기존 소품(지팡이·안석 GIFT) 모양 유지
4. 사용자 확인 지점: 새 장면을 포함한 전체 24장 장면 모아 보기를 v02로 새로 만들어(images/SH-36_scene-overview_v02.jpg) 사용자 승인. 썸네일은 다시 만들지 않는다.
5. 끝난 뒤 기록: images/generation-log.json·images/sources(새 12장), manifest 새 숏 image·image_sha256, 새 이미지(및 재사용 숏) 실제 열람 뒤 review_status·점검표 갱신(재사용 숏도 새 장면표 기준 재승인), 실제 이미지에 맞춘 새 숏 12개 `_motion.txt` 보정(시작 프레임 서술), 장면 모아 보기 v02, WORK_STATE·HANDOFF, `--stage draft`

## Codex 실행 결과 (2026-11-07 · 24숏 재분할)

- 작업자 Codex, 시작 HEAD 14ab056. WORK_STATE 맨 아래 2026-11-07 요청과 현재 storyboard 순서로 새 12숏만 생성: 1-1b → 1-1d → 2-1b → 2-1d → 3-1b → 3-1c → 3-1d → 4-1b → 4-1d → 5-1b(v03) → 6-1b → 6-1d. 기본 제공 image_gen 사용, 승인 HWANG·SEJONG만 인물 기준으로 첨부하고 인접 기존 숏은 빛·공간·소품 연속성 참고로 첨부했다. 4-1d는 글 참조만으로 최초 생성.
- 4-1d의 빈 한 자리 구별이 약해 최초 12장 생성 뒤 해당 새 숏만 1회 보정. 첫 결과는 sources/*attempt01_rejected.png에 보존, 선택본은 요청 파일명 v01 유지. 나머지 재생성 없음. 기존 12장·썸네일·기준 이미지는 재생성·삭제·바이트 수정 없음(생성 전후 SHA256 대조).
- 새 선택본 12장 images/SH-36_<숏ID>_v01.png(5-1b만 v03), 총 선택본 24장 모두 1080×1920. 최초 원본 941×1672, 4-1d 보정 원본 916×1717. 중앙 fit/LANCZOS 출력, 네이티브 원본·제출 프롬프트는 images/sources/*resplit*로 보존. images/generation-log.json에 새 실행만 추가(기존 2026-11-05 기록·옛 ID는 불변).
- manifest 새 숏 image·image_sha256 기록. 새 motion 12개 시작 상태·좌우·소품 보정(1-1b 문서 더미 우하, 3-1b 열린 문서, 3-1c 더미 좌하, 4-1b 기존 들어 올린 손 유지, 6-1b 사립문 방향 등). 영상 생성 없음.
- 전체 모아 보기: images/SH-36_scene-overview_v02.jpg(24장, storyboard 순서, NEW/REUSE 표기). 사전 점검: qa/image-review-v02.md, 이미지 해시·보존 확인: qa/image-assets-v02.json. 새 생성 결과와 기존 12장을 새 모아 보기에서 실제 열람했다. 고증 재조사·원본 전수 확대 검수는 하지 않았다.
- 사용자 승인 ② 대기: 모든 숏 review_status pending 유지, review.json image·consistency·handoff도 pending. 이전 승인·지문은 qa/review-pre-resplit-v01.json에 보존. history 기존 검수는 보존하되 입력 지문은 아직 갱신하지 않음. 승인·인계 재검수 전 패키지 생성 없음.
- 한계: 2-1a 나이 성숙, 2-1b·2-1c·5-1c 얼굴 확인 제한, 2-1d 흰머리로 연령 높게 보일 여지, 5-1b는 손만·지팡이 근접 원근, 용보 발톱 수 미판독, 4-1d 빈 자리 배치는 재구성. qa/image-review-v02.md 참조.
- Notion 단계 변경 없음(이미지 작업중 유지). 커밋·푸시 없음. 다음: 사용자 모아 보기 v02 승인 또는 지정 숏 수정.
- draft 검사 pass(오류 0, 초안 구조 검사로 실제 이미지·사료·일관성 승인과 구분). 현 입력 지문 28672e32401f4811498b1eaccb60c1852b978d3f384b5cc4b2903cb817be672c. 승인 대기 상태로 종료.

## 사용자 승인 ② 완료 (2026-11-07 · 모아 보기 v02)

- 사용자 “응 이걸로 승인할게!” — 재사용 12장과 새 12장을 합친 전체 24장 장면 모아 보기 v02 승인 ②. 모든 숏 review_status pass, qa/review.json image·consistency pass로 확정. 점검표의 재구성·판독 한계 유지, 검수 생략 아님.
- 기준 HWANG·SEJONG은 기존 library 승인·승격 상태 유지, 추가 승격 없음. 썸네일은 2026-11-05 승인본 그대로. 이미지 바이트·모아 보기 파일은 변경하지 않음(모아 보기 상단 approval pending은 제출 시점 표기).
- 3단계 이미지 승인 완료. history 기존 검수 기록 보존, handoff는 재검수 전 pending. 새 인계 패키지 생성·Notion 이정표 갱신·커밋·푸시 없음. 다음 작업은 4단계 인계 재검수.

## 2026-11-07 · 재인계 (Claude Code)

- 사용자: “sh 36도 다된거 같아 확인해봐”. Codex 생성 12장 + 사용자 승인 ②(모아 보기 v02) 확인, 24숏 이미지 미생성 0.
- HANDOFF.md 현재 상태 문구를 재인계로 갱신. 지문 94179b54bf13로 qa/review.json 네 역할 기록: history pass 유지(대본·claims 변경 없음), image·consistency pass(승인 뒤 HANDOFF 문구만 바뀜), handoff pass(담당자 점검).
- `--stage handoff` pass. 패키지 deliveries/SH-36_images-v01_94179b54bf13/ (README + shots/ 24폴더, 각 png+motion, 5-1b는 v03·5-1c는 v02).
- Notion: 제작상태=인계완료, 인계패키지·인계일(2026-11-07)·이미지버전·다음작업 갱신. 커밋 안 함.

## Codex 요청 · 썸네일 문구 교체 v02 (2026-11-07 · Claude Code)

- 사용자: 정조 v03(“왜 편지 / 안태웠냐?”)처럼 짧고 살짝 자극적인 문구로 교체. 지정 문구 “일흔인데 / 퇴사 금지?”(원문 그대로, 띄어쓰기 포함).
1. 생성: images/SH-36_thumbnail_v02_prompt.txt 전문으로, 기존 images/SH-36_thumbnail_v01_1080x1920.jpg를 편집 대상으로 첨부해 문구만 교체. 선택본 images/SH-36_thumbnail_v02_1080x1920.jpg, 원본 _source.png, _asset.json(문구·라벨·해시·검수 메모), generation-log.
2. 점검: 철자·띄어쓰기를 직접 읽어 확인, 얼굴·관(머리)·라벨 “황희” 유지, 문구가 눈·관을 가리지 않음, 아래 12% 여백.
3. 업로드 정보는 publish/youtube-upload_v02.md(썸네일 문구·경로만 바뀜)를 쓴다. 썸네일은 검수 지문·인계 패키지 밖이라 패키지 재생성 없음.
4. 사용자 확인 후 asset.json approval_note 기록. 커밋은 사용자 확인 뒤.

## 2026-11-07 · 썸네일 문구 교체 v02 · 사용자 승인 대기 (Codex)

- 기준 HEAD 531c70f, 지정 프롬프트 전문 + 하단 12% 무문자 조건으로 기존 v01를 built-in image_gen 편집. 새 문구: “일흔인데 / 퇴사 금지?”, 라벨 “황희”.
- 저장: images/SH-36_thumbnail_v02_1080x1920.jpg, SH-36_thumbnail_v02_source.png, SH-36_thumbnail_v02_asset.json. generation-log에 원본·선택본·입력·프롬프트 해시 및 점검 기록. 전체 프레임 크롭 없이 1080×1920 리샘플링, 도구 원본 보존.
- 생성자 직접 열람: 철자·띄어쓰기·색상·라벨, 얼굴·관 가림/잘림 없음, 하단 12% 문구 없음 확인. 생성 편집의 미세 질감 차이 가능.
- 네 장 모아 보기로 사용자 승인 대기. approval_status=pending. 승인 전 최종본으로 확정하지 않음. 이전 버전 삭제·manifest/HANDOFF 참조 변경·패키지 재생성·커밋·Notion 변경 없음.

## 2026-11-07 · 썸네일 문구 재수정 v03 · 사용자 승인 대기 (Codex)

- 사용자 “황희 '퇴사할께요' 로” 요청: 기존 “일흔인데 / 퇴사 금지?” 두 줄을 “퇴사할께요” 골드 한 줄로 교체. 지정 철자 께 그대로 유지. 라벨 “황희” 유지.
- built-in image_gen으로 v02 편집. images/SH-36_thumbnail_v03_prompt.txt 전문, _source.png 원본, _1080x1920.jpg, _asset.json 및 generation-log에 해시·점검 기록 저장.
- 직접 열람: 문구·라벨, 얼굴·관 가림/잘림 없음, 아래 12% 여백 확인. 결과 승인 대기(pending). SH-33·SH-37·SH-38 변경 없음.
- 이전 버전 삭제·manifest/HANDOFF 갱신·패키지 재생성·커밋·Notion 변경 없음.

## 2026-11-07 · 썸네일 v03 최종 승인·구버전 정리 (Codex)

- 2026-11-07 사용자 “응 이걸로 확정 / 썸네일 최종버전들만 남기고 나머지들은 다 제거해줘” — SH-36 v03 및 수정 없는 SH-33·SH-37·SH-38 v03 최종 확정.
- 최종: images/SH-36_thumbnail_v03_1080x1920.jpg 및 같은 버전 _source.png·_prompt.txt·_asset.json만 보존. asset.json approval_status=approved, 승인 문구·시각 기록. generation-log 승인·삭제 파일 경로/해시 기록.
- 사용자 지시로 구버전 8개 파일 삭제: SH-36_thumbnail_v01_1080x1920.jpg, SH-36_thumbnail_v01_asset.json, SH-36_thumbnail_v01_prompt.txt, SH-36_thumbnail_v01_source.png, SH-36_thumbnail_v02_1080x1920.jpg, SH-36_thumbnail_v02_asset.json, SH-36_thumbnail_v02_prompt.txt, SH-36_thumbnail_v02_source.png.
- manifest·HANDOFF·업로드 정보의 옛 썸네일 참조 정리는 앞선 사용자 지시대로 Claude Code 후속 작업. 본 작업에서는 참조 변경·인계 패키지 재생성·Notion 변경·커밋 없음.
- 2026-11-07 Claude Code: 최종 썸네일 v03로 manifest·HANDOFF·업로드 정보 v02 참조 갱신, review.json 네 역할 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-36_images-v01_cd40384c9396/ 재생성(shots는 이전 패키지와 동일, README의 썸네일·업로드 정보 경로만 변경), Notion 인계패키지·이미지버전 갱신.
- 2026-11-07 인계 패키지 deliveries/SH-36_images-v01_94179b54bf13/ 삭제. 사용자 지시: “옛 패키지 4개랑 SH-35 패키지 지워줘” · Claude Code.
- 2026-11-07 Claude Code: 사용자 지시 “모션 프롬프트에 영상 길이를 2-3초씩만 더 여유롭게”로 영상화 프롬프트에 Target clip length 줄 추가. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-36_images-v01_3a261b0e1885/로 교체(이전 패키지 삭제, 이미지 동일).

## 영상 크레딧 상한 맞춤: 24숏 → 20숏 (2026-11-07 · Claude Code)

- 사용자: 정지 숏 대신 “합치거나 추가 모션으로 길이를 조절” → 4쌍 합침(이미지 재생성 없음, 승인본 그대로): 1-1b→1-1a(10초), 2-1c→2-1d(9초), 5-1b→5-1a(7초), 6-1b→6-1a(9초). 합친 숏 영상화에 동작 하나 추가.
- 장면표·manifest에서 4숏 제거(이미지 파일은 로컬 보존, 프롬프트 삭제). 남은 20숏 영상화 프롬프트를 짧은 형식으로 변환(원문 images/sources/*-before-short.txt). 예상 크레딧 20×18=360.
- 규칙: 20개 초과 시 합치기 우선, 정지 숏은 마지막 수단(stage2·history-video-prompts).

## 대본 v1.3 (2026-11-07 · Claude Code)

- 사용자: SH-36 “대본 길이 줄이기” → 기준 “대부분 사람들이 잘 모르는 내용은 포함 … 각양각색 이유로 사직 요청하지만 세종이 어떻게든 거절” → “결말 문종 이야기 빼고 … 설마 세종에 복수? 라는 가정” → 안 D “이게 좋다. 이걸로 하자”.
- 20숏 약 121초 → 19숏 약 104초. 1-1c 한 줄·4-1b(김돈 문답)·‘17년’ 줄·6-1a(문종)·1452년 사망·은퇴 질문 삭제. 2-1c(승인 이미지 그대로) 다시 넣어 양녕·충녕(세종) 줄, 6-1c·6-1d에 ‘세종의 복수?’ 가정과 세종 말 되받기.
- script-v1.3.md(근거표)·script.md·storyboard·manifest·claims(C46 추가 = SH-37 HC12·HC13 옮김, 실록 재열람은 사이트 차단으로 실패, 독립 재검수 아님 / C02·C35 unused)·영상화 프롬프트(2-1c 복원 짧은 형식, 2-1d 단독 동작으로 되돌림, 1-1c·5-1c·6-1c·6-1d 길이)·4-1b·6-1a 프롬프트 삭제(이미지 로컬 보존)·HANDOFF(썸네일 문구 v03 정정 포함)·project-settings.
- 대본 수정 학습 기록 후 script-v1.2.md 삭제(Git b1a1e07에 보존). review.json 지문 갱신, --stage handoff, 패키지 재생성, Notion 대본 본문·대본버전·인계패키지 갱신.
- 2026-11-07 사용자가 Notion 제작상태에 ‘영상 작업중’을 새로 추가하고 SH-36을 영상 작업중으로 바꿈. 새 옵션이 완료 그룹에 들어가 있어 Claude Code가 진행 중 그룹(인계완료 다음)으로 옮김(“완료 그룹에는 업로드완료만” 지시). 운영가이드·stage5·history-notion-publish 스킬·notion-home·DB 설명에 반영.
- 2026-11-07 Claude Code(같은 v1.3): 사용자 “4년 뒤, 세종 때 다시 조정으로 불려 옵니다. 이 문장 지우고 … 오랫동안 일했고 세종때도 계속 일하고 있는 내용을 간략하게 추가” → 안 ‘고려부터 세종까지’. 2-1d를 “고려에서 시작한 벼슬살이는, 세종 때도 계속됩니다.”로(4초 유지, 이미지·프롬프트 불변). review.json 지문 갱신, --stage handoff, 패키지 재생성, Notion 본문·인계패키지 갱신.
- 2026-11-07 인계 패키지 deliveries/SH-36_images-v01_47c54e2fc07c/(20숏 옛 구성)·deliveries/SH-36_images-v01_30550b64e5f5/(v1.3 첫 패키지) 삭제. 사용자 지시: “커밋하고 옛 패키지 두 개 지워줘” · Claude Code. 현행 deliveries/SH-36_images-v01_fae7925b29b2/.

## 대본 v1.4 · 영상 편집 최종본 (2026-11-07 · Claude Code)

- 사용자: “내가 영상 편집하면서 대본 수정했어 확인해줘” → 작업자 지적(‘아흔이 되던 해’ 사실 오류, ‘세종이구요’ 맞춤법, 맨 위 ‘필재’, 3-1d·3-1e 숏 정리) → “최종 본이야 / 여기에 맞게끔 이미지 재작업 필요해보이니 준비해주고 코덱스한테 보낼 프롬프트 준비해주고”.
- 최종본 원문 그대로 script.md·script-v1.4.md(근거표) 반영. ‘필재’는 내레이션 아님으로 보고 제외(사용자 확인 필요). claims C21·C24 unused. 대본 수정 학습 기록 후 script-v1.3.md 삭제(Git feae02f).
- 장면 20숏 약 92초: 3-1d 제외(프롬프트 삭제·이미지 보존), 3-1e 이미지를 images/SH-36_6-1e_v01.png로 바이트 복사(승인 ② 유지, 프롬프트 6-1e로 이름 변경), 새 2-1c2·3-1b2 image/motion 프롬프트 작성, 2-1a·2-1c·3-1c·5-1a·6-1d·6-1e 영상화 길이 갱신, manifest에 1회용 글 참조 CHUNGNYEONG-1418 추가. --stage draft pass(미생성 2장 경고).
- 인계 패키지는 새 이미지 승인 뒤 재생성(현 deliveries/SH-36_images-v01_fae7925b29b2/는 v1.3 기준). Notion 대본 본문·대본버전·다음작업 갱신, 제작상태는 사용자 지정 ‘영상 작업중’ 유지.

## Codex 요청 · SH-36 v1.4 새 장면 2장 (2026-11-07 · Claude Code)

새 이미지 2장만 생성한다. 기존 장면·기준 이미지·썸네일은 재생성하지 않는다(기존 파일 해시 불변 확인). 6-1e는 3-1e 복사본이라 생성하지 않는다.

1. **2-1c2 · 세자 충녕(훗날 세종)** — 내레이션 “그사이 세자 자리는 동생 충녕대군에게 갔죠. / 바로, 세종입니다.”(약 4초)
   - 프롬프트: prompts/SH-36_2-1c2_v01_image.txt 전문 → images/SH-36_2-1c2_v01.png(1080×1920).
   - 첨부: library/refs/joseon-15c/LIB-J15-SEJONG_v01.png(얼굴 동일성만). **나이·수염·대홍 곤룡포·금색 용보는 따르지 않는다** — 22세 무렵, 짧은 수염, 흑색 계열 둥근깃 포·익선관·용보 없음([재구성]). 구도·빛 참고로 images/SH-36_1-1d_v01.png 첨부 가능(사람 복제 금지).
   - 주의: 왕·황희·책봉 의례 군중 없음, 왕좌·단 위에 앉히지 않음. 하급 관원 2명은 작게, 얼굴 숙임.
2. **3-1b2 · 늙고 쇠약한 황희** — 내레이션 “"늙고 쇠약해졌습니다."”(약 2초)
   - 프롬프트: prompts/SH-36_3-1b2_v01_image.txt 전문 → images/SH-36_3-1b2_v01.png(1080×1920).
   - 첨부: library/refs/joseon-15c/LIB-J15-HWANG_v01.png. 73세(1435), 집안 차림, 서서 지팡이에 기대고 허리에 손, 사직서는 겨드랑이. 바로 앞 3-1b(책상에 앉아 돌려받은 사직서)와 구도가 겹치지 않게 전신·마당.
   - 주의: 측은하지 않고 가볍게 과장된 피곤함. 지팡이 끝은 땅에 닿게.
3. 공통: 상단 22~33% 자막 여백, 판독 가능한 글자 없음, 흉배 없음. 원본은 images/sources/, generation-log에 프롬프트·첨부·해시·직접 열람 기록. 두 장을 이웃 장면(2-1c·2-1d / 3-1b·3-1c)과 나란히 보여 사용자 확인을 받는다.
4. 승인 뒤(작업자): manifest image·image_sha256·review_status·approval_note 기록, 영상화 프롬프트 Starting frame 보정, review.json 지문 갱신·--stage handoff, 패키지 재생성(옛 패키지 삭제는 사용자 지시 시), Notion 인계패키지 갱신. Codex는 커밋·Notion 변경 없음.

## Codex 실행 · SH-36 v1.4 새 장면 2장 (2026-11-07 · 사용자 승인 대기)

- 작업자 Codex, 기준 HEAD feae02f. 지정 image.txt 전문과 각 승인 기준 이미지 1장만 첨부하여 built-in image_gen으로 2-1c2·3-1b2 각 1회 생성. 추가 생성·재생성 없음.
- 선택본: images/SH-36_2-1c2_v01.png, images/SH-36_3-1b2_v01.png (1080×1920). 도구 원본 941×1672는 images/sources/SH-36_<숏ID>_v01_source.png에 보존. 전체 프레임 무크롭 LANCZOS 리샘플링.
- 직접 열람: 세자 흑색 포·용보 없음·짧은 수염, 황희 마당 전신·지팡이 지면 접촉·허리 짚기·겨드랑이 문서 확인. 실제 연령 외모·복식은 재구성, 지팡이 세부 조각 차이 가능. 생성 로그에 입력·출력·프롬프트 해시와 열람 기록.
- 이웃 장면 비교: images/SH-36_v1.4-new-scenes-review_v01.jpg (2-1c / 새 2-1c2 / 2-1d, 3-1b / 새 3-1b2 / 3-1c). 새 두 장 사용자 승인 대기.
- 기존 장면·썸네일·라이브러리 이미지 총 68파일 SHA256 불변 확인. 6-1e 생성 없음. sources/SH-36_v1.4-preservation-check_v01.json 참조.
- 요청서대로 승인 이후 manifest·motion·review 지문·인계 패키지는 후속 작업. 이번에는 해당 파일·Notion 변경·커밋·푸시 없음.

## v1.4 새 2장 최종 승인·로컬 재인계 (2026-11-07 · Codex)

- 사용자 “이걸로 확정하자”로 2-1c2·3-1b2 승인 ②. manifest image·image_sha256·review_status=pass·approval_note 및 generation-log 승인 기록. 새 두 motion 시작 프레임을 실제 이미지로 보정. 이미지 바이트 추가 변경 없음.
- qa/image-review-v03.md에 직접 열람·인접 비교·재구성/소품 세부 한계 기록. HANDOFF의 생성 대기·옛 숏 안내와 업로드 정보의 대본 기준·삭제된 사직 사례·옛 썸네일 문구를 현행에 맞춤. 확정 대본·claims 원문은 변경하지 않음.
- v1.4 script/claims 변경 범위·근거표 로컬 대조로 기존 사료 판단 유지(새 원문 조사·독립 재검수 아님, C46 재열람 제한 유지). review.json 네 역할 지문 45bc9f538b90 갱신, handoff pass(오류·경고 0).
- 새 패키지: deliveries/SH-36_images-v01_45bc9f538b90/ — README·shots 20개, 각 PNG+motion 바이트 원본과 일치 확인. 기존 패키지는 삭제하지 않음. 기존 장면·썸네일·기준 이미지 68파일 SHA256 불변 재확인.
- Notion 변경·커밋·푸시 없음. 담당 해제, 로컬 재인계 완료. Notion 인계패키지 경로는 이번 변경 범위에서 제외되어 이전 값 유지.
- 2026-11-07 Claude Code: Codex 결과 확인(새 2장 직접 열람·1080×1920, --stage handoff pass, 테스트 통과, 패키지 shots 20개), Notion 인계패키지·이미지버전·다음작업을 deliveries/SH-36_images-v01_45bc9f538b90/ 기준으로 갱신. v1.3 패키지 fae7925b29b2는 사용자 지시 전까지 보존.
- 2026-11-07 인계 패키지 deliveries/SH-36_images-v01_fae7925b29b2/(v1.3 구성) 삭제. 사용자 지시: “이전 패키지들 정리해줘” · Claude Code. 현행 deliveries/SH-36_images-v01_45bc9f538b90/.
- 2026-11-07 Claude Code: 사용자 규칙 “앞으로 쇼츠하나 최대 길이는 8초야”(숏 하나의 영상 클립 최대 8초) → stage2_프롬프트·common_외부영상_지침·history-video-prompts 스킬 반영. SH-36에도 적용(사용자 선택): 1-1a·4-1a·4-1d·6-1c Target clip length를 8초로(1-1a는 내레이션 약 10초라 편집에서 끝 프레임 유지). 지문 갱신, --stage handoff pass, 패키지 deliveries/SH-36_images-v01_07d0033b1673/, Notion 인계패키지 갱신. 이전 패키지 45bc9f538b90은 사용자 지시 전까지 보존.
- 2026-11-07 인계 패키지 deliveries/SH-36_images-v01_45bc9f538b90/ 삭제. 사용자 지시: “이전 패키지들은 항상 제거해줘”(규칙으로 AGENTS·stage4·stage5 반영) · Claude Code. 현행 deliveries/SH-36_images-v01_07d0033b1673/.

## 게시·회수 (2026-11-08 · Claude Code)

- 사용자 “업로드 완료!” + URL https://youtube.com/shorts/OQt04UnZoAI. 제목은 YouTube oEmbed로 확인.
- 최종 대본: Notion 본문과 로컬 v1.4 내레이션이 같아 그대로 script-final.txt로 저장(소제목·머리말만 차이) → 재대조할 새 주장 없음, claims_rechecked true.
- completion-record 업로드완료, --stage final pass, 업로드 정보 v03(게시 줄·사용자 최종 고정 댓글), Notion 업로드완료·게시제목·업로드URL·완료일·다음작업 갱신.
- 같은 날 영상 작업 중 수정: 1-1d(고개 숙임 제거)·5-1a(사모 모양 고정) 영상화 프롬프트, 현행 패키지 07d0033b1673 해당 파일도 덮어씀(지문 불일치로 --stage handoff는 실패 상태, 재인계 계획 없음).
- 2026-11-08 인계 패키지 deliveries/SH-36_images-v01_07d0033b1673/ 삭제. 사용자 지시: deliveries 정리 중 SH-36 패키지 선택(업로드완료 편) · Claude Code.
