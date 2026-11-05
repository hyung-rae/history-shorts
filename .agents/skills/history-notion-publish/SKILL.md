---
name: history-notion-publish
description: 역사 쇼츠 프로젝트의 제작상태·이미지·가이드 버전·외부 인계 자료를 Notion에 기록한다.
---

# Notion 기록

Notion은 상태판이다. DB·링크는 docs/제작_운영가이드.md.
- 이정표에서만 갱신: 편 생성 · 대본 확정 · 이미지 완료 · 인계완료 · 최종본 반영 · 업로드완료.
- 속성: 제작상태·다음작업·대본버전·이미지버전, 막혔을 때 차단사유. 속성 목록은 docs/production/common_양식.md. 그 밖의 속성을 새로 만들지 않는다.
- 본문: 한 줄 기획·확정 대본·로컬 경로만. 로컬 문서를 복제하지 않는다.
- 인계완료: --stage handoff 통과 + build_handoff.py 로컬 패키지 폴더(인계패키지 칸에 그 폴더 경로. zip은 사용자가 직접). 업로드완료: --stage final 통과 + completion-record와 같은 게시제목·업로드URL·date:완료일:start.
- 최소 수정으로 쓰고, 결과에 경고가 있을 때만 다시 조회한다. 새 편을 만들기 전 같은 편이 있는지 확인한다.
