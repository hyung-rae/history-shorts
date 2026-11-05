---
name: history-hook-script
description: 역사 쇼츠 1단계의 훅·내레이션·컷별 근거 연결을 만들고 Notion 댓글 피드백으로 대본을 확정한다.
---

# 훅·대본

- 근거: 편의 claims.json. 문체: docs/production/사용자_대본_스타일.md.
- 훅 후보에 근거·첫 이미지·궁금증·회수할 답을 붙인다. 데이터 없는 조회수 예측을 하지 않는다.
- 컷 수는 주제에 맞게 정한다. 문장마다 claim ID, 예상 시간은 실측 전이면 예상으로 표시한다.
- 동기·인과는 근거 없이 확정하지 않는다. 편집 해석은 질문형으로 쓴다.
- 초안은 Notion 편 페이지에 올리고 사용자 댓글을 반영해 버전을 올린 뒤 답글로 알린다. “이걸로 반영”이 확정이며 그 버전을 잠근다(docs/production/stage1_대본.md). 확정하면 history-script-lessons로 변경점을 남기고 옛 버전을 지운다.
- 숏 단위 장면표는 만들지 않는다(2단계 history-video-prompts).
