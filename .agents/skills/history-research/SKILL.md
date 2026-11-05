---
name: history-research
description: 역사 쇼츠의 주장·출처·사실·추정·설화를 조사하고 과도한 인과 표현을 검수한다.
---

# 사료·주장

- 출처를 실제 열람해 claims.json에 URL·locator(기사/쪽)·지지 범위와 핵심 원문/국역 구절(`quote`)을 남긴다.
- recorded_fact / scholarly_inference / editorial / legend를 구분한다. 인물평·동기·원인을 하나의 사실로 뭉치지 않는다.
- 날짜·숫자·나이·인물 관계·지명·인과와 반대 해석을 점검하고 과잉 추론을 표시한다.
- 검수는 사용자 확정 직후 1회, 이후 바뀐 문장만. 대본에 연결된 claim만 한다: 숫자·인용·인과는 출처 재대조, 나머지는 quote 대조. 대본에 없는 claim은 `unused`. 실제 확인한 것만 pass.
- 결과는 대본과 이미지 고증에 넘긴다. 시대 고증으로 새로 확인한 복식·건축은 library/eras/<시대>.md에 출처와 함께 추가한다.
