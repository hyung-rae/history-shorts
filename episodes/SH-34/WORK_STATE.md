# SH-34 작업 상태 · 의자왕 이미지 재제작

- 현재 작업자: 없음 · 인계완료(2026-11-05, Claude Code) · 다음: 사용자 외부 영상 제작 → 최종 내레이션 회수(stage5)
- 현재 공정: images-v01 인계 · 장면 17장·기준 4종·썸네일 v02 사용자 최종 승인, 패키지 deliveries/SH-34_images-v01_44cf24d71310/(로컬 폴더)
- 원본 편: SH-2(업로드완료, 종료 기록 보존·수정 금지). 이 편은 이미지와 썸네일만 다시 만든다(사용자 결정 2026-11-05).
- 대본: script-final.txt = 업로드 최종본(자막 OCR 표본을 v5와 대조해 오탈자만 정리). 문구는 고치지 않는다. 22행은 사용자 확인으로 “효심으로 이름을 알렸고”(2026-11-05).
- 시각 고증: library/eras/baekje-7c.md(2026-11-05 첫 정리). 원문 직접 열람은 일부뿐이라 [2차]·[재구성] 비중이 크다.
- 검수 생략: 사용자 “고증은 일단 패스”(2026-11-05) → qa/review.json history=waived, claims C1~C6 waived. 추가 사료·고증 조사 없이 진행. 이미지·일관성·인계 검수는 그대로 남아 있다.
- 장면 구성: SH-33처럼 내레이션 한 덩어리당 한 장. 시간은 업로드본 자막 시각 기준(합계 약 104초).
- 자동 검사: qa/draft-validation-v01.json(draft pass, 이미지 미생성 경고만). 초안 구조 통과이며 승인 아님.
- Notion: 페이지 생성(SH-34). 제작상태 ‘시각 기준’.

공통 절차: docs/협업과_Git.md.

## Codex 요청: 기준 이미지 → 장면 17장 → 썸네일 (2026-11-05 작성)

1. 기준 이미지 4종: prompts/SH-34_reference-sheet_v01.txt
   - 생성 순서는 UJ-MID → UJ-OLD(UJ-MID를 첨부해 같은 골격으로 노화) → CROWN → PALACE-SABI.
   - 모아 보기 한 장으로 사용자 승인을 받는다. 승인되면 images/refs/에 저장하고 manifest reference_assets의 path·sha256·status를 채운다.
   - 관은 ‘검은 라관 + 작은 금꽃’이다. 큰 금관, 신라식 출자형 관, 무령왕릉 관식 복제가 나오면 실패로 본다.
2. 장면 17장: prompts/SH-34_<숏ID>_v01_image.txt를 storyboard.csv 순서대로 생성한다. 승인된 기준을 첨부한다.
   - 의자왕의 관 상태: 2-1a는 즉위 전이라 금꽃 없는 검은 관모, 2-1b는 관을 쓰지 않고 받침대 위에 둔다, 4-1b·4-1c는 관 없음, 나머지는 CROWN.
   - 궁녀는 소수만, 군중 금지. 낙화암 투신 장면 금지(1-1b는 사람 없는 부소산 절벽).
   - 4-1b·4-1c는 피·폭력 없이 그린다.
   - 실제 생성 결과에 맞춰 영상화 프롬프트(_motion.txt)를 고친다. SH-33의 images/sources/·generation-log.json 방식을 따른다.
3. 썸네일 1장: images/SH-34_thumbnail_v01_prompt.txt (docs/production/03 ‘썸네일’)
   - 문구는 SH-2와 같게 “의자왕” / “삼천 궁녀가” / “전부일까?”로 하되, 생성 전에 사용자에게 확인받는다.
   - 업로드된 SH-2 썸네일의 금관·자주 복식은 이번 고증과 다르다. 이번에는 검은 라관 + 금꽃으로 만든다.
4. 마무리
   - images/SH-34_scene-overview_v01.jpg를 장면표 순서로 만든다.
   - `python3 scripts/quality_gate.py validate episodes/SH-34/manifest.json --stage draft`를 통과시킨다.
   - 결과는 이 파일과 HANDOFF.md에 기록하고, 사용자 장면 검토를 요청한다.

## Codex 기준 이미지 생성 결과 (2026-11-05)

- 내장 image_gen 사용. UJ-MID v01·v02, CROWN v01, PALACE-SABI v01을 images/refs/에 원본 크기로 보존. 프롬프트 전문은 각 _prompt.txt, 경로·크기·해시는 generation-log.json.
- 검토용 모아 보기: images/SH-34_reference-overview_v01.jpg. 기준 원본에는 확대·크롭 없음.
- 실제 확인: UJ-MID v01의 뒤로 솟은 관모를 v02에서 제거. 얼굴·자주색 복식은 유지. 금꽃 세부는 인물·소품 사이 완전 일치하지 않으므로 승인 판단 대상. 고증 검수는 기존 사용자 waived 유지.
- manifest의 생성 3종에 path·sha256을 기록했으며 approval_status=pending. 사용자 승인 전 장면 생성 안 함.
- UJ-OLD는 UJ-MID 승인 후 동일 얼굴로 파생. 장면 17장·썸네일 미생성. 썸네일 문구 확인도 남음.
- Notion은 이정표 전이라 수정하지 않음. SH-2 수정 없음.

## 사용자 기준 승인 (2026-11-05)

- “기준 확인했어 통과”: UJ-MID v02·CROWN v01·PALACE-SABI v01 승인.
- 썸네일: “기존 문구 사용” → 의자왕 / 삼천 궁녀가 / 전부일까? 확정.
- 다음: 승인된 UJ-MID에서 UJ-OLD를 파생한 후 장면 제작.

## Codex 장면 생성·검토 결과 (2026-11-05)

- 기준 사용자 승인 3종에 이어 UJ-OLD v01을 UJ-MID·CROWN 참조로 생성. 얼굴 골격·복식·자연 노화 실제 열람 확인. UJ-OLD의 사용자 승인은 별도 대기.
- 장면 17장 모두 생성·선택. 2-1a는 관모 금장식을 제거한 v02, 나머지는 v01. 썸네일은 문구 위치를 수정한 v02 선택.
- 선택본 1080×1920. 생성 원본은 941×1672이며 images/sources/에 보존. 약 14.8% 리샘플 및 좌우 합계 1px 미만 중심 맞춤. 기준 이미지는 원본 크기 유지.
- 모아 보기: images/SH-34_scene-overview_v01.jpg. 썸네일: images/SH-34_thumbnail_v02_1080x1920.jpg.
- 프롬프트 실제 본문·영상화 작은 동작/카메라·장면표/manifest 경로와 해시 동기화. 실제 결과와 어긋난 그릇 전달·없는 깃발·장막 통과 동작을 정리.
- qa/image-review-v01.md 실제 시각 검토, qa/image-snapshot-v01.json 선택본 해시·관찰 기록. qa/review.json image·consistency=pass(Codex), history=waived(기존 사용자 결정), handoff=pending. 사용자 최종 승인과 구분.
- qa/draft-validation-images-v01.json: draft pass, 이미지·참조 누락 경고 없음. 최종 승인/인계 통과라는 뜻은 아님.
- Notion SH-34 제작상태 ‘이미지 검수’, 이미지버전·다음작업 갱신. 기존 상태·역할·영상 속성 보존.
- 남은 작업: 사용자 장면/노년형/썸네일 검토 → 수정 여부 확정 → publish/ 업로드 정보·인계 패키지와 https 위치·인계 역할 검수. 고증 추가 조사 없음, 금꽃 미세 문양 차이는 인계 안내에 기록.

## 2026-11-05 · 인계완료 (Claude Code)

- 사용자 최종 승인 “승인함”: 장면 17장·UJ-OLD·썸네일 v02 → qa/user-final-approval-v01.json, manifest UJ-OLD approved, review.json image·consistency reviewer ‘Codex 점검 + 사용자 승인’.
- 업로드 정보 publish/youtube-upload_v01.md(SH-2 문안 재사용, 썸네일 경로만 변경).
- 지문 31abb3fa… 로 네 역할 갱신, handoff 담당자 점검 pass, --stage handoff pass.
- 패키지 deliveries/SH-34_images-v01_31abb3fa27c3/ + .zip(README + shots/ 17폴더만. 같은 날 패키지 축소 규칙으로 재생성, 지문 동일). Notion 제작상태 인계완료·인계패키지·인계일 기록.

## 2026-11-05 폴더 정리 후 지문 갱신 (Claude Code)

- 저장소 폴더 정리로 지문 대상 파일의 경로 문자열만 바뀌어 지문이 31abb3fa27c3 → 44cf24d71310로 바뀜. 내레이션·claims·이미지·프롬프트는 그대로(git diff 확인). 사용자 결정 “고치고 재검수·재패키징”.
- qa/review.json 네 역할의 지문을 갱신하고 근거를 덧붙임. 검수 판단은 다시 하지 않음.
- `--stage handoff` pass. 새 패키지 deliveries/SH-34_images-v01_44cf24d71310/. 이전 패키지 deliveries/SH-34_images-v01_31abb3fa27c3와 shots·README 내용이 같음(diff 확인). 아직 외부에 넘긴 패키지가 없어 이전 패키지와 모든 zip은 사용자 결정으로 삭제. 앞으로 zip은 사용자가 직접 만든다.
- Notion 인계패키지 속성을 새 패키지 폴더 경로로 갱신함(2026-11-05, Claude Code). 4단계 가이드 페이지의 zip 안내도 폴더로 고침.

## 게시·업로드완료 (2026-11-07 · Claude Code)

- 사용자: “의자왕은 재제작 한거임”. 재제작본을 새 영상으로 업로드: https://youtube.com/shorts/NgFRprY6tLc (oEmbed 제목 일치). SH-2 원본 영상과 별도.
- 최종 대본은 인계 대본(script-final.txt = SH-2 업로드 최종본)과 같다고 보고 script-upload-final.txt로 복사해 회수(변경 0줄). 영상 낭독을 직접 대조하지는 않음.
- 사료 claims C1~C6은 2026-11-05 사용자 결정으로 waived. final 검사가 waived를 막아 사용자 결정(“waived 허용”)으로 quality_gate final 규칙을 handoff와 같게 고침(history 역할 waived일 때만 항목 waived 인정). `--stage final` pass. 미확인 범위: 사료 검수 생략.
- Notion: 제작상태=업로드완료, 게시제목·업로드URL·완료일(2026-11-07)·다음작업 갱신. 커밋 안 함.
- 2026-11-07 인계 패키지 deliveries/SH-34_images-v01_44cf24d71310/ 삭제. 사용자 지시: “다시 작업하는 편들 deliveries 패키징한거 다 삭제해주고 (이미 완료된 두편도 제거해줘)” · Claude Code.
- 2026-11-07 Claude Code: 사용자 지시 “썸네일 … 최종버전 하나만 남겨줘”로 현행보다 옛 썸네일 버전 파일 삭제(현행 버전은 유지). 
