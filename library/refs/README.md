# 기준 이미지 라이브러리

승인된 인물·복식·장소·소품 기준 이미지를 편을 넘어 재사용한다. 기준은 docs/production/common_시각기준.md.

## Git

이미지·`index.json`·README를 모두 Git으로 추적한다(편 폴더 이미지는 Git 제외). 승인본만 들어오고 덮어쓰지 않으므로 저장소 크기는 승격 수만큼만 는다. index의 sha256으로 파일이 맞는지 확인한다.

## 승격 조건

사용자 승인 + 이미지 검수(history-image-qa) 통과. 후보·실패본은 편 폴더에 남긴다.

## 파일 규칙

- 경로: `library/refs/<시대>/<라이브러리ID>_vNN.<ext>` (예: `joseon-15c/LIB-J15-SEJONG-40S_v01.png`)
- 원본 크기 그대로 복사한다. 기존 파일은 덮어쓰거나 고치지 않는다. 수정본은 다음 버전으로 추가하고 이전 항목은 `status: deprecated`로 바꾼다(삭제 금지).

## index.json 항목

```json
{
  "library_id": "LIB-J15-SEJONG-40S",
  "version": "v01",
  "path": "library/refs/joseon-15c/LIB-J15-SEJONG-40S_v01.png",
  "sha256": "<파일 해시>",
  "kind": "person | costume | place | prop",
  "subject": "세종 40~50대",
  "era": "1418–1450",
  "source_episode": "SH-33",
  "prompt": "<생성 프롬프트 파일 경로 또는 전문>",
  "basis": "복식=기록(1444~), 얼굴=재구성",
  "approved_by": "사용자", "approved_at": "YYYY-MM-DD", "qa": "<검수 기록 경로>",
  "known_limits": ["어진 없음, 얼굴 재구성"],
  "status": "active | deprecated"
}
```

## 편에서 사용

manifest `reference_assets`에 `{"id": "SEJONG", "library_id": "...", "path": "library/refs/...", "sha256": "...", "status": "pass"}`. quality_gate는 library 경로의 sha256 고정을 확인한다. 나이·복식만 다르면 이 이미지를 첨부해 편 전용 변형본을 만든다.
