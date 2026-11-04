# AI 영상 제작 가이드 — 9컷 통합 영상

원본: https://app.notion.com/p/40daeb6ca5a9817e954ee041787911fc?pvs=204
열람일: 2026-11-04 (KST)

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/40daeb6ca5a9817e954ee041787911fc as of 2026-11-03T07:58:58.176Z:
<page url="https://app.notion.com/p/40daeb6ca5a9817e954ee041787911fc">
<ancestor-path>
<parent-page url="https://app.notion.com/p/40daeb6ca5a98116bd3be2588e41be00" title="의자왕 — 늦게 쓴 왕관"/>
<ancestor-2-data-source url="collection://1064fba1-7b6f-4542-bede-d29337b7cf56" name="쇼츠 프로젝트"/>
<ancestor-3-database url="https://app.notion.com/p/e0d4a57c70b14812a2d1e5b2dcce66f6" title="쇼츠 프로젝트"/>
<ancestor-4-page url="https://app.notion.com/p/40daeb6ca5a98105ad7bc6ef39a6e4a7" title="한국사 쇼츠 파이프라인"/>
</ancestor-path>
<properties>
{"title":"AI 영상 제작 가이드 — 9컷 통합 영상"}
</properties>
<iconMetadata>null</iconMetadata>
<content>
원본 대본: <mention url="https://app.notion.com/p/40daeb6ca5a98116bd3be2588e41be00">의자왕 — 늦게 쓴 왕관</mention>

## 목표 및 공통 설정

- 결과물: 9개 대본 컷이 순서대로 이어지는 무음 영상 1편, 9:16, 약 108초. 내레이션·자막·음악·효과음은 1차 제외.
- 스타일: cinematic photorealistic 3D CGI, natural human anatomy, realistic skin pores, restrained film-grade color, believable sixth–seventh-century Baekje material culture, cinematic depth of field.
- 주인공 일관성: 동일한 한국인 남성, 현실적인 비대칭 얼굴, 넓은 광대와 잔주름, 과도하게 미남인 외모 금지, 짧게 묶은 머리, 단정한 수염. 젊은 태자→중년 왕→노년의 피로감은 자연스럽게 변화. 기준 캐릭터 이미지를 각 클립에 반복 참조.
- 시대 고증: 백제 복식·궁궐·성곽은 자료 기반의 합리적 재구성. 현대 건축, 조선시대 왕관·곤룡포, 판타지 갑옷, 과장된 금관 피하기.
- 생성 전략: 아래 9컷은 최종 편집의 순서이며 영상 생성 도구에서 필요한 길이에 맞게 클립을 나누어 생성해 이어 붙인다. 각 컷 시간은 편집 가이드이며 단일 생성 가능 길이를 보장하지 않는다. 씬마다 독립된 9:16 시작 이미지를 사용하고 얼굴·의상·소품·광원 방향을 검수한다.
- 공통 제외: no captions, no text, no watermark, no logo, no modern objects, no facial morphing, no extra fingers, no abrupt camera shake, no graphic violence.

## 통합 편집 지침

- 원본 9컷 순서 고정. 컷 간 연결은 아래 지침에 따라 매치컷·디졸브·짧은 페이드 사용. 9컷을 각각 완성해도 최종 납품은 하나의 MP4로 합친다.
- 컷 내부에 여러 동작이 필요하면 4–10초 내외의 생성 가능한 짧은 숏으로 분할하고 자연스러운 연결을 우선한다. 길이 부족 시 정적인 반복보다 별도 보조 숏 생성.
- 전체 톤 변화: 차가운 미스터리 → 따뜻한 금빛 → 승리의 선명한 낮 → 탁한 연회 → 저채도 쇠락 → 회청색 망국 → 중성 회상 → 차가운 결말 → 은은한 따뜻함.
- 영상 생성 프롬프트는 아래 영문 문장을 복사해 사용하고, 기준 인물 이미지와 해당 컷의 독립 시작 이미지를 함께 참조할 것. 영상 생성·최종 병합은 별도 실행 단계이며 이 페이지는 제작 명세서다.

## #1-1 · 0:00–0:11

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Cold, mysterious Baekje palace at dusk. A ceremonial gold crown in foreground; behind translucent curtains only a few indistinct court-lady silhouettes, not a literal crowd. Slow dolly toward the crown as silk and lantern flames move naturally; end with shadow crossing the crown. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Cold, mysterious Baekje palace at dusk. A ceremonial gold crown in foreground; behind translucent curtains only a few indistinct court-lady silhouettes, not a literal crowd. Slow dolly toward the crown as silk and lantern flames move naturally; end with shadow crossing the crown.
- 다음 컷 연결: Match cut crown silhouette to the prince's ceremonial headpiece.
- 고증·금지: No cliff, jumping, or claim of three thousand women.

## #2-1 · 0:11–0:25 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Warm amber palace corridor. Middle-aged crown prince respectfully bows to his elderly father King Mu; the father nods, then the prince pauses before the distant empty throne. Gentle side tracking, subtle breathing and fabric movement, slow push toward throne. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Warm amber palace corridor. Middle-aged crown prince respectfully bows to his elderly father King Mu; the father nods, then the prince pauses before the distant empty throne. Gentle side tracking, subtle breathing and fabric movement, slow push toward throne.
- 다음 컷 연결: Gold ornament match cut into sunlit royal banner.
- 고증·금지: Do not depict the succession as a documented exact ceremony.

## #2-2 · 0:25–0:40 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Bright daylight outside sixth-century Baekje fortress. The same king, now crowned, stands confidently as soldiers carry historically grounded banners toward a distant fortified gate; dust, horses and fabric move. Low-angle medium shot transitioning to wide crane reveal of walls; avoid explicit gore. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Bright daylight outside sixth-century Baekje fortress. The same king, now crowned, stands confidently as soldiers carry historically grounded banners toward a distant fortified gate; dust, horses and fabric move. Low-angle medium shot transitioning to wide crane reveal of walls; avoid explicit gore.
- 다음 컷 연결: Battle banners dissolve into palace hanging banners.
- 고증·금지: Depict victories as dramatization; avoid modern armor and anachronistic flags.

## #3-1 · 0:40–0:48 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Dim amber banquet hall. The older king raises a drinking cup as servants pass behind him, firelight flickers, fabrics sway. Camera glides past cups into a restrained medium shot; joy feels increasingly hollow. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Dim amber banquet hall. The older king raises a drinking cup as servants pass behind him, firelight flickers, fabrics sway. Camera glides past cups into a restrained medium shot; joy feels increasingly hollow.
- 다음 컷 연결: Match cut raised cup to tilted cup on neglected desk.
- 고증·금지: No exaggerated caricature or invented named companions.

## #3-2 · 0:48–0:58 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Dusty administrative desk with unattended scrolls in foreground, king blurred in distance at banquet. A cup tips slightly, ink pools near a subtly cracked decorative crown ornament. Slow rack focus from papers to cup to crown; cold shaft of light enters. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Dusty administrative desk with unattended scrolls in foreground, king blurred in distance at banquet. A cup tips slightly, ink pools near a subtly cracked decorative crown ornament. Slow rack focus from papers to cup to crown; cold shaft of light enters.
- 다음 컷 연결: Crack line becomes silhouette of breached gate.
- 고증·금지: Symbolic crack, not literal destruction of an archaeological artifact.

## #4-1 · 0:58–1:12

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Blue-gray dawn over large Sabi fortress. Silla and Tang forces approach as gate opens; defeated soldiers lay down weapons, small exhausted king walks away under escort. Wide static architecture-dominant framing, then restrained tracking to a lonely distant window suggesting captivity; dust and wind. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Blue-gray dawn over large Sabi fortress. Silla and Tang forces approach as gate opens; defeated soldiers lay down weapons, small exhausted king walks away under escort. Wide static architecture-dominant framing, then restrained tracking to a lonely distant window suggesting captivity; dust and wind.
- 다음 컷 연결: Fade through gray window light to reflective palace interior.
- 고증·금지: No execution, cliff jumping, or revenge motivation.

## #5-1 · 1:12–1:21 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. A silent symbolic revisiting of the opening: the same crown, now beside court records, while the older king's reflection appears faintly in polished bronze. Camera arcs slowly, light changes from cool to neutral. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: A silent symbolic revisiting of the opening: the same crown, now beside court records, while the older king's reflection appears faintly in polished bronze. Camera arcs slowly, light changes from cool to neutral.
- 다음 컷 연결: Reflection brightens into the prince's earlier golden corridor.
- 고증·금지: No on-screen words or literal question marks.

## #5-2 · 1:21–1:32 (guide)

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Visual progression within one shot: sunlit palace banner and triumphant king in foreground, then lantern shadows deepen, unattended documents appear, distant fortress fades into gray dust. Slow lateral tracking with controlled lighting transition; symbolic passage of time. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Visual progression within one shot: sunlit palace banner and triumphant king in foreground, then lantern shadows deepen, unattended documents appear, distant fortress fades into gray dust. Slow lateral tracking with controlled lighting transition; symbolic passage of time.
- 다음 컷 연결: End on the crown's outline, carry it into finale.
- 고증·금지: Avoid magical physical transformations; use edit-friendly dissolves.

## #6-1 · 1:32–1:48

<b>영상 생성 프롬프트 (English)</b>

```txt
Vertical 9:16, cinematic photorealistic 3D CGI historical epic, authentic Baekje-inspired Korea, consistent grounded character design, realistic skin and cloth physics, restrained natural motion, no dialogue, no audio, no text. Quiet close-up of an aged gold crown on dark wooden table by palace window at dawn, same king seen only as distant silhouette. Soft warm rim light returns; curtain breathes in wind; camera slowly pulls back leaving clean negative space for later CTA. No watermark, no subtitles, no modern elements, no face morphing.
```

- 카메라·움직임: Quiet close-up of an aged gold crown on dark wooden table by palace window at dawn, same king seen only as distant silhouette. Soft warm rim light returns; curtain breathes in wind; camera slowly pulls back leaving clean negative space for later CTA.
- 다음 컷 연결: Hold final 2 seconds for edit; fade to black.
- 고증·금지: No generated subtitles, logos or subscribe button.

## 최종 검수 체크리스트

- [ ] 9컷 모두 누락 없이 원본 순서대로 배치
- [ ] 의자왕 얼굴·짧은 머리·수염 일관성 확인
- [ ] 연령·의상 변화가 시간 흐름에 맞음
- [ ] 인물 움직임·손·깃발·천·불꽃·원근 왜곡 확인
- [ ] 9:16 세로 프레임, 자막/음성/음악 없음
- [ ] 삼천궁녀 투신·복수 동기 등 근거 부족한 묘사 없음
- [ ] 컷별 연결과 전체 길이 약 1:48 확인 후 단일 MP4로 병합
</content>
</page>

