# SH-41 작업 인계

- 현재 작업자: 없음 (2026-11-11 대본 v1.6·6-2b 재검수·재인계·Notion 갱신 완료 · Claude Code)
- 기준 커밋: 4787c57 (3단계 시작 시점)
- 최근 작업 (2026-11-09 · Claude Code): Notion 행 생성(ID 41, 제작상태 대본 작업중) → new_episode.py, 기획초안_v01(경쟁작 포함), claims.json(S01~S08·C01~C19, 대본 연결 pending·C08·C15·C18·C19 unused), script-v1-draft.md, Notion 본문에 v1 초안 게시
- v1.1 (2026-11-09): 사용자 피드백 3건 반영(실록 아닌 당대 문헌임을 은연중 표시, 결말 보충 ‘실록에 없는 이야기’, ‘~요’체 → ‘~합니다’). C15 사용, C20·C21 추가. v1 초안은 history/
- v1.2 (2026-11-09): 사용자 “6-7 은 합해서 결말로 가고 6 내용을 좀 축약” → 6·7단락을 결말 한 단락(6 · 하늘에서)으로 합치고 선비의 시 부탁을 1줄로 축약, ‘선비들의 글 덕분에’ 삭제. 약 69초 추정. v1.1은 history/, Notion 본문 v1.2로 갱신
- v1.3 (2026-11-09): Notion 사용자 직접 수정(1단락 ‘주인공은 숙종과 그의 고양이, 금손이.’) 원문 반영, 댓글 “요 내용만 좀 자연스럽게” → 2단락 셋째 줄 ‘숙종이 굶주린 어미 고양이를 거둬 줬는데, 그 새끼가 바로 금손이였다고 전해집니다.’ v1.2는 history/
- v1.4 (2026-11-09): 사용자 “3-4 가 좀 더 자연스럽게 이어지게” → 3단락 끝 ‘왕과 금손이는, 늘 함께였습니다.’ 추가, 4단락 첫 줄 ‘그러던 어느 날 밤, 숙종이 위독해지자,’. v1.3은 history/
- 확정 (2026-11-09): 사용자 “이걸로 확정하자!” → v1.4 잠금(확정 직전 Notion에서 2단락 셋째 줄 두 줄 나눔 반영), script.md 확정본. 대본 학습 docs/production/대본_수정_학습.md SH-41 절, 사용자_대본_스타일 ‘곁가지’ 규칙에 SH-41 출처 추가. history/(v1-draft·v1.1~v1.3)는 c8c1de7에 커밋 뒤 삭제 완료
- 사료 검수 (2026-11-09 · Claude Code 독립 검수 에이전트): qa/history-review-v1.4.md 조건부 통과(수정필요 0, 주의 다수). claims 연결 18개 pass·unused 3개, C06·C07·C09·C11·C13·C14·C15 note 정정, review.json history pass(지문은 인계 때)
- 2단계 (2026-11-09 · Claude Code): 사용자 “금손이 기준 이미지를 만들거야” → 고양이 GEUMSON을 사용자 지정 예외로 이미지 참조. 기준 시트 v01(SUKJONG·GEUMSON 한 장, 새끼 인셋), 장면표 17숏(영상화 17, 정지 0, 예상 크레딧 17×18=306, 내레이션 합 약 76초), 숏별 image/motion v01, 글 참조 13개. library/eras/joseon-18c.md ‘숙종대 보충’ 추가. `--stage draft` pass(기준 미확정·이미지 미생성 경고만)
- 장면 구성 사용자 확인(2026-11-09 “요청서 작성하고 커밋하자”) → manifest scene_plan_approval
- v1.5 (2026-11-10 · Claude Code): 사용자 직접 축약본 반영(“sh-41 도 수정했는데 확인해줘” → “이미지 정리해줘 정리되면 코덱스 작업 들어갈거야”). 원문 그대로, 오타 2곳만 교정(‘기대고’→‘기다리고’, ‘금손이 입니다’→‘금손이입니다’). 어미 고양이 전언(C04)·추운 밤(C06) 삭제 → unused, ‘금손이는 숙종을 잘 따랐다고 합니다’ 추가(C05 요약), ‘왕을 따라 하늘로 갑니다’. script.md·script-v1.5.md, 약 370음절·약 70초 추정. 장면표 2-1b·3-2a 제외 → 15숏(예상 크레딧 15×18=270, 내레이션 합 약 69초), 해당 프롬프트 4개 삭제, 글 참조 REAR-GARDEN·MOTHER-CAT 삭제, 기준 시트 새끼 인셋 삭제, 바뀐 숏 6개 예상 길이 재계산. 다른 숏 이미지·영상화 프롬프트는 그대로. 사료 재검수는 하지 않음(삭제 2곳+전언형 1줄 추가, 작업자 확인만). script-v1.4.md는 학습 기록 뒤 정리 예정. Notion 본문 대본은 아직 v1.4
- 다음 작업: Claude에서 재검수(history 변경분·image·consistency·handoff) → 재인계(지문·패키지 재작성, 이전 패키지 cfe3ad42fcbd 삭제) → Notion 대본 v1.6·다음작업 갱신. 그때까지 현행 패키지는 v1.5 기준(외부 제작에 쓰지 말 것)
- 조사 메모: 원전은 한국고전종합DB에서 원문 직접 열람(OpenAPI 검색 + dir/node 페이지 curl). 두타초·동포집·연천집은 국역 없음 → claim 해석은 작업 번역. 실록 부재는 국역 키워드 검색 기준. 미확인: 열성어제 「埋死猫」 원문, 연천집 ‘靖惠公’이 누구인지(김시민과 다른 작자 귀속)
- Notion 갱신 담당: 다음 이정표 작업자 (2026-11-11 사용자 지시: Claude 후속 작업)

공통 절차: docs/협업과_Git.md

## 시작 경위 (2026-11-09)

- 이 세션에서 쇼츠 주제 후보를 던지다 사용자가 ‘숙종의 고양이 금손’을 골라 원전 조사 요청 → “고양이 집사 숙종·귀여움 중심, 기존보다 짧게” 방향 결정 → 단식·죽음 서사 포함, 결말은 ‘하늘에서 다시 만나 행복하겠죠’ 느낌(사용자 결정). 주제 후보 DB에는 등록하지 않음(사용자 지시)
- Notion 프로젝트 페이지: 413aeb6ca5a9813d844ae2818f1f8ba6 (manifest notion_page_id)
- 2단계 유의: 금손은 거의 모든 컷에 나오므로 고양이 기준 이미지 필요(AGENTS.md 기준 이미지는 인물 대상 → 사용자 지정 예외로 처리할지 2단계에서 확인). library/eras/joseon-18c.md는 18세기 후반 중심이라 숙종대(1720) 보충 필요

## Codex 요청 (2026-11-09 · 기준 커밋 d7e57b4 + 2단계 커밋 ‘feat(SH-41): 2단계…’)
1. 생성 순서: 기준 시트(prompts/SH-41_reference-sheet_v01.txt, SUKJONG·GEUMSON 한 장, v1.5에서 새끼 인셋 삭제) → 사용자 승인 ① → images/refs/SH-41_REF-CAST_v01.png 저장, manifest SUKJONG·GEUMSON path·sha256·status → 장면 15장(storyboard 순서: 1-1a ~ 6-2a, 2-1b·3-2a는 v1.5에서 제외). 썸네일은 만들지 않음(AGENTS.md)
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조만(SUKJONG·GEUMSON은 같은 기준 시트 한 장). 5-1b·6-1a·6-1b는 이미지 참조 없음. 나머지(PALACE-ROOM·SURA·COURT-LADY·PALACE-NIGHT·BINJEON·QUEEN-DOWAGER·SILK·MYEONGNEUNG·SCHOLAR·OLD-BOOK·HEAVEN-GARDEN)는 프롬프트 안 글 참조
3. 숏별 주의
   - 금손이: 모든 장면에서 같은 노란 고양이(크고 통통, 옅은 줄무늬, 크림색 턱·배, 호박색 눈). 실제 고양이 몸 구조(다리 넷·꼬리 하나), 호랑이·사자·만화풍 금지. 새끼·어미 고양이 장면 없음(성묘만)
   - 숙종: 대홍 곤룡포·금 오조룡 원보·익선관(작은 밀착 관, 뒤에 둥근 날개 둘, 챙 없음), 50대 후반 회색 섞인 수염. 후기 넓은 두리소매 금지
   - 1-1a: 고양이 선명, 왕 얼굴은 뒤에서 흐릿하게(영상에서 초점 이동). 3-1a: 왕은 상 너머 몸만, 얼굴 프레임 밖
   - 4-1a: 궁녀들은 멀리 흐릿하게, 방 안 인물 없음. 4-2a: 관(재궁)은 흰 가림막 뒤로 가림
   - 4-2b·5-1a: 금손이 죽음은 잠든 듯 평온하게만. 상처·처참한 표현 없음. 5-1a 대비는 흰 상복, 장식 없는 쪽머리, 34세
   - 5-1b: 명릉은 절제된 규모, 현존 서오릉 복제 금지. 길가의 아주 작은 새 무덤
   - 6-1a 선비: 흰 도포·망건·작은 탕건(실내), 갓·정자관 없음. 6-1a·6-1b 종이·책 글씨는 읽히지 않는 획만
   - 6-2a: 금빛 정원이되 후광·날개·발광 효과 없음
   - 관 보존: 왕이 나오는 숏은 얼굴·관을 가장자리에 붙이지 말 것
4. 사용자 확인 지점: 기준 시트 모아 보기(승인 ①) / 장면 15장 모아 보기(승인 ②). 썸네일은 사용자가 장면 이미지 중 고름
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정(인물 이름 대신 겉모습, 관 고정 문장·고양이 몸 구조 문장 유지), 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`

## 3단계 시작 (2026-11-10 · Codex)

- 사용자 “sh-41 이미지 작업 시작하자”에 따라 기준 시트부터 생성.
- library/refs/index.json 확인: 숙종·금손이 재사용 기준 없음. 기존 프롬프트 v01 사용, 새끼·어미 고양이 없음.
- 기준 이미지 승인 ① 전에는 장면 생성을 시작하지 않음.

- 기준 시트 v01 생성·로컬 저장 완료: `images/refs/SH-41_REF-CAST_v01.png` (1536×1024, 원본 보존). SUKJONG·GEUMSON 경로·해시 등록, status=pending.
- 생성 기록: `generation-log.md`. 사용자 승인 ① 대기. 장면 이미지 미생성.

- 사용자 승인 ① (2026-11-10): “응 이걸로 가자”. 기준 시트 v01 고정, SUKJONG·GEUMSON status=pass. 장면 15장 순서대로 생성 시작.

## 장면 생성·작업자 점검 (2026-11-10 · Codex)

- 승인 기준 시트로 15장 생성. 이미지 참조 없는 5-1b·6-1a·6-1b는 글 참조만 사용.
- 3-1a 목 부분 오류로 1회 자동 재생성, v02 선택. 실패본은 images/rejected/, 원본은 images/sources/. 나머지 14숏은 v01.
- 1080×1920 PNG 통일. 원본 941×1672 보존, 중앙 극소 비율 맞춤·리사이즈.
- manifest 경로·해시와 장면표 v02 경로 갱신, 실제 관 실루엣·내레이션 시간에 맞춰 영상화 프롬프트 보정.
- qa/image-review-v01.md 작업자 점검과 images/SH-41_scene-overview_v01.jpg 모아 보기 완료.
- draft 검사 pass. 사용자 승인 ② 대기, 숏·image·consistency는 pending. 라이브러리 승격 여부 미정. 인계 패키지·Notion 인계완료 처리 전.

## 승인·인계 (2026-11-10 · Codex)

- 사용자 “확정할게 이걸로”로 장면 15장 승인 ②. 이미지·일관성 및 숏 검수 pass. 기준 라이브러리 승격 없음(재사용 계획 지정 없음, 편 전용 보존).
- 사료 v1.5 변경분을 기존 인용·claim과 대조해 qa/history-review-v1.5-delta.md pass, 기존 독립 검수 한계 유지.
- history-script-lessons로 대본_수정_학습.md에 v1.4→v1.5 기록 후 Git 원본과 일치하는 script-v1.4.md 삭제. 현행 script.md·script-v1.5.md 보존. 3-1a v01의 옛 프롬프트 2개도 정리, 실패 이미지·생성 원본 유지.
- publish/youtube-upload_v01.md 작성, HANDOFF 미확인 범위·실제 영상화 주의 정리. qa/handoff-review-v01.md 담당자 점검 완료.
- 네 검수 역할 지문: `cfe3ad42fcbd9a49c150a86b7d628f3a194a704b29e42f0db3a15869b9949eed`. handoff 검사 pass(오류·경고 0).
- 현행 인계 패키지: `/Users/hyung-rae/Documents/ChatGPT/history-shorts/deliveries/SH-41_handoff-01_cfe3ad42fcbd`. README + 15개 순서 폴더의 이미지·모션 30파일, 합계 31파일. 복사된 30파일의 원본 동일성·순서·개수 확인 완료.
- 이전 패키지 정리: 없음(첫 생성).
- Notion 인계완료·인계패키지·인계일·다음작업·대본버전·이미지버전·주제 갱신 완료. 본문 대본을 사용자 확정 v1.5로 동기화(임의 윤문 없음). 응답 경고 없음. 커밋·푸시하지 않음.

- 최종 정리: 장면표의 줄바꿈만 기존 LF로 통일(내용 불변) 후 지문 재기록·handoff 재검사 pass, 패키지 재생성·30쌍 구성 파일 동일성 확인. 이전 `SH-41_handoff-01_bfa04bf97464` 폴더 즉시 삭제. 현행은 `SH-41_handoff-01_cfe3ad42fcbd`. git diff --check 통과.

## 대본 v1.6·마지막 장면 추가 (2026-11-11 · Claude Code)

- 사용자 “sh-41 마지막 결말 부분에서 … 1~2줄로 더 추가해서 금손이랑 숙종에 감동적인 무드를 더 증폭하고 싶어” → 작업자 결말 추가안 제시 → 사용자 전체 수정본 “전체 대본은 이렇게 수정하려고” → “이대로가고, 이미지는 마지막 장면만 추가하자 두팔 벌려 금손이를 기다리는 숙종이랑 뛰어가는 금손이 뒷모습”.
- 대본 v1.6 원문 그대로 반영(붙여넣기 첫 줄 ‘필재’만 제외): script.md·script-v1.6.md(근거표), 약 345음절·약 65초 추정. 선비 시 줄 삭제, 결말 ‘평생 왕만 기다린 금손이, / 하늘에선 집사가 먼저 기다리고 있었겠죠?’. 덧붙이는 줄 없음.
- 추가 수정(사용자 “그냥 숙종이 금손이를 엄청 아꼈다 좋아했다 이런걸로”): 3단락 ‘왕은 그런 금손이를 손수 쓰다듬어 줬다고 합니다.’ → ‘왕도 그런 금손이를 무척 아꼈다고 합니다.’(작업자 문안, C07). 3-2b 이미지·프롬프트 그대로, 길이 6.4→5.9초
- 장면표·manifest: 6-1a(선비) 제외, 6-2를 6-2a ‘평생 왕만 기다린 금손이,’(2.4초)·6-2b ‘하늘에선 집사가…’(3.4초)로 나눔 → 15숏 유지(예상 크레딧 15×18=270, 내레이션 합 약 65초). 4-2a·4-2b 길이 3.6초. 글 참조 SCHOLAR 삭제, 6-1a 프롬프트 2개 삭제(이미지 images/SH-41_6-1a_v01.png는 로컬 보존). workflow_stage=draft, 6-2b review_status=pending.
- 6-2a·4-2a·4-2b 영상화 프롬프트는 내레이션 길이 문구만 갱신(이미지 프롬프트 불변). claims C15(선비 부탁 부분 미사용)·C16(결말 문구) note 갱신. 사료 재검수는 하지 않음(삭제·어순 수정만, 새 사실 없음 — 재인계 때 변경분 확인 기록 필요).
- 대본 학습: docs/production/대본_수정_학습.md SH-41 절에 v1.6 3행·배운 점 1줄, 사용자_대본_스타일 ‘곁가지’ 출처 보충. script-v1.5.md 삭제(원본 Git 10d75f5).
- HANDOFF.md·publish/youtube-upload_v01.md(‘기준 대본 script-v1.5.md’ 문구)·review.json은 재인계 때 갱신. Notion 미갱신.

## Codex 요청 (2026-11-11 · 6-2b 한 장)

1. 생성: prompts/SH-41_6-2b_v01_image.txt 한 장만. 첨부는 승인 기준 시트 images/refs/SH-41_REF-CAST_v01.png(SUKJONG·GEUMSON), 연속성 확인용으로 images/SH-41_6-2a_v01.png(같은 정원) 참고. 다른 숏 재생성 없음, 썸네일 없음.
2. 장면: 같은 금빛 정원 돌길 끝에 선 숙종이 두 팔을 활짝 벌려 기다리고(얼굴 보이게, 웃음), 금손이는 낮은 카메라 바로 앞에서 뒷모습으로 왕을 향해 달려가는 중(앞발 뻗은 질주, 꼬리 위). 6-2a(앉아서 한 손 내민 왕·걸어가는 고양이)와 구별되게 ‘서서 두 팔 벌림·달림’.
3. 주의: 손가락 다섯·팔 둘, 고양이 다리 넷·꼬리 하나, 익선관 형태 유지, 후광·날개·발광 금지, 상단 22~33% 비움, 얼굴·관·고양이를 가장자리에서 떼기. 1080×1920(원본 보존 후 맞춤).
4. 사용자 확인: 생성본 확인(승인). 실패 시 images/rejected/, 원본 images/sources/.
5. 끝난 뒤: generation-log, manifest 6-2b image·image_sha256, storyboard image 열, 실제 이미지에 맞춘 6-2b 영상화 프롬프트 보정, qa/image-review 6-2b 점검, 모아 보기 갱신, `--stage draft` 검사.

## 6-2b 추가 이미지 생성 (2026-11-11 · Codex)

- 사용자 “sh-41 마지막 결말 이미지 하나 추가 작업이 있어 확인하고 이미지 만들어줄래?”에 따라 요청서·현행 대본·기준 시트·6-2a를 확인했다. 기준 커밋 10d75f5.
- 6-2b 한 장만 내장 image_gen으로 생성. 왕은 서서 두 팔을 벌리고 고양이는 뒷모습으로 달려감. 같은 정원·빛·얼굴·복식 유지.
- 원본 images/sources/SH-41_6-2b_v01_original.png(941×1672), 최종 images/SH-41_6-2b_v01.png(1080×1920). manifest 경로·해시와 장면표 image 열 등록.
- qa/image-review-v02.md 작업자 점검 완료, 모아 보기 images/SH-41_scene-overview_v02.jpg로 현행 순서 반영. 영상화 프롬프트는 실제 자세와 대응해 그대로 유지.
- 새 이미지 사용자 승인 대기. 6-2b review_status=pending. 기존 4역할 pass는 v1.5 기록으로 previous_review에 보존하고 현행은 pending으로 초기화(생략 아님).
- HANDOFF에 재작업 안내 추가. 기존 패키지는 재생성 때까지 보존, 재인계·Notion 갱신 전. 커밋·푸시하지 않음.

## Codex → 후속 작업 인계 (2026-11-11)

- 사용자 “이 이미지로 할게 ! 나머진 클로드에서 작업할게”로 6-2b v01 승인. manifest 개별 숏 pass·승인 문구, qa/image-review-v02.md, generation-log 기록 완료. 이미지 SHA256 대조 완료.
- 확정 이미지: images/SH-41_6-2b_v01.png (1080×1920). 원본 images/sources/SH-41_6-2b_v01_original.png, 현행 모아 보기 images/SH-41_scene-overview_v02.jpg.
- Codex 작업 종료·담당 해제. Claude에서 v1.6 변경분 사료 확인, 전체 image·consistency·handoff 역할 검수 및 지문 기록, HANDOFF·업로드 정보 v1.6 반영, 패키지 재생성·이전 cfe3ad42fcbd 삭제 기록, Notion 동기화를 이어간다. 현재 네 역할은 pending이며 이전 v1.5 pass는 previous_review에 보존. 사용자 승인 생략(waived) 아님.
- 기존 cfe3ad42fcbd 패키지는 아직 v1.5용, 새 패키지를 만든 후 제거. 이번에는 패키지·Notion을 갱신하지 않음.
- 변경 기록: manifest.json·qa/image-review-v02.md·qa/review.json·HANDOFF.md·generation-log.md·WORK_STATE.md. 기존 다른 작업자의 대본·문서 변경은 유지. 커밋·푸시하지 않음.

## 재검수·재인계 (2026-11-11 · Claude Code)

- Codex 6-2b 생성·사용자 승인 확인. 6-2b 원본 크기·모아 보기 v02 직접 열람(qa/image-review-v02.md에 Claude Code 확인 절 추가).
- 사료 v1.6 변경분: qa/history-review-v1.6-delta.md pass(기존 인용·claim 대조, 새 원전 열람 없음). 인계 점검: qa/handoff-review-v02.md. HANDOFF.md v1.6 반영, 업로드 정보 v01은 기준 대본 표기만 v1.6으로(제목·설명 불변). manifest workflow_stage=handoff.
- 네 검수 역할 지문: `98b5885c7c52f1c504a8cfae9e3638ba7e151c5667da5021396abc16b842feec`(이전 v1.5 pass는 previous_review 보존). handoff 검사 pass(오류·경고 0).
- 현행 인계 패키지: `/Users/hyung-rae/Documents/ChatGPT/history-shorts/deliveries/SH-41_handoff-01_98b5885c7c52`. README + 15개 순서 폴더 이미지·모션 30파일, 합계 31파일. 30파일 원본 SHA256 동일성 확인.
- 이전 패키지 삭제: SH-41_handoff-01_cfe3ad42fcbd.
- Notion: 인계일 2026-11-11, 인계패키지·대본버전·이미지버전·다음작업·주제 갱신, 본문 대본 v1.6 동기화. 응답 경고 없음. 커밋·푸시하지 않음.

## 6-2b 영상화 프롬프트 수정 (2026-11-11 · Claude Code)

- 사용자 지시 “숙종이 쓰고 있는 왕관은 안 변하게끔 수정”(6-2b 영상에서 관이 변함) → 6-2b 영상화 프롬프트를 stage2 관·모자 보존 규칙대로 수정: 푸시인 → 카메라 고정, 왕의 숙임·팔 동작 제거(미소·눈 깜박임만), 관 이름 대신 모양 고정·챙 없음, 포옹 언급 삭제. 이미지·장면표·대본 불변.
- review.json 네 역할 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-41_handoff-01_8fb26cd831cf/로 교체, 이전 패키지 98b5885c7c52 삭제(재패키징 규칙). Notion 인계패키지 미갱신, 커밋하지 않음.
- 2026-11-11 Claude Code: 사용자 지시 “모자는 유지했는데 나머지 부분이 너무 부자연스럽다, 움직임은 이전 영상처럼, 모자만 고쳐졌으면” → 6-2b 영상화 프롬프트의 동작·카메라·포옹 직전 끝맺음을 원래 문구로 되돌리고 관 문장만 모양 고정 문구로 교체. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-41_handoff-01_8e82e6fbf35a/로 교체, 이전 패키지 8fb26cd831cf 삭제. Notion 인계패키지 미갱신, 커밋하지 않음.
- 2026-11-11 Claude Code: 사용자 확인 “이게 그나마 제일 난것 같아!”로 현행 6-2b 영상화 프롬프트 유지. Notion 인계패키지·다음작업·본문 인계 폴더를 8e82e6fbf35a로 갱신(응답 경고 없음).
