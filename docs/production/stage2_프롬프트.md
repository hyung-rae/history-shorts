# 2단계 · 프롬프트

담당: 작업자(어느 에이전트든, 이미지는 생성하지 않고 프롬프트까지). 사용자는 장면 구성을 확인한다. 공통 시각값·참조 규칙은 [common_시각기준](common_시각기준.md).

## 흐름

1. **시대 고증**:
   - `library/eras/<시대>.md`를 먼저 읽고 빠진 것만 조사한다.
   - 쟁점마다 핵심 출처 1~2개면 충분하다.
   - 사용자는 이 조사를 생략할 수 있다(waived).
2. **참조 목록**:
   - `library/refs`에 맞는 기준 이미지가 있으면 재사용한다.
   - 2개 이상 장면에 나오는 인물만 이미지 참조로 만들고, 장소·소품·1회용 인물은 글 참조로 둔다(common_시각기준).
3. **장면표**(`storyboard.csv`):
   - 내레이션 1~2줄을 이미지 1장으로 잡는다. 한 장은 약 4~7초, 100초 편이면 15~17장이다(업로드된 SH-32·SH-34 기준).
   - 8초를 넘거나 장소·사건이 바뀌면 나눈다. 토큰을 아끼려고 숏을 합치지 않는다(사용자 결정 2026-11-07: 합친 편은 영상 품질이 떨어짐).
   - 숏 하나에는 장소 1개, 주요 동작 1개, 카메라 이동 1개를 둔다.
   - **영상 클립 최대 8초**(사용자 결정 2026-11-07): 숏 하나의 영상화 길이는 8초를 넘기지 않는다. 내레이션이 약 6초를 넘는 숏은 편집 여유가 줄어들고, 8초를 넘으면 숏을 나누거나 남는 시간을 편집에서 끝 프레임 유지로 채운다.
   - **영상 크레딧 상한**(사용자 결정 2026-11-07): 외부 영상 생성은 숏 1개에 약 18크레딧이라, 한 편의 **영상화 숏은 20개 안쪽**으로 잡는다(목표 15~18).
     - 20개를 넘으면 **이어지는 숏을 합친다**(사용자 결정 2026-11-07, SH-36): 같은 인물·같은 장소가 이어지는 쌍에서 두 내레이션을 다 받을 수 있는 이미지 하나를 남기고, 합친 숏의 영상화 프롬프트에 작은 동작을 하나 더 넣어(A 뒤 B, 또는 동작 + 카메라 이동) 8초 안에서 채운다(클립 최대 8초). 합친 내레이션이 8초를 넘으면 그 쌍은 합치지 않는다. 이미 승인된 이미지만으로 합칠 수 있으면 이미지는 다시 만들지 않는다.
     - **정지 숏**은 마지막 수단이다: 움직일 것이 정말 없는 숏만 영상화 프롬프트 첫 줄을 `STILL SHOT — do not generate video; use the image with a slow zoom or pan in the edit.`로 쓰고, 장면 구성 확인 표에 ‘정지’로 표시한다. 정지 숏은 상한 20개에 세지 않는다.
     - 장면 구성 확인(6번) 때 영상화 숏 수·정지 숏 수·예상 크레딧(영상화 숏 × 18)을 함께 보인다.
   - 영상화 프롬프트는 **짧은 형식**(약 6줄·600자 안팎)으로 쓴다. 긴 금지 목록·파일 경로·세부 좌표를 넣으면 외부 영상 툴에서 생성 오류가 잦았다(사용자 결정 2026-11-07, SH-37).
     ```
     Use the supplied image as the exact starting frame.
     <시작 장면 한 문장: 누가·어디서·무엇과>
     Motion: <작은 동작 1개>
     Camera: <느린 카메라 이동 1개>
     Keep faces, clothes, buildings and light unchanged. No text, no signs, no new people.
     Approximate length: about N seconds. Target clip length: about N+2-N+3 seconds (max 8); use the extra time to hold the same slow motion.
     ```
     - **관·모자 보존**(사용자 결정 2026-11-08, SH-36 5-1a): 영상화 중 관 모양이 섞여 깨진 적이 있다(사모 + 갓 챙·높은 대우가 합쳐짐). 인물이 관·모자를 쓰면 Keep 줄 앞에 그 관 이름과 모양을 한 문장으로 고정한다. 예: `Keep his black gauze samo cap exactly as in the frame: one rigid rounded cap with small side wings, no brim, no tall crown, never changing shape.` 관이 잘 보이는 숏은 크게 숙이기·고개 돌리기·얼굴 클로즈업 푸시인을 피하고, 시선·손·작은 고개 끄덕임과 상반신까지의 푸시인으로 쓴다.
       - **관이 보이는 숏은 움직임 최소화**(사용자 결정 2026-11-08, SH-33 1-1a): 정면 시작 이미지에서 고개를 옆으로 돌리게 하자 영상 툴이 보지 못한 관의 옆·뒷모습을 지어냈다(익선관 날개 뒤에 덩어리가 하나 더 붙고 목 뒤로 끈이 생김). 금지 문구를 늘리거나 눈동자만 움직이게 하지 말고(어색함), 동작 자체를 숨쉬기·눈 깜박임·손가락 정도로 작게 잡아 관 각도가 시작 이미지 그대로 유지되게 한다. 익선관 예: `Keep the king's black two-tiered ikseongwan exactly as in the frame: one rigid cap with only its two upturned rear wings, no extra pieces, no ribbons or straps, never changing shape.`
     - **정책 오류 피하기**(사용자 결정 2026-11-08, SH-33 5-2a): Google 영상 툴이 `Prince Yeongeung`·`Lady Song` 같은 실존 인물 이름과 `No touching`·`No kissing, embracing, hand-holding` 같은 신체 접촉 금지 문구가 든 프롬프트를 약관 위반으로 막았다. 이름을 빼고 겉모습으로 쓰면(`a young man in a grey robe`, `a young woman holding a lantern`) 통과했다. 영상화 프롬프트에는 인물 이름 대신 겉모습을 쓰고, 접촉·성적 행위·폭력을 금지 문구로 적지 않는다. 그런 동작은 Motion에 넣지 않는 것으로 막는다.
     - 편 특유의 꼭 지킬 금지(예: 잔혹 묘사 금지, 얼굴 비공개)만 Keep 줄에 짧게 덧붙인다. 편집 여유 2~3초는 Target clip length로 주되 **최대 8초**다(N이 6초 이상이면 `about 8 seconds`, N이 8초를 넘으면 `about 8 seconds` + 편집에서 끝 프레임 유지).
4. **프롬프트**: 아래 양식으로 쓴다.
   - 기준 이미지: `prompts/<ID>_reference-sheet_vNN.txt`
   - 장면 이미지와 영상화: 숏마다 한 쌍
   - 썸네일
5. **검사**: manifest를 갱신하고 `--stage draft`를 통과시킨다.
6. **장면 구성 확인**:
   - 숏별로 내레이션, 장면 한 줄 요약, 참조를 표로 사용자에게 보인다.
   - 사용자 OK를 받은 뒤에 넘긴다. 수정 요청이 있으면 반영하고 다시 보인다.
7. **Codex 요청서**(이미지 생성은 Codex 고정): 편의 `WORK_STATE.md`에 아래 양식으로 `## Codex 요청` 절을 쓴다.

## 완료 조건 → 3단계

- 사용자가 장면 구성을 확인했다.
- `--stage draft` 검사를 통과했다.
- `WORK_STATE.md`에 Codex 요청 절이 있다.

## Codex 요청 절 양식

```markdown
## Codex 요청 (YYYY-MM-DD · 기준 커밋 <hash>)
1. 생성 순서: 기준 이미지(prompts/<ID>_reference-sheet_vNN.txt) → 사용자 승인 → 장면(storyboard 순서) → 썸네일
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조만
3. 숏별 주의: 인물 상태(관·복식·연령), 금지 연출, 고증 주의
4. 사용자 확인 지점: 기준 이미지 모아 보기 / 장면 모아 보기 / 썸네일 문구
5. 끝난 뒤 기록: generation-log·images/sources, manifest path·sha256, 실제 이미지에 맞춘 영상화 프롬프트 보정, 모아 보기 이미지, WORK_STATE·HANDOFF, `--stage draft`
```

## 프롬프트 양식

이미지 생성 프롬프트와 영상화 프롬프트를 분리한다.

## 이미지 1장당 자료 한 묶음

| 항목 | 내용 |
|---|---|
| 식별 | project ID, cut ID, shot ID, 이미지 버전 |
| 대응 대본 | 이 이미지가 담당할 내레이션과 의미 |
| 이미지 | 검수한 원본 파일, 미리보기, 크기, SHA256 |
| 참조 | 인물·복식·관·배경의 실제 참조 이미지 ID |
| 이미지 프롬프트 | 정지된 시작 장면을 생성하는 영어 본문 |
| 영상화 프롬프트 | 이 이미지를 움직일 때의 주요 동작·카메라·보존 조건 |
| 사용 안내 | 예상 길이, 첫/끝 상태, 다음 이미지 연결, 확대·크롭 주의 |
| 검수 | 통과/수정필요, 문제·수정 이력 |

한 의미 컷에 여러 사건이 있으면 이미지를 나눈다. 숏 하나에는 장소 1개·주요 동작 1개·카메라 이동 1개를 우선한다. 영상 플랫폼 이름이 없어도 쓸 수 있는 일반 프롬프트를 제공하고 특정 플랫폼용 값은 확인한 기능만 추가한다.

## 정지 이미지 생성 본문

```text
Vertical 9:16 historical illustration in grounded cinematic photorealistic CGI.
Setting: [place], [year CE and correct century].
Use the attached approved character, costume and prop references.
Create ONE still starting frame: [subject, pose, fixed object positions].
Composition: [foreground / midground / background and framing].
Lighting and palette: [approved scene values].
Keep natural anatomy, coherent perspective, believable materials and grounded objects.
Leave room for a later [subtle push-in / lateral movement]; keep key details inside safe framing.
No generated text, question marks, logos, watermarks or unapproved historical symbols.
```

이미지 본문에는 ‘카메라가 이동한다’, ‘궁궐이 폐허로 변한다’ 등 시간 변화를 넣지 않는다. 한 장에서 구현할 시작 상태만 지정한다.

## 외부 플랫폼의 이미지 영상화 본문

```text
Use the supplied image as the exact starting frame and visual reference.
Preserve the face, age, costume, crown geometry, architecture and light direction.
Primary motion: [one small subject or environmental movement].
Camera: [one restrained move, or locked camera].
End state: [clear achievable endpoint without changing the scene].
Keep solid objects supported with stable contact shadows.
No face morphing, extra limbs, floating props, magical scene transformations,
new characters, generated captions, logos or watermarks.
```

프롬프트는 결과 보증이 아니다. 도구가 지원하는지 확인하지 않은 파라미터(negative prompt·참조 강도·길이 등)를 지어내지 않는다.

## 썸네일

장면 이미지를 만드는 회차에 같이 만든다. 기준 예시: `episodes/SH-2/images/SH-2_thumbnail_v01_*`.

- 인물: 편 주인공 1명. 승인 기준 이미지를 첨부해 얼굴·연령·수염·관·복식을 고정하고 장면 이미지와 같은 화풍(grounded photorealistic historical CGI)·조명 결을 쓴다. 장면 이미지를 그대로 쓰지 않고 썸네일용으로 새로 구성한다.
- 구도: 9:16 단일 화면(분할·콜라주 금지). 가슴 위 클로즈업, 인물이 위쪽 약 65%를 채우고 관·머리는 프레임 안에 여백을 둔다. 배경은 흐린 시대 공간, 한쪽 따뜻한 빛에서 반대쪽 푸른 그림자로.
- 문구: 아래 중간(가로 10~90%, 세로 62~81%)에 크고 굵은 한글 고딕 2줄 헤드라인. 1줄 아이보리, 2줄 앤틱 골드, 옅은 어두운 외곽선·그림자. 왼쪽 위(약 x10%, y12%)에 작은 금색 인물명 라벨. 그 외 글자·로고·화살표·스티커 금지. 아래 12% 여백, 문구가 눈·관을 가리지 않는다.
- 내용: 헤드라인은 대본의 훅 질문을 줄인 질문형. 설화·편집 해석을 사실처럼 단정하지 않는다. 문구는 사용자 확인 대상이다.
- 파일: `images/<편ID>_thumbnail_vNN_prompt.txt`(프롬프트 전문), `_source.png`(원본), `_1080x1920.jpg`(선택본), `_asset.json`(문구·참조·크기·해시·검수 메모).
- 검수: 생성된 문구 철자를 직접 읽어 확인하고, 얼굴·관이 잘리지 않았는지, 작은 화면에서 얼굴과 문구가 읽히는지 본다. 고증 승인과 별개임을 asset.json에 적는다. 최종본 회수 후 제목·훅이 바뀌면 버전을 올려 다시 만든다(stage5_게시).

## 파일 규칙

`<편ID>_<숏ID>_<버전>.png`, `<편ID>_<숏ID>_<버전>_image.txt`, `<편ID>_<숏ID>_<버전>_motion.txt`를 사용한다. 예: `SH-2_1-1a_v01.png`. 이미지가 JPG면 실제 확장자를 쓴다. 파일명을 바꿀 때 장면표·프롬프트·목록도 함께 갱신한다.

인계 세트에는 모든 이미지에 대응하는 영상화 프롬프트가 있어야 한다. 여러 이미지가 같은 숏을 나타내면 선택본/대안을 표시해 잘못된 버전 사용을 막는다.
