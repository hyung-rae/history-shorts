---
name: history-research
description: 역사 쇼츠의 주장과 출처를 조사하고 사실·추정·설화·인과를 검수한다.
---

# 주장·사료 검증

- 편의 claims.json과 대본을 읽고 역사 주장을 독립 문장으로 나눈다.
- 출처를 실제 열람하여 source ID, URL, 기사/쪽 위치, 원문·번역·주석 구분, 지지 범위를 기록한다.
- recorded_fact / scholarly_inference / editorial / legend를 구분한다. 사료의 인물평이 역사적 원인 전체를 입증한다고 간주하지 않는다.
- 날짜·나이·지명·지휘자·사망·동기·인과를 별도로 검토한다. ‘기록 없음’을 ‘없었음’으로 바꾸지 않는다.
- 반대 해석·상충 기록을 핵심 주장에 붙인다. 출처 수보다 직접 지지 여부를 본다.
- 허용 표현과 금지할 과잉 추론을 claim별로 기록한다. 의자왕 사례의 양위/효심 인과/초심 단일원인 오류를 다른 편에도 기계적으로 일반화하지 않는다.
- review_status는 실제 검수한 뒤에만 pass로 바꾼다. 미확인은 pending으로 유지하고 다음 조사 질문을 남긴다.
- scripts/quality_gate.py validate <manifest> --stage draft로 누락·잘못된 참조를 확인한다. 이 검사는 사실성을 자동 승인하지 않는다.

