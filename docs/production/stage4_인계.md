# 4단계 · 인계

담당: 작업자(어느 에이전트든). 3단계 작업자는 끝나면 WORK_STATE의 담당을 해제한다. 패키지는 로컬에만 둔다(같은 Mac에서 외부 영상 작업).

1. 업로드 정보 `publish/youtube-upload_v01.md`를 쓴다([common_업로드정보](common_업로드정보.md), history-upload-info).
2. `HANDOFF.md`에 미확인 범위를 적는다. 생략(waived)한 검수와 재구성 비중이 큰 고증이 여기에 들어간다.
3. `quality_gate.py fingerprint`로 지문을 뽑아 `qa/review.json` 네 역할에 채운다.
   - history·image·consistency는 1·3단계 결과를 그대로 쓴다.
   - **handoff는 담당자 점검이다.** 패키지 파일 목록, 업로드 정보, 미확인 범위 안내를 직접 열어 확인한 뒤 pass로 둔다.
4. `--stage handoff`를 통과시킨 뒤 `build_handoff.py`로 `deliveries/<ID>_<버전>_<지문12>/`와 zip을 만든다.
5. Notion을 인계완료로 바꾸고, 인계패키지 칸에 로컬 zip 경로를 적는다. 훅은 handoff 검사 통과와 로컬 zip이 있는지를 확인한다.

완료 조건 → 5단계: handoff 검사 통과, 로컬 패키지 생성, Notion 인계완료.

## 공통 인계 패키지

```text
<편ID>_<버전>/
  README.md             작업 범위·권장 사용 순서·주의 사항
  script.md             사용할 대본
  storyboard.csv        이미지와 내레이션·순서·예상 시간의 대응
  youtube-upload.md     제목·설명·태그·고정 댓글·업로드 설정(common_업로드정보, 최신 버전)
  assets.json           파일 목록·해시·이미지/프롬프트 대응
  images/               선택된 최종 이미지
  prompts/              이미지 본문과 이미지별 영상화 프롬프트
  references/           승인된 인물·의상·소품 기준 이미지
  qa/                   일관성·사료·이미지·인계 검수 기록
```

원본 이미지는 개별 파일로 제공한다. 컨택트시트만 원본 대신 넘기지 않는다. 선택하지 않은 생성 시도와 이전 버전은 인계 목록에서 제외한다. 참조 파일은 파일로 사용 권한이 있는 자료를 제공하고 외부 자료는 출처와 사용 범위를 기록한다.

## 인계완료 조건

- 사용할 대본과 시각 가이드 버전이 정해짐.
- 계획한 이미지 전부 생성·선택·검수됨.
- 이미지마다 실제 파일과 대응하는 이미지/영상화 프롬프트가 존재함.
- 장면 순서·내레이션·예상 길이·연결 안내가 정리됨.
- 기준 이미지·파일명·해시·버전·검수 결과가 일치함.
- 유튜브 업로드 정보(publish/youtube-upload_vNN.md)가 있음.
- 로컬 인계 패키지(deliveries/…zip)가 현재 지문으로 만들어져 있음.

훅은 Notion을 인계완료로 바꿀 때 handoff 검사 통과와 로컬 zip이 있는지를 확인한다. 패키지를 만든 뒤 자료가 바뀌면 지문이 달라지므로 다시 만든다.

## 자동 검사

`--stage draft`는 계획 구조, `--stage handoff`는 실제 이미지·참조·프롬프트·인계 문서와 입력 지문에 묶인 검수 기록을 확인한다. `build_handoff.py`는 통과한 자료만 폴더·ZIP으로 묶는다(글 참조는 assets.json에 묘사만).
