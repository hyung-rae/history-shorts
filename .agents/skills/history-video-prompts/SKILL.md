---
name: history-video-prompts
description: 생성할 이미지의 시작 장면과 외부 플랫폼에서 영상화할 동작·카메라 프롬프트를 짝지어 작성한다. 실제 영상 생성은 하지 않는다.
---

# 이미지·외부 영상화 프롬프트

2단계 담당(흐름·완료 조건은 docs/production/stage2_프롬프트.md).
- 장면표 먼저: 내레이션 1~2줄 = 1장(약 4~7초), 8초 초과·장소/사건 변화면 분리. 토큰 절약용으로 숏을 합치지 않는다.
- 영상화 프롬프트 길이: `Approximate length ... about N seconds` 다음 줄에 `Target clip length: generate about N+2-N+3 seconds (N s narration estimate + 2-3 s editing margin)`. 늘어난 시간에 새 동작을 넣지 않는다.
- 프롬프트 뒤 `--stage draft` → 숏별 장면 구성 표를 사용자에게 보여 OK → WORK_STATE.md `## Codex 요청` 절(stage2_프롬프트 양식).

본문 양식은 docs/production/stage2_프롬프트.md, 참조 규칙은 common_시각기준.md.
- 참조는 library/refs·library/eras를 먼저 찾는다. 이미지 참조 대상은 common_시각기준(2개 이상 장면의 인물만), 나머지는 `kind: text` 글 참조.
- 이미지 본문은 한 장의 정지 시작 상태(장소 1·동작 1). 시간 변화·변신·여러 사건을 넣지 않는다.
- 영상화 본문은 그 이미지의 주요 동작 1·카메라 1·끝 상태·보존 조건.
- 파일명은 편ID_숏ID_버전(_image.txt/_motion.txt)으로 이미지와 맞춘다.
- 확인하지 않은 플랫폼 파라미터를 지어내지 않는다. 부유 소품·발광 효과·다단 합성은 기본값으로 쓰지 않는다.
