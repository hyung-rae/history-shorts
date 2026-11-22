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
   - **영상 클립 8초 고정**(사용자 결정 2026-11-07 최대 8초 → 2026-11-09 모든 숏 8초 고정, “여유있게 만드는게 맞는것 같아”): 숏 하나의 영상화 길이는 내레이션 길이와 관계없이 8초로 만든다. 내레이션이 8초를 넘으면 숏을 나누거나 남는 시간을 편집에서 끝 프레임 유지로 채운다.
   - **영상 크레딧 상한**(사용자 결정 2026-11-07, 단가 갱신 2026-11-21): 외부 영상은 Flow 720p 8초로 만든다. 숏 1개에 Omni 1.2 Flash 24크레딧, Veo 3.1 Lite 10크레딧이다. 계정마다 하루 50크레딧(이월 없음)이고 사용자의 하루 총량은 200크레딧이다. 계정 하나로 하루에 Omni 2숏, Omni 1 + Veo 2숏, Veo 5숏 중 하나를 만든다. 전부 Omni면 **하루 8숏**이다. 6초(18크레딧)로 줄여도 계정당 하루 2숏으로 같아서 8초를 유지한다. 한 편의 **영상화 숏은 20개 안쪽**으로 잡는다(목표 15~18).
     - **숏별 모델**(사용자 결정 2026-11-22): 모든 숏을 Omni로 만들지 않고, 쉬운 숏은 Veo 3.1 Lite로 만든다. Veo에서 실패한 기록은 관 변형(SH-33·36·39)뿐이었다. 장면표를 짤 때 숏마다 모델을 정하고, 영상화 프롬프트 첫 줄에 적는다(아래 양식).
       - `Veo 3.1 Lite`: 인물이 없는 숏(풍경·건물·문서·소품), 관을 쓰지 않은 인물(서민 머리띠·맨상투 등)의 작은 동작, 관 쓴 인물이 아주 작게 보이는 원경, 관 쓴 인물이 있어도 카메라 고정 + 숨쉬기·눈 깜박임 정도의 동작(SH-39에서 Veo로 유지됨).
       - `Omni 1.2 Flash`: 관 쓴 인물 쪽으로 카메라가 다가가거나 옆으로 움직이는 숏, 관 쓴 인물이 고개를 돌리거나 숙이거나 걷는 숏, 여러 인물이 함께 움직이거나 손으로 물건을 다루는 숏. 애매하면 Omni로 한다. ‘아주 작게 보이는 원경’은 관 쓴 인물이 화면 높이의 약 1/4보다 작을 때다. 뒷모습이라도 관이 또렷한 중경 인물이 있으면 Omni로 한다(SH-46 3-1b, 수행원이 화면의 약 1/3 크기라 독립 검수가 Omni로 판정).
       - Veo 결과가 망가지면 프롬프트 본문은 그대로 두고, Flow 모델과 첫 줄만 Omni로 바꿔 다시 만든다. 그런 숏은 이 항목에 기록해 기준을 다듬는다.
     - 20개를 넘으면 **이어지는 숏을 합친다**(사용자 결정 2026-11-07, SH-36): 같은 인물·같은 장소가 이어지는 쌍에서 두 내레이션을 다 받을 수 있는 이미지 하나를 남기고, 합친 숏의 영상화 프롬프트에 작은 동작을 하나 더 넣어(A 뒤 B, 또는 동작 + 카메라 이동) 8초 안에서 채운다(클립 8초 고정). 합친 내레이션이 8초를 넘으면 그 쌍은 합치지 않는다. 이미 승인된 이미지만으로 합칠 수 있으면 이미지는 다시 만들지 않는다.
     - **정지 숏**은 마지막 수단이다: 움직일 것이 정말 없는 숏만 영상화 프롬프트 첫 줄을 `STILL SHOT — do not generate video; use the image with a slow zoom or pan in the edit.`로 쓰고(`Flow model` 줄은 넣지 않음), 장면 구성 확인 표에 ‘정지’로 표시한다. 정지 숏은 상한 20개에 세지 않는다.
     - 장면 구성 확인(6번) 때 숏별 모델과 함께 Veo 숏 수·Omni 숏 수·정지 숏 수, 예상 크레딧(Veo × 10 + Omni × 24), 예상 소요일(하루 200크레딧, 계정 하나에 하루 50크레딧 안에서 위 조합으로 나눔)을 보인다.
   - 영상화 프롬프트는 **짧은 형식**(약 6줄·600자 안팎)으로 쓴다. 긴 금지 목록·파일 경로·세부 좌표를 넣으면 외부 영상 툴에서 생성 오류가 잦았다(사용자 결정 2026-11-07, SH-37).
     ```
     Flow model: <Veo 3.1 Lite | Omni 1.2 Flash> (720p, 8 seconds)
     Use the supplied image as the exact starting frame.
     <시작 장면 한 문장: 누가·어디서·무엇과>
     Motion: <작은 동작 1개>
     Only people visible in the starting image may appear at any point in the clip, including in the background. No one enters from off-screen.
     Camera: <one slow move with a destination, e.g. slow push-in from the wide room toward the letter on the desk>, steady and level; no cuts, no fast moves. It ends <closer on / centred on the destination>.
     No talking: every mouth stays as in the starting frame, with at most a tiny movement. Keep faces, clothes, buildings and light unchanged. No text, no signs.
     Silent characters: nobody speaks. Audio: quiet ambient sound only, no voices.
     Target clip length: 8 seconds; keep the same slow movement going for the whole clip.
     ```
     - **narration 줄 금지·무음·느린 카메라 기본**(사용자 결정 2026-11-12, SH-42 2-2a): 예전 양식의 `Approximate narration: about N seconds` 줄을 소리까지 만드는 영상 툴이 ‘화면 인물이 말한다’로 받아 인물이 독백하는 영상이 나왔다. 동작·카메라를 다 멈춰 둔 숏일수록 심했다. 내레이션 길이는 장면표·패키지 README에만 두고 영상화 프롬프트에는 쓰지 않는다. 위 양식처럼 무음 줄을 넣고, Motion 끝에 `Throughout the clip, small continuous natural movement: clothes and hair stir slightly.`를 붙인다. 사용자는 말하는 독백보다 느린 카메라 이동과 작은 움직임을 원한다. 그래서 아래 SH-39의 ‘카메라 고정’ 대신 느린 카메라 이동을 기본으로 하고(목적지는 아래 ‘카메라가 이야기하고 인물은 멈춘다’), 관 숏은 ‘한 덩어리’ 문장으로 관을 지킨다(SH-41 6-2b가 푸시인 + 그 문장으로 유지됨).
     - **카메라가 이야기하고 인물은 멈춘다**(사용자 결정 2026-11-21, SH-32 영상 비교): 사용자는 SH-32(정조편)의 영상감이 가장 좋았다고 봤다. 그 편은 16숏 중 14숏에서 카메라에 목적지가 있었다. 사물로 들어가는 숏(`push-in toward the open box`·`toward the letter`), 문틈 사이로 들어가는 숏(`through the door gap`), 인물 뒤에서 옆으로 미끄러지며 주인공을 드러내는 숏(`lateral slide from behind the officials toward the grandson`), 줄지어 선 인물을 따라가 주인공만 또렷하게 하는 숏(`lateral move along the row toward Sim` → `Sim centred and sharp, others soft`), 뒤로 빠지는 숏(`pull-back`)이 있었다. 인물 동작은 눈을 들기·정지·먼지 정도였다. 관 쓴 인물이 여럿 나왔는데도 관 변형이 거의 없었다(사용자 확인). 반면 SH-44·SH-46은 목적지 없는 5% 푸시인이나 카메라 고정에 인물 표정·동작을 움직였다. 이후 원칙은 다음과 같다.
       - Camera 줄에 **출발→도착**을 적는다(전체→인물, 인물→사물, 옆으로 미끄러지며 드러내기, 뒤로 빠지며 전체 보이기, 주인공만 또렷하게). 끝 위치도 한 구절로 적는다. 목적지 없는 `very slow push-in`만 쓰지 않는다.
       - Motion은 눈·손끝·숨쉬기·옷자락·먼지·촛불처럼 작게 잡는다. 영상감은 카메라가 낸다.
       - 장면표를 짤 때 숏마다 카메라 이동(종류·목적지)을 정한다. 한 편 안에서 같은 이동이 연달아 이어지지 않게 섞는다.
       - **옆 이동은 이동할 거리가 있을 때만, 인물은 제자리 고정**(사용자 결정 2026-11-22, SH-46 4-1c): 세자가 이미 왼쪽 아래 끝에 있고 왕도 전신으로 보이는 이미지에 ‘세자에서 왕으로 옆 이동, 끝은 왕 중앙·세자 가장자리’를 주었다. 그러자 Omni가 카메라 대신 관 쓴 인물을 화면 가운데로 걷게 했다(사용자 “신하가 갑자기 화면에 중앙으로 걸어다니는거야”). 시작과 끝 화면이 거의 같고 가운데가 빈 마루였다. 왕 쪽으로 다가가는 이동으로 바꾸고 `Both men stay exactly where they are in the room for the whole clip: … never rising, standing, turning or walking … Nobody walks or moves across the floor.`를 넣자 제대로 나왔다(사용자 확인). 이후 원칙은 다음과 같다. 옆 이동·드러내기는 목적지가 시작 이미지 밖이나 가려진 곳에 있어 실제로 거리가 있을 때만 쓴다. 이미 보이는 인물로 끝나면 다가가기나 뒤로 빠지기로 쓴다. 인물이 있는 모든 숏에는 인물별 자세(서 있음·무릎 꿇음·앉음·누움)와 `Nobody walks or moves across the floor/ground.`를 넣는다. ‘시작 장면에서 누가 어디에 있는지’를 Camera 줄의 끝 위치와 맞춘다.
       - 관 쓴 인물이 있어도 카메라는 움직인다. 다만 그 인물의 얼굴 클로즈업으로 끝나지 않게 하고(상반신까지), 사물로 넘어가거나 옆으로 지나가거나 뒤로 빠지는 이동을 우선한다. 관 모양·‘한 덩어리’·머리 고정 문장은 그대로 넣는다. 아래 관 항목의 **카메라 고정은 기본이 아니라 예외**로 쓴다. 관 쓴 인물이 걷는 숏, 그리고 그 숏에서 이미 관 변형이 난 뒤에만 쓴다.
     - **관·모자 보존**(사용자 결정 2026-11-08, SH-36 5-1a): 영상화 중 관 모양이 섞여 깨진 적이 있다(사모 + 갓 챙·높은 대우가 합쳐짐). 인물이 관·모자를 쓰면 Keep 줄 앞에 그 관 이름과 모양을 한 문장으로 고정한다. 예: `Keep his black gauze samo cap exactly as in the frame: one rigid rounded cap with small side wings, no brim, no tall crown, never changing shape.` 관이 잘 보이는 숏은 크게 숙이기·고개 돌리기·얼굴 클로즈업 푸시인을 피하고, 시선·손·작은 고개 끄덕임과 상반신까지의 푸시인으로 쓴다. 변형을 피하려고 관·갓을 이미지에서 빼지는 않는다(AGENTS.md 이미지, SH-44에서 모든 인물을 맨머리로 둔 뒤 사용자 결정 2026-11-20). 갓도 아래 형식으로 모양을 적는다. 이때 갓만 `brim`을 허용하고 사모·익선관에는 `No hat has a brim` 대신 인물별로 챙 없음을 적는다. (2026-11-21 Flow 모델을 Omni 1.2 Flash로 바꾼 뒤 사용자 확인으로는 관·모자가 망가지지 않는다. 보존 줄은 비용이 들지 않으므로 그대로 넣고, 동작 제한을 풀지는 몇 편 더 확인한 뒤 사용자가 정한다.)
       - **관이 보이는 숏은 움직임 최소화**(사용자 결정 2026-11-08, SH-33 1-1a): 정면 시작 이미지에서 고개를 옆으로 돌리게 하자 영상 툴이 보지 못한 관의 옆·뒷모습을 지어냈다(익선관 날개 뒤에 덩어리가 하나 더 붙고 목 뒤로 끈이 생김). 금지 문구를 늘리거나 눈동자만 움직이게 하지 말고(어색함), 동작 자체를 숨쉬기·눈 깜박임·손가락 정도로 작게 잡아 관 각도가 시작 이미지 그대로 유지되게 한다. 익선관 예: `Keep the king's black two-tiered ikseongwan exactly as in the frame: one rigid cap with only its two upturned rear wings, no extra pieces, no ribbons or straps, never changing shape.`
       - **관 이름 대신 모양, 카메라 고정**(사용자 결정 2026-11-09, SH-39 1-1a): 관 이름(samo·ikseongwan)과 푸시인을 쓴 프롬프트에서 익선관·사모 둘 다 넓은 반투명 챙이 붙고 관이 높게 쌓인 갓처럼 변했다. 카메라를 `static, locked-off camera at the same framing. No zoom, no push-in.`으로 고정하고, 관 이름 없이 인물별 겉모습으로 적은 뒤 챙 없음을 명시하자 유지됐다(사용자 확인). 위 두 예시 대신 이 형식을 쓴다. 형식: `Keep every hat exactly as in the starting frame, never changing shape or size. The king's hat: a black cap with a rounded lower part and two rounded lobes standing upright at the back. The red-robed official's hat: a black cap with a rounded crown, slightly higher at the back, and two short flat wings sticking out sideways. No hat has a brim: no wide or transparent brim, no tall stacked crown, no extra layers.`
       - **기울거나 가려진 관은 보이는 그대로, 머리와 한 덩어리로**(사용자 결정 2026-11-09, SH-39 1-1a): 시작 이미지에서 관이 기울어 날개가 하나만 보이자 영상에서 관이 이상하게 변했다. 기울기·보이는 날개 수·위치를 이미지 그대로 적고, 숨은 쪽은 나타나지 않으며 관은 머리와 함께만 움직이는 단단한 한 덩어리라고 적은 뒤 유지됐다(사용자 확인). 예: `a low, rounded black dome cap sitting tilted on his head exactly as in the frame, with only one short flat black wing sticking out on the right side of the frame; the other side stays hidden behind his head and no second wing ever appears. Each hat is one rigid solid piece fixed to the head, moving only together with the head, never sliding, bending, flapping, stretching or growing.`
       - **관 모양 설명은 유지, 관 쓴 인물은 머리를 움직이지 않게**(사용자 결정 2026-11-12, SH-42 3-2a 시험): 모양 설명과 금지어를 빼고 ‘시작 프레임의 관을 매 프레임 그대로 복사’만 적은 시험에서도 관이 변형됐다. 사용자 판단은 “모양설명이 좀 들어가는게 날것 같네”. 관 모양 설명은 그대로 둔다. 변형의 큰 원인은 머리 움직임(걷기·숙이기·고개 들기·몸 기울이기)으로 보고, 관 숏의 ‘한 덩어리’ 문장 뒤에 `Anyone wearing a hat keeps the head almost still: no turning, nodding, tilting or bowing.`를 붙인다. 관 쓴 인물의 감정은 눈·입꼬리·손으로만 보인다.
       - **익선관은 ‘정수리 위 날개, 뒤쪽 돌출 없음’·카메라 고정**(사용자 결정 2026-11-12, SH-42 3-2a·4-1a): 다른 사모는 멀쩡한데 익선관만 뒤에 꼬리 같은 챙이 생겼다. 원인으로 세 가지를 본다. 형식 문구 `lobes standing upright at the back`이 정면 이미지(날개가 정수리 위로 보임)와 어긋난 점, 옆 사모 날개가 섞이는 점, 푸시인이다. 익선관 문장은 `a small black cap fitted close to the head, with a rounded lower part and two small rounded lobes standing upright on its top. This cap has no side wings, and nothing sticks out, hangs or trails behind it.`로 쓰고, 익선관이 나오는 숏은 카메라를 고정한다. 이 형식으로 SH-42 4-1a 익선관이 유지됐다(사용자 확인 “4-1a 는 잘 만들어졌어”). 사모 날개도 이미지 그대로(대개 `flat oval wings sticking straight out sideways`) 적고 ‘short’처럼 이미지와 다른 말은 쓰지 않는다. 사모 숏에는 `The caps have no chin straps: no cords or strings hang from them, and the cheeks and chin stay clear.`를 넣는다. 카메라가 다가가 얼굴이 커지자 원본에 없던 턱끈이 생겼다(사용자 결정 2026-11-12, SH-42 4-1c). 사모가 그물·장식·높이를 얻으며 변하면 `low, smooth, solid matte black cap … no see-through mesh or gauze pattern, no beads, buttons or ornaments, no extra height`로 적고, 푸시인은 5% 이내로 줄여 인물이 클로즈업되지 않게 한다. 이 형식으로 SH-42 4-1c가 유지됐다(사용자 확인 2026-11-13). 프롬프트 길이는 원인이 아니었다. 그래도 변형되면 이미지에서 그 인물의 관을 사모로 바꾸는 것이 확실한 대안이다(SH-42 3-2a).
       - **관 쓴 인물이 걷는 숏은 카메라 고정·관 개별 묘사**(사용자 결정 2026-11-12, SH-42 3-2a): 걷는 세자와 수행원 셋 가운데 프롬프트에 ‘king’s hat’ 하나만 적었더니, 걸으면서 관들이 변형됐다(느린 푸시인 포함). 관 쓴 인물이 걷거나 걷는 사람 사이에 서 있으면 카메라는 `static, locked-off`로 되돌린다. 걸음은 `very slow, smooth, gliding steps, their heads perfectly level and steady, no bobbing or turning`처럼 쓴다. 걷는 인물마다 누가 어떤 관을 썼는지 적고, 걷지 않는 관 쓴 인물은 멈춰 있게 한다(느린 푸시인 기본에서 빼는 예외).
       - **모든 관 숏에 ‘한 덩어리’ 문장 기본, 배경 인물 관도 포함**(사용자 결정 2026-11-12, SH-41 6-2b·SH-42·43): 모양 고정 형식만으로는 익선관·사모가 영상화 중 변형되는 일이 반복됐다(SH-41 6-2b는 ‘한 덩어리’ 문장을 넣은 뒤 유지). 관·모자가 하나라도 보이는 숏은 기울기와 상관없이 위 형식의 `No hat has a brim` 앞에 `Every hat is one rigid solid piece fixed to the head, moving only together with the head, never sliding, bending, stretching or growing.`를 넣는다. 주인공이 아니어도 호위 군사·서리·뒤편 관리처럼 관을 쓴 인물이 보이면 그 관 모양도 한 줄 적는다(예: `The guards' hats: small low rounded black caps.`). 바닥에 놓인 관은 `stays exactly where it is with the same shape`로 고정한다. 영상화 프롬프트를 실제 이미지에 맞춰 보정할 때 이미지를 보고 관 쓴 인물을 빠짐없이 센다.
     - **팔·손 접촉 동작은 최소로**(사용자 결정 2026-11-09, SH-39 1-1a): 팔을 잡은 인물이 상대 팔을 손 한 뼘 들어올리게 하자 팔 모양이 망가졌다. 잡기·당기기·들어올리기 같은 접촉 동작은 몇 cm 살짝 미는 정도로 줄이고, 팔·손·손가락 모양을 고정하는 문장을 넣으면 쓸 만했다(사용자 확인). 예: `gives it only a slight, slow upward nudge of a few centimeters, then holds still; the arm stays almost where it is. Both men's arms, hands and fingers keep exactly the same shape, length, bend and number of fingers as in the starting frame.` 큰 팔 동작이 꼭 필요하면 동작이 끝난 상태를 시작 이미지로 만든다.
     - **말하기·입 모양 최소**(사용자 결정 2026-11-12, SH-42 영상 작업 중): 인물이 말하거나 입술이 크게 움직이는 영상은 자제한다. 대사가 있는 줄도 Motion에 `speaks`·`lips move`·`shouts`를 쓰지 않고 눈썹·눈·손·어깨 같은 표정·몸짓으로 감정을 보인다. 입이 벌어진 시작 이미지는 `her open mouth holds the same shape, barely moving, with no talking movement`처럼 그 모양을 유지시킨다. 모든 숏의 Keep 줄 앞에 `No talking: every mouth stays as in the starting frame, with at most a tiny movement.`를 넣는다. 장면 이미지를 기획할 때도 대사 장면은 입을 다문 순간으로 잡는다. 입을 벌려 이가 보이는 ‘말하는 순간’ 이미지는 Google 영상 툴이 대사 음성을 만들려다 ‘오디오를 생성할 수 없습니다’로 계속 실패했다. 모션에서 발성 표현(`pleading`·벌린 입술)을 빼고 오디오 줄을 `Silent clip: no dialogue, no voices, no breathing, sighing or other vocal sounds. Audio: soft, quiet room tone only, no music.`로 바꿔도 실패했고, 입을 꼭 다문 이미지로 바꾸자 생성됐다(사용자 결정 2026-11-13, SH-42 6-1b v02). 이미지 프롬프트에 `her lips pressed firmly together and fully closed … She is not speaking: no open mouth, no visible teeth.`처럼 적는다. 급하면 툴 설정의 무음 동영상 반환을 켜는 방법도 있다.
     - **정책 오류 피하기**(사용자 결정 2026-11-08, SH-33 5-2a): Google 영상 툴이 `Prince Yeongeung`·`Lady Song` 같은 실존 인물 이름과 `No touching`·`No kissing, embracing, hand-holding` 같은 신체 접촉 금지 문구가 든 프롬프트를 약관 위반으로 막았다. 이름을 빼고 겉모습으로 쓰면(`a young man in a grey robe`, `a young woman holding a lantern`) 통과했다. 영상화 프롬프트에는 인물 이름 대신 겉모습을 쓰고, 접촉·성적 행위·폭력을 금지 문구로 적지 않는다. 그런 동작은 Motion에 넣지 않는 것으로 막는다.
     - **아기·아이 장면은 이미지부터 피해 가기**(사용자 결정 2026-11-12, SH-42 2-1a): 얼굴이 보이는 신생아 + 우는 유모 + 흰 천 덮인 자리(죽음 암시) 이미지가 Google 영상 툴의 ‘미성년자 관련 유해 콘텐츠’ 정책에 막혔다. 영상화 프롬프트에서 baby·newborn·rocking·죽음 암시를 모두 빼도 다시 막혔고, 이미지를 ‘안이 전혀 보이지 않는 천 꾸러미 + 눈물 없는 유모 옆모습 + 개어 둔 이불과 빈자리’로 다시 만들자 통과했다. 영상화할 장면 이미지에서 아기는 얼굴·손이 보이지 않게 감싼 꾸러미로 두고, 아기·아이와 죽음·상처·울음 같은 슬픈 암시를 한 화면에 같이 두지 않는다. 영상화 프롬프트에는 baby·newborn·child·infant 같은 단어를 쓰지 않고 겉모습(`a closed ivory cloth bundle`)으로 쓴다.
       - **SH-46 예외(사용자 결정 2026-11-16)**: 닫힌 꾸러미가 매듭 달린 선물 상자처럼 나와 사용자가 거절했고, 머리가 보이고 얼굴은 안쪽으로 돌린 강보 아기(6-1a v06·6-1b v02)를 확정했다. 슬픈 암시가 없는 탄생 장면이라 이미지는 유지하고, 영상화 프롬프트만 위 규칙대로 아기 단어 없이 겉모습(`a small swaddled ivory bundle`, `the small dark-haired head at the top of the bundle`)으로 쓴다. 영상 툴에서 막히면 그 숏을 꾸러미 이미지로 다시 만든다. 결과가 나오면 이 줄에 통과·차단을 기록한다. 꾸러미를 쓸 때는 매듭·리본 없이 강보처럼 길쭉하게 감싼 모양으로 적는다([이미지 수정 학습](이미지_수정_학습.md) SH-46).
     - **멀리 있는 작은 인물은 뒷모습으로**(사용자 결정 2026-11-12, SH-42 2-2a): 중경에 작게 선 소년의 얼굴이 영상화 중 계속 뭉개졌다. 푸시인을 크기 변화 없는 옆 이동·전체 초점·얼굴 선명 유지 문장으로 바꿔도 같았고, 이미지를 소년 뒷모습으로 바꾸자 잘 나왔다(사용자 확인). 영상화할 장면 이미지에서 화면 높이의 약 1/4보다 작게 보이는 인물은 얼굴이 보이지 않는 뒷모습이나 먼 실루엣으로 둔다. 얼굴이 꼭 필요한 인물은 전경에 크게 둔다. 영상화 프롬프트에는 `his back remaining toward the camera throughout the whole clip; he never turns his head or body, and no face or profile becomes visible`처럼 끝까지 돌아보지 않게 적는다.
     - **시작 이미지에 보이는 인물만 등장**(사용자 결정 2026-11-22): 모든 영상화 숏에 위 양식의 인물 제한 문장을 넣는다. 시작 이미지에 보이는 주인공·배경 인물만 영상 전체에 등장할 수 있다. 인원수를 셀 수 있으면 실제 이미지에 표시된 인원으로 짧게 명시한다(예: `Exactly four people.`). 무인 숏은 `The scene remains empty of people throughout.`로 쓴다. Motion과 Camera에서 화면 밖 인물의 진입이나 문 뒤·원경에 새 인물이 드러나는 연출을 지시하지 않는다. 이미지 확정 뒤 실제 이미지와 영상화 프롬프트의 인물 묘사를 대조한다.
       - 적용 사례(2026-11-13, SH-43 2-1c): 성문을 나서는 죄인 행렬을 ‘계속 걸어간다’로 쓰자, 8초 동안 줄이 이어지도록 화면 밖에서 원본에 없던 죄인들이 새로 들어왔고 그들만 이상한 모자를 썼다. 모션 프롬프트에 맨머리·머리쓰개 없음·새 인물 진입 없음을 길게 적어도 효과가 크지 않았다(사용자 판단). 영상화 동작은 시작 이미지에 있는 인물만으로 끝나게 짠다. 행렬·줄지어 걷기·군중 이동처럼 계속 이어지는 동작은 쓰지 않고, 걷더라도 한두 걸음 정도로 짧게 둔다. 움직임은 제자리 동작과 옷자락·깃발·연기·빛으로 채운다. 행렬이 필요한 장면은 이미지 단계에서 행렬의 끝이 화면 안에 보이게 잡는다. 모션의 관·모자 묘사는 실제 이미지와 맞춘다. 이 숏은 포졸도 맨머리였는데 프롬프트에 ‘포졸 검은 관’이 적혀 있었다.
     - **어려운 동작은 자세 유지와 주변 움직임으로**(사용자 결정 2026-11-13, SH-43 5-1a): 궁녀 둘이 발을 말아 올리고 문정왕후가 자리에서 일어서는 동작은 영상 품질이 나빴다. 물건을 조작하는 동작(발 말기, 문서 접기, 도장 들기), 앉았다 일어서기 같은 큰 자세 변화, 여러 사람이 맞춰 하는 동작은 쓰지 않는다. 인물은 시작 프레임 자세를 그대로 유지하게 하고, 눈·눈썹·숨·손가락에 힘주기 같은 작은 움직임만 준다. 화면의 움직임은 술·옷자락·먼지·빛·연기와 느린 카메라로 채운다.
     - **눈물 표현 제외**(사용자 결정 2026-11-12, SH-42 3-1b): ‘a tear slides down her cheek’로 만든 문정왕후의 눈물이 너무 인위적이었다. 영상화 프롬프트에는 눈물·우는 동작(tear·tearful·crying·sobbing·shoulders shaking)을 쓰지 않는다. 슬픔이나 감격은 눈 감기·고개 숙이기·느린 숨·손에 힘주기로 보이고, 필요하면 `her face stays dry with no tears`를 덧붙인다. 장면 이미지 프롬프트에도 눈물·눈물 자국·우는 얼굴을 넣지 않는다. 시작 이미지에 눈물이 그려져 있으면 영상화 프롬프트로 빼도 영상에 남는다(SH-42 3-1b, 과하지 않아 사용자 패스).
     - 편 특유의 꼭 지킬 금지(예: 잔혹 묘사 금지, 얼굴 비공개)만 Keep 줄에 짧게 덧붙인다. Target clip length는 **모든 숏 8초**다(2026-11-09). N이 8초를 넘으면 8초 + 편집에서 끝 프레임 유지.
4. **프롬프트**: 아래 양식으로 쓴다.
   - 기준 이미지: `prompts/<ID>_reference-sheet_vNN.txt`
   - 장면 이미지와 영상화: 숏마다 한 쌍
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
1. 생성 순서: 기준 이미지(prompts/<ID>_reference-sheet_vNN.txt) → 사용자 승인 → 장면(storyboard 순서)
2. 첨부 기준: 숏별 manifest reference_ids 중 이미지 참조만
3. 숏별 주의: 인물 상태(관·복식·연령), 금지 연출, 고증 주의
4. 사용자 확인 지점: 기준 이미지 모아 보기 / 장면 모아 보기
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
Camera: [one slow move with a destination: from where toward what].
End state: [clear achievable endpoint without changing the scene].
Keep solid objects supported with stable contact shadows.
No face morphing, extra limbs, floating props, magical scene transformations,
new characters, generated captions, logos or watermarks.
```

프롬프트는 결과 보증이 아니다. 도구가 지원하는지 확인하지 않은 파라미터(negative prompt·참조 강도·길이 등)를 지어내지 않는다.

## 썸네일

만들지 않는다. 사용자가 장면 이미지 중에서 고른다(AGENTS.md). 문구가 필요하면 업로드 정보(common_업로드정보)에서 사용자와 정한다.

## 파일 규칙

`<편ID>_<숏ID>_<버전>.png`, `<편ID>_<숏ID>_<버전>_image.txt`, `<편ID>_<숏ID>_<버전>_motion.txt`를 사용한다. 예: `SH-2_1-1a_v01.png`. 이미지가 JPG면 실제 확장자를 쓴다. 파일명을 바꿀 때 장면표·프롬프트·목록도 함께 갱신한다.

인계 세트에는 모든 이미지에 대응하는 영상화 프롬프트가 있어야 한다. 여러 이미지가 같은 숏을 나타내면 선택본/대안을 표시해 잘못된 버전 사용을 막는다.
