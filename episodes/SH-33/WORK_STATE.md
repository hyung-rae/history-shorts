# SH-33 작업 상태

- 현재 작업자: Codex · 2026-11-07 5-2c 제외 및 나머지 18장 사용자 승인 반영 완료
- 현재 공정: draft · 대본 v1.3, 현행 18숏 이미지 사용자 승인. 별도 검수·재인계 전
- 대본: v1.3(2026-11-05 Notion 댓글 반영, 사용자 문구 확인 대기). v1.2 원본 history/script-v1.2.md. 실제 영상 제작·편집·음성은 실행하지 않음
- 기준 이미지: 9종 사용자 승인(“이 기준대로 진행해줘 !”). 나머지 13종은 2026-11-04 규칙 변경(docs/production/02)으로 글 참조(kind: text)로 전환 — 장면 이미지를 기준 이미지로 역등록하지 않음. 라이브러리 승격은 이미지 검수 통과 후
- 선택본: images/SH-33_<숏ID>_v01.png, 1080×1920. 생성 원본·탈락 시도·정확한 프롬프트는 images/sources/ 및 images/generation-log.json
- 수정: 2-1b 꽃신 장식을 수수한 신 조각으로 교정. 실제 이미지에 맞춰 영상화 프롬프트 조정
- 검토: qa/image-review-v01.md. 생성자 육안 검토 및 사용자 장면 14장 검수 통과. 나머지 역할은 qa/review.json 참조
- 다음 작업: 별도 image-qa·handoff 재검수·재인계
- Notion: 2026-11-05 Codex가 제작상태=이미지 검수, 이미지목표수=14, 이미지버전=v02(draft-04), 다음작업 갱신 및 생성 도구 차단사유 해제. 대본·기존 상태/역할/영상 속성은 보존.
- 자동 검사: qa/draft-validation-v01.json 참조. 초안 구조 통과와 최종 인계 승인은 별개

공통 절차: docs/협업과_Git.md. 편별 텍스트는 Git 추적, 편별 생성 이미지는 Git 제외·로컬 보존.

## 2026-11-04 일시 중지

- 사유: 외부 영상 툴 한도 소진으로 작업 중단(사용자).
- 공용 규칙 변경 커밋 4fff860(브랜치 chore/image-stage-cost-rules): 글 참조·라이브러리·검수 생략(waived).
- SH-33: 1회용 참조 13종 글 참조 전환, consistency waived(지문 미기입). 남은 것: 이미지 검수(또는 사용자 생략) → 지문 갱신 → --stage handoff → 인계 패키지 → Notion 동기화(현재 Notion은 ‘시각 기준’으로 뒤처짐).

## 2026-11-05 대본 v1.3 (Notion 댓글 반영)

- 댓글(11-04): 영응대군은 송씨 재결합만, 세종이 문제없는 며느리도 내쫓은 듯 의문을 남기는 뉘앙스.
- 반영: 5-1 컷(5-1a 총애·혼례 물품, 5-1b 임종) 삭제. 5-2 내레이션 “그런 영응대군이”→“영응대군이”, 끝 문장 “병을 이유로 내보냈던 바로 그 며느리, 송씨였습니다.” claim C19·C20·C23.
- 이미지·프롬프트 신규 생성 없음. 5-1a·5-1b 이미지·프롬프트 파일은 보존만 하고 manifest·storyboard에서 제외. 13숏, 약 95초(가안).
- 백업: history/script-v1.2.md, history/storyboard.v1.2.csv, history/manifest.draft-02.json. draft 검사 통과.
- 남은 것: 사용자 문구 확인 → 변경 문장 사료 확인(가벼운 확인) → 이미지 검수 이후 기존 순서대로.
- 추가(사용자 요청): 5-2 끝에 “그렇다면 송씨는, 왜 쫓겨나야 했을까요? / 아버지가 갈라놓은 두 사람. / 그 마음까지는, 갈라놓지 못했던 거죠.” 3줄. 새 이미지 없이 5-2a 한 장이 약 14초를 받음(영상화 프롬프트 길이 문구만 수정). 합계 약 100초.

## Codex 요청: 이미지 추가·삭제 재확인 (2026-11-05 작성, 대본 v1.3 기준)

목표: 대본 v1.3(script.md)과 storyboard.csv 13숏이 실제 이미지와 맞는지 PNG를 직접 열어 확인하고, 추가·삭제가 필요한지 판단한다. 판단 결과는 사용자에게 먼저 보고하고, 승인받은 뒤에 생성한다. 대본 문구는 사용자 확인 대기 중이므로 고치지 않는다(필요하면 제안만 한다).

1. 삭제 확인: 5-1a(세종·어린 영응대군·혼례 물품), 5-1b(동별궁 임종)
   - manifest·storyboard에서는 이미 빠져 있다. 파일(images/, prompts/, sources/, generation-log)은 지우지 않고 보존한다.
   - 남은 13장 중 대본에서 빠진 내용(총애·혼례·임종)을 보여 주는 장면이 더 있는지 확인한다.
   - 글 참조 SEJONG-OLD(5-1b 파생)와 PROP-GIFT(5-1a 파생)는 지금 쓰는 숏이 없다. 기록으로 남겨 두고 삭제하지 않는다.
2. 유지 확인
   - 4-1a(송씨가 대문을 나섬): “둘 다 병을 이유로 내보내졌습니다” 그리고 이어지는 송씨 의문과 맞는지 본다.
   - 5-2a(밤, 쪽문을 사이에 둔 영응대군과 송씨): 재회와 “그 마음까지는 갈라놓지 못했던 거죠”를 함께 담을 수 있는지, 임종이나 총애 장면이 남아 있지 않은지 본다.
3. 추가 판단: 5-2 내레이션 6줄(약 14초, 가안)을 5-2a 한 장이 맡고 있다.
   - 한 장으로 충분하면 그대로 둔다. 영상화 프롬프트에 “짧으면 마지막 상태를 편집에서 유지”라는 안내를 이미 넣었다.
   - 나눌 경우: 5-2a = 앞 3줄(재회), 5-2b = 뒤 3줄(“그렇다면 송씨는…” ~ “…갈라놓지 못했던 거죠”). 5-2b는 기존 기준 SONG·YEONGEUNG만 쓰고 새 기준 이미지를 만들지 않는다. 장면에 1453년 복봉, 두 딸, 정씨 축출을 직접 그리지 않는다(사용자가 생략을 요청했다). 둘이 몰래 만난 시점은 기록에 없으니 세종 생전 장면으로 그리지 않는다.
   - 추가하면 prompts/SH-33_5-2b_v01_image.txt·_motion.txt, manifest cut 5-2 shots, storyboard 행, generation-log를 같이 갱신한다. 5-2a 영상화 프롬프트의 길이(14초) 문구도 되돌린다.
4. 마무리: images/SH-33_scene-overview_v01.jpg는 v1.2 기준 15장이므로 v1.3 장면 순서로 다시 만든다. `python3 scripts/quality_gate.py validate episodes/SH-33/manifest.json --stage draft`를 통과시키고, 결과를 이 파일과 HANDOFF.md에 적는다.

## Codex 이미지 영향 검토 결과 (2026-11-05)

- 현재 13장 유지. 5-1a·5-1b는 이미 제외되어 있고 원본·프롬프트는 보존됨. 나머지 장면에 선물·총애·임종 요소가 추가로 남아 있지 않음.
- 4-1a·5-2a 원본을 직접 확인. 송씨 출궁·재회 표현은 v1.3에도 사용 가능.
- 약 14초 가안의 5-2a를 앞 3문장/뒤 3문장으로 나누는 5-2b 한 장 추가 권장(약 7+7초 가안). 필수 누락은 아니며 현재는 미생성·미반영. 대본 문구는 고치지 않음.
- 전체 보기 v02(13장) 신규 작성, v01(15장) 보존. HANDOFF의 글 참조·전체 보기 안내와 이 파일의 Git 정책 잔여 문구 정정.
- 상세 판단: qa/script-v1.3-image-impact.md. 파일·해시·규격·이미지/모션 대응 13세트 확인: qa/script-v1.3-image-mapping.json. draft 결과: qa/draft-validation-v1.3-image-check.json.
- 기존 consistency waived 및 다른 역할 pending 유지. 이번에는 변경 영향만 검토했고 전수 정밀 검수·새 이미지 생성·Notion 갱신은 하지 않음.
5. 썸네일 1장(새 규칙, docs/production/03 ‘썸네일’): 기준 SEJONG을 첨부하고 장면과 같은 화풍으로 만든다. 문구는 아래 안을 쓰되, 생성 전에 사용자에게 확정을 받는다.
   - 인물명 라벨: “세종”
   - 헤드라인 안(대본 훅 C26 기반 질문형): 1줄 “며느리 넷을” / 2줄 “내보낸 성군?”
   - 파일: images/SH-33_thumbnail_v01_prompt.txt · _source.png · _1080x1920.jpg · _asset.json

## 2026-11-05 · 추가 제작 반영 완료 (draft-04)

사용자 “작업해줘”로 5-2b 1장 추가 실행. 현행 장면 14장. 5-2a는 재회 앞 3문장, 5-2b는 “그렇다면 송씨는…” 뒤 3문장으로 나눴다. 각각 7초, 전체 100초 가안이며 낭독 실측 전이다. 대본 문구 변경 없음. 5-2a 모션의 14초 안내를 7초로 수정하고, 5-2b는 고정 카메라에서 송씨 표정만 살짝 누그러지는 모션을 작성했다.

추가 선택본: images/SH-33_5-2b_v01.png(1080×1920). 원본: images/sources/SH-33_5-2b_v01_native.png(941×1672). built-in image_gen 1회, 기존 SONG·YEONGEUNG 및 5-2a 참조. 새 기준 이미지 없음. 프롬프트 전문: prompts/SH-33_5-2b_v01_image.txt 및 _motion.txt. 생성 로그에는 경로·해시 기록.

history/manifest.draft-03.json·history/storyboard.v1.3-13shots.csv·기존 모션 원문을 보존했다. 5-1a·5-1b 제외 유지, 원본 삭제 없음. 전체 보기 images/SH-33_scene-overview_v03.jpg는 현행 14장이고 이전 v01·v02도 보존했다. 위 13장·미승인·미생성 제안은 추가 제작 전 이력이다.

추가 장면과 전체 보기를 직접 열었다. 근거: qa/image-review-5-2b-v01.json. 생성자 자체 검토이며 image/history/handoff 전체 검수는 pending이다. 기존 15장 일관성 검수 생략을 새 5-2b에 자동 확대하지 않았다. 썸네일은 별도 문구 확인·제작 대기이며 이번 단일 장면 추가 승인 범위에 포함하지 않았다. 정식 인계완료가 아니다. 초안 구조 검사: qa/draft-validation-v1.3-14shots.json.

## 2026-11-05 · 사용자 이미지 검수 통과

사용자 “검수 통과 확인했어”에 따라 draft-04 현행 14장 이미지 검수 통과를 기록했다. 개별 장면 review_status=pass, qa/review.json의 image=pass. 승인 대상 파일·해시·범위는 qa/user-image-approval-v02.json에 고정했다. 위 사용자 검토 대기·image pending은 이전 이력이다. 대본/사료·일관성 별도 역할·썸네일·인계 검수의 추가 완료로 확대하지 않으며, 정식 인계완료는 아니다.

## 2026-11-05 · 인계 준비 결정 (Claude Code 기록)

- 대본 v1.3 사용자 확정. 사료 검수(history) 사용자 결정으로 waived(qa/review.json). v1.3 변경 문장은 재검수하지 않음.
- 업로드 정보 publish/youtube-upload_v01.md 작성(썸네일 경로는 생성 후 채움).
- 썸네일 문구 사용자 확정: 라벨 “세종” / 1줄 “며느리 넷을” / 2줄 “내보낸 성군?”.
- 인계는 썸네일 생성 뒤 진행(사용자 결정). 남은 점: consistency waived(2026-11-04)는 15장 세트 기준이라 현행 14장(5-2b 포함) 범위를 handoff 전 사용자에게 확인.

## Codex 요청: 썸네일 (2026-11-05 작성)

1. 기준 SEJONG(images/refs/)을 첨부하고 docs/production/stage2_프롬프트.md ‘썸네일’ 규칙(구도·문구 위치·색·금지 요소)으로 1장 생성한다.
2. 문구는 위 확정본 그대로. 철자를 직접 읽어 확인한다.
3. 파일: images/SH-33_thumbnail_v01_prompt.txt · _source.png · _1080x1920.jpg · _asset.json(문구·참조·크기·해시·검수 메모, 고증 승인과 별개임을 명시).
4. 사용자 확인을 받은 뒤 publish/youtube-upload_v01.md의 썸네일 경로를 채우고 이 파일에 결과를 적는다.

## 2026-11-05 · 썸네일 제작·사용자 승인 (Codex)

- 사용자 요청 “썸네일만 만들어줘”에 따라 승인 SEJONG 기준을 첨부해 built-in image_gen으로 생성. 기준 커밋 a623b14.
- 문구: 세종 / 며느리 넷을 / 내보낸 성군? 그대로. v01 생성 후 본문 위치·관 위 여백 1회 보정해 v02 선택. 원본 2장과 프롬프트·asset.json·로그 보존.
- 선택본: images/SH-33_thumbnail_v02_1080x1920.jpg. Codex 실제 열람으로 철자·관과 얼굴·구도 확인. 고증 승인과 별개.
- 사용자 “이정도면 됐어”로 썸네일 v02 승인. publish/youtube-upload_v01.md 경로 반영.
- 썸네일만 완료. 장면·대본·기존 검수 범위는 유지. 인계 검사·패키지·Notion 갱신·커밋은 실행하지 않음.

## 2026-11-05 · 인계완료 (Claude Code)

- 사용자 결정: 일관성 생략(waived)을 현행 14장(5-2b 포함)에 적용 — “14장 전체 생략 유지”.
- 승인 14장 SHA256을 qa/user-image-approval-v02.json과 전수 대조해 일치 확인. manifest workflow_stage=handoff, thumbnail_asset 기록. HANDOFF.md에 썸네일·업로드 정보·미확인 범위 정리.
- 지문 ebd6f9908bc3…로 qa/review.json 네 역할 갱신(history·consistency waived, image pass, handoff pass·담당자 점검). `--stage handoff` 통과.
- 패키지: deliveries/SH-33_draft-04_ebd6f9908bc3/ 및 .zip (14숏 이미지+모션, README가 업로드 정보·썸네일 v02를 가리킴).
- Notion: 제작상태=인계완료, 인계일 2026-11-05, 인계패키지·이미지버전·다음작업 갱신.
- 다음: 사용자 외부 영상 제작 → 5단계 회수. 패키지 이후 자료를 바꾸면 지문이 달라지므로 다시 만든다. 커밋 안 함.

## 2026-11-05 폴더 정리 후 지문 갱신 (Claude Code)

- 저장소 폴더 정리로 지문 대상 파일의 경로 문자열만 바뀌어 지문이 ebd6f9908bc3 → 9c1b85204363로 바뀜. 내레이션·claims·이미지·프롬프트는 그대로(git diff 확인). 사용자 결정 “고치고 재검수·재패키징”.
- qa/review.json 네 역할의 지문을 갱신하고 근거를 덧붙임. 검수 판단은 다시 하지 않음.
- `--stage handoff` pass. 새 패키지 deliveries/SH-33_draft-04_9c1b85204363/. 이전 패키지 deliveries/SH-33_draft-04_ebd6f9908bc3와 shots·README 내용이 같음(diff 확인). 아직 외부에 넘긴 패키지가 없어 이전 패키지와 모든 zip은 사용자 결정으로 삭제. 앞으로 zip은 사용자가 직접 만든다.
- Notion 인계패키지 속성을 새 패키지 폴더 경로로 갱신함(2026-11-05, Claude Code). 4단계 가이드 페이지의 zip 안내도 폴더로 고침.
- 2026-11-07 인계 패키지 deliveries/SH-33_draft-04_9c1b85204363/ 삭제. 사용자 지시: “다시 작업하는 편들 deliveries 패키징한거 다 삭제해주고 (이미 완료된 두편도 제거해줘)” · Claude Code.

## 재분할 적용 (2026-11-07 · Claude Code)

- 사용자 결정: “토큰 절약용 숏 합치기 중단, 1~2줄=1장”(stage2 3번 갱신). 재분할 제안서를 사용자가 “이대로 진행”으로 승인. 짧은 숏 4-1b(약 3.5초)는 그대로 둠. 확정 대본 문구 변경 없음(줄 단위 분할만, cut_id·claim_ids 유지).
- 숏 수: 14 → 19. 기존 이미지 14장 전부 재사용(파일 내용·sha256 동일), 새 이미지 5장: 2-2a, 3-2c, 4-1b, 5-2c, 6-1b.
- 재번호(이미지·image/motion 프롬프트 모두): 옛 2-2a → 2-2b, 옛 6-1b → 6-1c. 나머지 이름 그대로. images/generation-log.json은 과거 기록이라 옛 이름 그대로 둠(옛 2-2a=현 2-2b, 옛 6-1b=현 6-1c).
- 내레이션 경계 변경: 2-2(3줄→1+2), 3-2b(4줄→2줄, 뒤 2줄은 신규 3-2c), 4-1a(3줄→2줄, 마지막 줄은 신규 4-1b), 5-2a/5-2b(3+3줄→2+2+2줄, 5-2c 신규), 6-1a(3줄→2줄)·6-1b 신규·6-1c(옛 6-1b).
- 영상화 프롬프트 수정: 길이를 새 예상 초로(2-2b 7, 3-1a 5, 3-1b 6.5, 3-2b 7, 4-1a 7, 5-2a 4.5, 5-2b 7, 6-1a 5.5, 6-1c 6). 5-2a는 동작을 “영응대군 한 걸음”만 남기고 고정 카메라로 줄임(5-2b의 pending narration timing 문구 삭제).
- manifest: workflow_stage=draft, 재사용 숏도 review_status/approval_status=pending(approval_note에 재분할 재승인 대기 표시), qa/review.json은 손대지 않음 → handoff 검사는 깨진 상태가 정상(재검수·재인계 필요). `--stage draft` pass(새 5장 이미지 미생성 경고만).
- 총 예상 약 111초(가안, 낭독 실측 전). 썸네일 v02는 그대로 사용(다시 만들지 않음).
- 남은 옛 파일(5-1a·5-1b, SEJONG-OLD)은 이번에 건드리지 않음.

## Codex 요청 (2026-11-07 · 기준 커밋 4cf80f3 이후 미커밋 작업트리)

1. 생성 대상: **새 숏 이미지 5장만**, storyboard 순서로 2-2a → 3-2c → 4-1b → 5-2c → 6-1b. 프롬프트는 prompts/SH-33_<숏ID>_v01_image.txt. 기존 14장 이미지는 재생성·덮어쓰기 금지. 기준 이미지·썸네일은 다시 만들지 않는다. 저장 이름 images/SH-33_<숏ID>_v01.png(1080×1920), 원본은 images/sources/.
2. 첨부 기준(이미지 참조만) + 구도·빛 참고용 인접 기존 숏 이미지
   - 2-2a: HWIBIN, EASTPALACE 첨부. 참고: 2-1b(신 조각 모양), 2-1a(실내 빛)
   - 3-2c: SUNBIN, PALACE-GB 첨부. 참고: 2-2b(구별용: 새벽·가마와 다르게), 3-2b
   - 4-1b: 이미지 참조 없음(MANOR는 글 참조). 참고: 4-1a(회색 흐린 낮빛)
   - 5-2c: YEONGEUNG, SONG 첨부(WALL-GATE는 글). 참고: 5-2a, 5-2b(같은 밤·같은 쪽문)
   - 6-1b: SEJONG, PALACE-GB 첨부. 참고: 6-1a(같은 방·옷·빛 방향)
3. 숏별 주의
   - 2-2a: 시녀 잡혀감·처형은 그리지 않음. 문 너머 그림자는 얼굴 없는 실루엣 하나. 신 조각은 꽃·금장식 없는 짙은 갈색 비단.
   - 3-2c: 봉씨는 인디고 저고리·연분홍 치마의 뒷모습만(얼굴 안 보임), 해질녘·석계단·복도 기둥, 가마 없음.
   - 4-1b: 인물·글자 없음, 무늬 없는 청자 계열 사발 두 개, 김은 한 가닥 이하, 4-1a와 같은 회색 팔레트.
   - 5-2c: 등불 손 클로즈업이 하단 1/3, 두 사람은 흐린 실루엣으로 닿지 않음, 얼굴은 상단 여백 아래. 추정 재구성임을 유지(실제 만남의 증거 아님). 키스·포옹·손잡기 금지.
   - 6-1b: 6-1a보다 한 단계 가까운 3/4 미디엄 클로즈업, 눈 내리깔고, 책은 닫힌 상태.
   - 공통: 판독 가능한 글자, 잔혹·사망 묘사 금지. 상단 1/4 저정보 여백. 얼굴·복식은 승인 기준과 맞출 것.
4. 사용자 확인 지점: 새 5장 포함 전체 19장 모아 보기 images/SH-33_scene-overview_v04.jpg를 새로 만들어 보인 뒤, 사용자 승인(재분할로 기존 14장도 재승인 대기). 기존 v01~v03은 보존.
5. 끝난 뒤 기록: generation-log·images/sources, manifest의 새 5숏 image 경로·image_sha256, 실제 이미지에 맞춘 새 5숏 영상화 프롬프트 보정(첫 줄은 이미지 기준으로 확인), 모아 보기 v04, WORK_STATE·HANDOFF 갱신, `python3 scripts/quality_gate.py validate episodes/SH-33/manifest.json --stage draft`. 승인 뒤 재검수(image-qa)와 handoff는 별도.

## 2026-11-07 · 신규 5숏 생성 완료 · v04 승인 대기 (Codex)

- 시작 HEAD 14ab056. 맨 아래 Codex 요청에 따라 2-2a → 3-2c → 4-1b → 5-2c → 6-1b 순서로 built-in image_gen 사용. 선택본 5장만 추가. 기존 14장·기준 이미지·썸네일·v01~v03 전체 보기의 파일 해시 보존 확인.
- 선택본: images/SH-33_<숏ID>_v01.png, 1080×1920. 원본(941×1672)은 images/sources/SH-33_<숏ID>_v01_2026-11-07_native.png. 과거 재번호 전 원본과 충돌하지 않는 이름 사용. 3-2c 첫 시도는 계단 오르막 구도로 제외, 1회 보정 후 내리막 선택; 제외 원본·프롬프트도 sources에 보존. 총 6회 생성, 납품 선택본 5장.
- 실제 제출 프롬프트 전문은 prompts/SH-33_<숏ID>_v01_image.txt 한 곳. generation-log에 파일·프롬프트·원본 해시와 첨부 기준/인접 숏 경로 기록. 5-2c는 요청 절 기준으로 PALACE-GB를 첨부하지 않고 YEONGEUNG·SONG 및 기존 5-2a·5-2b만 첨부; 한 송씨의 팔·손이 연결되도록 구체화.
- manifest 신규 5숏 image·image_sha256 채움. 신규 5숏 영상화 프롬프트 첫 줄을 실제 시작 프레임으로 보정, 3-2c 길이 5.5초 정합, 5-2c는 하단 등불 추가 크롭 없이 고정 카메라. storyboard 신규 이미지 상태 갱신. 대본 문구 변경 없음.
- 생성자 육안 점검: qa/image-generation-v04.md·json. 5-2c의 등불 하단은 의도적 근접 프레임 밖이며 추가 하단 크롭 금지. 실제 역사적 만남을 증명하는 이미지가 아닌 재구성임을 유지.
- 승인용 전체 보기: images/SH-33_scene-overview_v04.jpg, 장면표 순서 19장(NEW 금색 표시). 실제 열람 확인.
- 자동 검사: qa/draft-validation-v1.3-19shots-v04.json, draft pass(오류 없음, 초안 구조 검사가 승인 아님을 알리는 경고 1개).
- 현재 19장 전체 approval/review pending 유지. qa/review.json의 과거 승인·waived 지문은 갱신하지 않았고 새 5장으로 확대하지 않음. 다음은 사용자 v04 전체 승인. 그 뒤 image-qa·handoff는 별도. Notion·인계 패키지·커밋 실행 안 함.

## 2026-11-07 · 5-2c 제외 · 나머지 18장 사용자 승인 (Codex)

- 사용자 결정: “5-2c 만 제거하고 나머지는 승인!”
- manifest·storyboard에서 5-2c 제외. 원본·선택본·프롬프트·과거 v04·로그는 이력으로 보존. 기존 이미지·썸네일 재생성·변경 없음.
- 대본 문구는 그대로. 제외 숏의 마지막 2줄은 5-2b 이미지 유지로 연결, 예상 길이 7+5=12초(전체 길이 동일, 실측 전). 모션의 최종 상태 유지 안내 갱신.
- 현행 18장 review_status=pass, approval_status=approved. 파일 SHA256과 승인 문구: qa/user-image-approval-v03.json. qa/review.json image 역할만 현행 승인 기록으로 교체, 지문은 별도 인계 전 확정. 사료·일관성·인계의 과거 지문·판정은 새 완료로 확대하지 않음.
- 전체 보기 images/SH-33_scene-overview_v05.jpg는 승인된 18장만 재배열(추가 생성 없음). v04는 제외 전 19장 이력.
- draft 검사 결과: qa/draft-validation-v1.3-18shots-v05.json. 별도 image-qa·handoff·패키지·Notion·커밋은 실행 안 함.

## 2026-11-07 · 재인계 (Claude Code)

- 사용자: “sh-33 는 완료된거 같아 이거 다시 패키징 해주고, 노션 상태도 변경 부탁해”.
- HANDOFF.md 현재 상태·일관성 범위 갱신. 지문 7da3d5d36b8c로 qa/review.json 네 역할 기록: history waived 유지(대본·claims 변경 없음), image pass(사용자 승인 v03), consistency pass(Claude Code가 전체 보기 v05 18장 직접 열람, 원본 개별 대조 없음 — 이전 14장 waived 대체), handoff pass(담당자 점검).
- `--stage handoff` pass. 패키지 deliveries/SH-33_draft-04_7da3d5d36b8c/ (README + shots/ 18폴더, 각 png+motion).
- Notion: 제작상태=인계완료, 인계패키지·인계일(2026-11-07)·이미지버전·다음작업 갱신. 커밋 안 함.

## Codex 요청 · 썸네일 문구 교체 v03 (2026-11-07 · Claude Code)

- 사용자: 정조 v03(“왜 편지 / 안태웠냐?”)처럼 짧고 살짝 자극적인 문구로 교체. 지정 문구 “성군이 / 며느리를 넷이나?”(원문 그대로, 띄어쓰기 포함).
1. 생성: images/SH-33_thumbnail_v03_prompt.txt 전문으로, 기존 images/SH-33_thumbnail_v02_1080x1920.jpg를 편집 대상으로 첨부해 문구만 교체. 선택본 images/SH-33_thumbnail_v03_1080x1920.jpg, 원본 _source.png, _asset.json(문구·라벨·해시·검수 메모), generation-log.
2. 점검: 철자·띄어쓰기를 직접 읽어 확인, 얼굴·관(머리)·라벨 “세종” 유지, 문구가 눈·관을 가리지 않음, 아래 12% 여백.
3. 업로드 정보는 publish/youtube-upload_v02.md(썸네일 문구·경로만 바뀜)를 쓴다. 썸네일은 검수 지문·인계 패키지 밖이라 패키지 재생성 없음.
4. 사용자 확인 후 asset.json approval_note 기록. 커밋은 사용자 확인 뒤.
- 2026-11-07 Claude Code: 사용자 지시 “썸네일 … 최종버전 하나만 남겨줘”로 현행보다 옛 썸네일 버전 파일 삭제(현행 버전은 유지SH-33). 

## 2026-11-07 · 썸네일 문구 교체 v03 · 사용자 승인 대기 (Codex)

- 기준 HEAD 531c70f, 지정 프롬프트 전문 + 하단 12% 무문자 조건으로 기존 v02를 built-in image_gen 편집. 새 문구: “성군이 / 며느리를 넷이나?”, 라벨 “세종”.
- 저장: images/SH-33_thumbnail_v03_1080x1920.jpg, SH-33_thumbnail_v03_source.png, SH-33_thumbnail_v03_asset.json. generation-log에 원본·선택본·입력·프롬프트 해시 및 점검 기록. 전체 프레임 크롭 없이 1080×1920 리샘플링, 도구 원본 보존.
- 생성자 직접 열람: 철자·띄어쓰기·색상·라벨, 얼굴·관 가림/잘림 없음, 하단 12% 문구 없음 확인. 생성 편집의 미세 질감 차이 가능.
- 네 장 모아 보기로 사용자 승인 대기. approval_status=pending. 승인 전 최종본으로 확정하지 않음. 이전 버전 삭제·manifest/HANDOFF 참조 변경·패키지 재생성·커밋·Notion 변경 없음.

## 2026-11-07 · 썸네일 v03 최종 승인·구버전 정리 (Codex)

- 2026-11-07 사용자 “응 이걸로 확정 / 썸네일 최종버전들만 남기고 나머지들은 다 제거해줘” — SH-36 v03 및 수정 없는 SH-33·SH-37·SH-38 v03 최종 확정.
- 최종: images/SH-33_thumbnail_v03_1080x1920.jpg 및 같은 버전 _source.png·_prompt.txt·_asset.json만 보존. asset.json approval_status=approved, 승인 문구·시각 기록. generation-log 승인·삭제 파일 경로/해시 기록.
- 사용자 지시로 구버전 4개 파일 삭제: SH-33_thumbnail_v02_1080x1920.jpg, SH-33_thumbnail_v02_asset.json, SH-33_thumbnail_v02_prompt.txt, SH-33_thumbnail_v02_source.png.
- manifest·HANDOFF·업로드 정보의 옛 썸네일 참조 정리는 앞선 사용자 지시대로 Claude Code 후속 작업. 본 작업에서는 참조 변경·인계 패키지 재생성·Notion 변경·커밋 없음.
- 2026-11-07 Claude Code: 최종 썸네일 v03로 manifest·HANDOFF·업로드 정보 v02 참조 갱신, review.json 네 역할 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-33_draft-04_751958bc3094/ 재생성(shots는 이전 패키지와 동일, README의 썸네일·업로드 정보 경로만 변경), Notion 인계패키지·이미지버전 갱신.
- 2026-11-07 인계 패키지 deliveries/SH-33_draft-04_7da3d5d36b8c/ 삭제. 사용자 지시: “옛 패키지 4개랑 SH-35 패키지 지워줘” · Claude Code.
- 2026-11-07 Claude Code: 사용자 지시 “모션 프롬프트에 영상 길이를 2-3초씩만 더 여유롭게”로 영상화 프롬프트에 Target clip length 줄 추가. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-33_draft-04_d441d4c7b199/로 교체(이전 패키지 삭제, 이미지 동일).
- 2026-11-08 Claude Code: 사용자 지시 “영상 다시 만들게 프롬프트 수정”(외부 영상에서 고개를 옆으로 돌릴 때 익선관 날개 뒤에 덩어리·목 뒤 끈이 생김) → 1-1a 영상화 프롬프트를 짧은 형식·움직임 최소화(숨쉬기·깜박임·손가락)·익선관 모양 고정 문장으로 교체(사용자 의견 “금지보다 움직임 최소화, 눈동자만 움직이면 어색”). stage2_프롬프트에 ‘관이 보이는 숏은 움직임 최소화’ 규칙 추가. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-33_draft-04_995ac17360a7/로 교체, 이전 패키지 d441d4c7b199 삭제(재패키징 규칙).
- 2026-11-08 Claude Code: 사용자 선택 “3-2b부터 남은 컷만” → 영상화 프롬프트 9개(3-2b·3-2c·4-1a·4-1b·5-2a·5-2b·6-1a·6-1b·6-1c)를 짧은 형식·클립 최대 8초(5-2b는 8초 생성 + 편집에서 끝 프레임 유지)·세종 컷 익선관 고정·움직임 최소화로 교체. 1-1b~3-2a는 이미 영상 작업 중이라 그대로 둠. review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-33_draft-04_c1b976a698e8/로 교체, 이전 패키지 995ac17360a7 삭제(재패키징 규칙).
- 2026-11-08 Claude Code: 외부 영상 툴(Google) 5-2a 정책 위반 오류 → 5-2a·5-2b 영상화 프롬프트에서 인물 이름·접촉 금지 문구를 빼고 중립 묘사로 교체(동작·길이 불변). review.json 지문 갱신(판단 유지), --stage handoff pass, 패키지 deliveries/SH-33_draft-04_40ef7e02942a/로 교체, 이전 패키지 c1b976a698e8 삭제.
- 2026-11-08 Claude Code: 영상 편집 중 사용자 대본 수정(대본 파일은 지문 보호로 아직 미반영, stage5 최종본 회수 때 반영·학습 기록). 확정: 2-1b “남편이 아끼는 여인의 신을 태워, 술에 타 먹이고, / 뱀의 정기를 닦은 수건을, 몸에 지니라는 거였죠.” · 6-1b~6-1c 결말 “백성에겐 성군이었던 왕. / 한글은 만들었어도, / 며느리들은 감당이 안 됐나 봅니다.” 훅 방향은 ‘세종의 남모를 고민’(1-1a 둘째 줄 “그런데 그에게도, 남모를 고민이 있었죠.”), 1-1b 이음·5-2a(세종 승하 명시) 최종 문구는 회수 때 최종본으로 확인.

## 최종본 회수 (2026-11-08 · Claude Code)

- 사용자: 영상 작업하며 고친 최종 대본 붙여 넣음(“이게 대본 최종본이야 … 규칙들을 새로 만들거 있는지 파악해줘” → “규칙+회수 전부”). 맨 앞 “필재”는 내레이션이 아닌 것으로 보고 제외.
- script-final.txt 저장(원문 그대로), completion-record 최종본 반영(줄 변경 9곳: 훅·연결·2-1b 설명체·5-2a 세종 승하 명시·결말 교체, 교지 인용·송씨 질문·까다로운 시아버지 3줄 삭제), 바뀐 줄 claims 대조 → 새 사실 주장 없음(‘세종이 세상을 떠난 뒤’는 C23 世宗昇遐, 나머지는 편집 해석), claims_rechecked true, --stage returned pass.
- 검토 의견(문구 유지): 6-1a(세종 눈 감는 컷)에 실릴 줄이 모두 빠짐, 3-2c는 인용이 빠져 “봉씨 역시, 궁을 떠납니다.”만 남음 — 편집에서 컷 길이 확인.
- 업로드 정보 v03(설명 첫 두 줄·대체 제목을 새 훅·결말로, 고정 댓글 새 형식 C13 근거), 학습 기록(대본_수정_학습 SH-33 최종본 절)·사용자_대본_스타일 규칙 3건(중간 질문 금지, 결말은 훅 대사를 가볍게 비틀기, 명령형 인용 설명체) 반영. Notion은 갱신하지 않음.
- 2026-11-08 Claude Code: 사용자 “세종편도 업로드 완료했어 https://youtube.com/shorts/xgo-_Du3fsQ” → completion-record 업로드완료(제목 ‘훈민정음보다 며느리 걱정이 더 많았을(?) 세종대왕’, 2026-11-08, 재확인 표시 유지), 업로드 정보 v03 게시 줄, --stage final pass. Notion은 사용자 직접 갱신(stage5), 현행 인계 패키지는 지시 전까지 유지.
