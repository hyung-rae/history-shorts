---
name: history-upload-info
description: 역사 쇼츠의 유튜브 업로드 정보(제목·설명·태그·고정 댓글·썸네일 문구·업로드 설정)를 편별 publish/에 작성·갱신한다. 실제 업로드는 하지 않는다.
---

# 유튜브 업로드 정보

양식·채널 고정값·작성 기준은 docs/production/common_업로드정보.md.
- 입력: 확정 대본(script·script-final), claims.json, 썸네일 asset(images/<ID>_thumbnail_vNN_*), 기존 publish/youtube-upload_v*.md.
- 출력: episodes/<ID>/publish/youtube-upload_vNN.md. 기존 파일은 덮어쓰지 않고 버전을 올린다.
- 제목·설명·태그는 claims와 대조해 ‘사실 표현 점검’ 절에 결과를 남긴다. 설화·편집 해석은 질문형.
- 인계 패키지 전에 v01, 최종본 회수(stage5_게시) 뒤 문구가 바뀌면 다음 버전. 게시 후 실제 제목·URL·날짜를 기록한다.
- 사용자가 고친 문안은 그대로 둔다. 제안은 별도 절로 분리한다.
