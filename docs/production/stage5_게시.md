# 5단계 · 게시

담당: 사용자(외부 영상 제작·최종 대본·업로드·Notion 갱신), 작업자(요청할 때만 회수).

1. **외부 제작(사용자)**: 인계 패키지(README + shots/)로 영상을 만든다.
2. **최종 영상(사용자)**: 만든 영상과 Notion 페이지의 최종 대본으로 최종 영상을 만들고 업로드한다.
3. **Notion 갱신(사용자 직접)**: 제작상태를 업로드완료로 바꾸고 `업로드URL`에 최종 결과물 링크, 게시제목·완료일을 적는다. 사용자가 직접 바꾸므로 훅 검사는 거치지 않는다.
4. **회수(작업자, 요청 시)**: 사용자가 “SH-NN 회수해줘”라고 하면 Notion에서 최종 대본·게시제목·업로드URL·완료일을 읽어 아래 ‘회수 3단계’로 로컬에 기록하고 `--stage final`을 통과시킨다. 필요하면 업로드 정보(`publish/`)의 `게시` 줄도 채운다. 요청이 없으면 로컬 기록은 비어 있어도 된다.

완료 조건: Notion 업로드완료(사용자). 회수를 요청한 편은 `--stage final` 통과까지.

## 흐름

사전 제작(이 프로젝트, 인계완료) → 외부 영상화·최종 영상·업로드(사용자, Notion 최종 대본 기준) → Notion 업로드완료(사용자) → 회수(요청 시). 회수 전까지 최종 대본·게시 정보의 원본은 Notion이다. 사용자가 가져온 최종 영상은 요청한 범위에서만 분석한다.

## 회수 3단계

1. **최종 대본 저장.** `episodes/<ID>/script-final.txt`에 원문 그대로 저장한다(윤문 금지). 인계 대본(manifest.files.script)은 그대로 둔다. 회수 기록을 만든다:
   ```bash
   python3 scripts/prepare_final.py episodes/<ID>/manifest.json --final-script episodes/<ID>/script-final.txt
   ```
   생성기는 두 대본의 줄 단위 변경(`script_changes`)을 계산한다. 이 시점에 Notion을 최종본 반영으로 바꿀 수 있다(`--stage returned`).
2. **바뀐 문장만 사료 재확인.** `script_changes`에서 새 사실 주장이나 의미가 달라진 문장만 claims와 대조한다. 새 주장은 claim으로 추가해 확인하고, 확인이 끝나면 completion-record의 `claims_rechecked`를 true로 바꾼다. 이미 게시된 영상의 수정 여부는 사용자가 정한다.
3. **게시 정보 기록.** 업로드 후 `--status 업로드완료 --title '게시 제목' --youtube-url '영상 URL' --date YYYY-MM-DD --refresh`로 기록을 다시 만들고(재확인 표시는 초기화되므로 2단계 결과를 다시 표시), `--stage final` 통과 후 Notion에 같은 게시제목·업로드URL·완료일과 함께 업로드완료를 기록한다.

`--stage final`은 기록된 변경이 실제 두 대본과 일치하는지, `claims_rechecked`, 남은 pending claim(unused는 허용), 업로드완료일 때 YouTube URL·제목·날짜를 확인한다. 대본이 기록 후 바뀌면 변경 기록 불일치로 막힌다.

## 인계 패키지 삭제 (사용자 지시 시)

`deliveries/<ID>_…/`는 외부 제작이 끝난 편만, 사용자가 지우라고 할 때 지운다. 작업자가 먼저 지우지 않는다. 지운 뒤 그 편의 `WORK_STATE.md`에 날짜·지운 폴더·지시 문구·작업자를 한 줄로 남긴다. 필요하면 같은 지문일 때 `build_handoff.py`로 다시 만들 수 있다.

## 선택 작업 (요청 시)

- 최종 영상에서 빠진 컷·순서 변경 메모(storyboard.csv는 인계 당시 기록으로 보존).
- 반복된 사용자 수정 패턴이 있으면 사용자_대본_스타일.md 갱신안을 제안(확인 후 반영).
- 업로드 정보는 common_업로드정보(`publish/youtube-upload_vNN.md`)에서 인계 전에 쓰고, 최종본에서 문구가 바뀌면 버전을 올린다. 썸네일은 2·3단계(stage2_프롬프트 ‘썸네일’)에서 만들고, 최종 제목·훅이 바뀌었을 때만 `images/<ID>_thumbnail_vNN` 버전을 올린다.

SH-2는 이 절차 도입 전 종료된 원본 페이지·완료 기록에 한해 예외다.
