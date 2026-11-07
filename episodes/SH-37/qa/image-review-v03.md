# SH-37 이미지 구분 개선 점검 v03

- reviewer: Codex
- 상태: 실제 생성 출력 3장과 전체 18장 모아 보기 v03 열람. 전체 사용자 승인 ② 완료. 모든 숏 및 image·consistency pass, handoff는 4단계 pending.
- 사용자 피드백: “2-1b , 3-1a, 3-1b … 이미지가 다 같아보여 좀 명확하게 구분”.
- 수정: 2-1b v02(관청 정면 전경), 3-1a v03(인사 명부·쌀과 재정 장부 실내), 3-1b v02(군사·법과 재판 마당). 기본 제공 image_gen 사용, 첨부 이미지 없음. 황희 기준 사용·생성 없음.
- 기존 15장과 썸네일 해시 불변 확인. 이전 이미지·원본은 보존. 비현행 image/motion 프롬프트는 확정 후 삭제하고 Git 기록으로 남김. 대본·claim·숏 순서·낭독 길이 불변.
- 새 원본 941×1672 보존, 1080×1920 LANCZOS 출력, 크롭 없음. 프롬프트 전문은 새 *_image.txt, 입력·선택본 해시는 generation-log.json 및 image-assets-v03.json.

| 숏 | 의미·시대 | 복식 | 인체·지지 | 화풍·규격 | 자막 여백 | 모션 대응 | 직접 관찰 |
|---|---|---|---|---|---|---|---|
| 2-1b v02 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 대로를 가로질러 보는 관청 정면, 반복 문·빈 현판·아주 작은 관원. 장면 중심은 건물 배열. 문 다섯 개가 화면에 보이나 전체 육조 여섯 기관의 실제 배치·숫자를 그림으로 확정하는 구도가 아님. |
| 3-1a v03 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 왼쪽 녹색 서리의 열린 인사 명부와 서류 든 파란 관원, 오른쪽 재정 장부·쌀가마·곡물 되. 창문빛과 벽 상단 여백. 쌀·기록물 지지 확인, 글은 추상 획. 계획상 기다리는 관원은 서 있는 자세보다 앉은 자세로 생성되어 motion에 반영. |
| 3-1b v02 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 왼쪽 창 든 군사 3명, 오른쪽 법전·펼친 장부와 재판 관원, 중앙 평복 청원인과 뒤 서리. 흉배·챙 모자·구속·처벌 없음. 창·발·책상 지지 확인. 군사가 한 재판의 경비로도 읽힐 수 있으므로 외부 자막은 병조(왼쪽)·형조(오른쪽) 설명을 짝지어 사용. |

## 해석 범위

- 각 관청 업무를 한 화면에 압축한 편집적 재구성이다. 이조·호조가 실제 한 방을 썼다거나 병조·형조가 한 마당을 함께 썼다는 사료상 주장을 추가하지 않는다. 내레이션의 소관 업무만 시각화한다.
- “이조는 사람을 뽑고”는 관원 인사 업무로 그렸으며 과거 시험 주관으로 그리지 않았다. 새 사료 주장·대본 변경 없음.
- 2-1b는 건축 중심, 3-1a는 실내 명부/곡물 중심, 3-1b는 마당 군사/재판 중심으로 주된 공간·소품·인물 규모가 달라져 거리 대문 구도 반복이 해소됐다.
- 나머지 15장 실제 점검은 image-review-v02.md 및 선행 v01 기록 참조. 전체 v03 모아 보기에서 화풍·순서 재확인. 기존 정문·산의 차이는 그대로이며 컷 전환 권장.
- 전체 모아 보기 images/SH-37_scene-overview_v03.jpg, 변경 3장 비교 images/SH-37_revision-comparison_v03.jpg.
- 사용자 승인 ②: 2026-11-07 “이걸로 확정하자!”. 커밋·푸시·Notion 쓰기·인계 패키지 생성 없음.

## 현행 선택본

| 숏 | 파일 | SHA256 |
|---|---|---|
| 1-1a | episodes/SH-37/images/SH-37_1-1a_v02.png | `94107c835cfc9d2988e53201aa59c75dd27181909ff1611d2d4a3a3c4f0f6a62` |
| 1-1b | episodes/SH-37/images/SH-37_1-1b_v01.png | `a2120543792a65914b10bb2321ea262c12c4f94557b64e55a324accb04a344da` |
| 2-1a | episodes/SH-37/images/SH-37_2-1a_v01.png | `c4e26ddb56489a8ee93e2daca3594dafb09e3dae9526b927732848276a1daf38` |
| 2-1b | episodes/SH-37/images/SH-37_2-1b_v02.png | `bcb0fa03ba2778f1d23a065b05f2ef874163242b88aaf9d1fda08b27b66c386b` |
| 3-1a | episodes/SH-37/images/SH-37_3-1a_v03.png | `b2ddc9a13d03f58709675db9dd953810cd3f6bd5e1dd56ce7828d818bc16369b` |
| 3-1b | episodes/SH-37/images/SH-37_3-1b_v02.png | `7618069e5884c1de3945d642b1ee92358e89adaac2bd262068b0af065c694436` |
| 3-1c | episodes/SH-37/images/SH-37_3-1c_v01.png | `a3c6aa1da16eaf65c55668f850a179d1737f866eb6c608ef0ca8b46a0efaa3ac` |
| 3-1d | episodes/SH-37/images/SH-37_3-1d_v01.png | `78e304b45e9cafcc904a1e8d6f6585d487e6682e65e72a50cdb891d351c365c9` |
| 3-1e | episodes/SH-37/images/SH-37_3-1e_v01.png | `a5fabfc0486775847fce3e7c8dafe2c2b07a59e3f4ff62e2ae0a817125abac8e` |
| 3-1f | episodes/SH-37/images/SH-37_3-1f_v01.png | `616422d1ac1c75f3fe1ef5ea42462808b2dc6de07207064ab136fe7783f27a66` |
| 4-1a | episodes/SH-37/images/SH-37_4-1a_v02.png | `8e9acb6f13932b8eb40fa4a1772f403bad0efce38cc06bab7c06ac943f15ded7` |
| 4-1b | episodes/SH-37/images/SH-37_4-1b_v01.png | `d2f9b04c33e98c52a3cae003571894057649c19c09afda080fa08e6c082b8f19` |
| 4-1c | episodes/SH-37/images/SH-37_4-1c_v01.png | `e89dffeaddb29f90723414e6ab93052da60142cc334dd551c7c2a2e6bb7f580c` |
| 5-1a | episodes/SH-37/images/SH-37_5-1a_v01.png | `b3100cc63c09a9583837d79a9f2bc0dc9fad8596778310482144978b8355d12e` |
| 5-1b | episodes/SH-37/images/SH-37_5-1b_v01.png | `1c40217b9b13c986712ebe5aa42a1da5f6e1570eab5b6f12051533b236657064` |
| 5-1c | episodes/SH-37/images/SH-37_5-1c_v01.png | `85511ce282dd05a878377d2759726a0b339d12cd8ab01dd324934b54fe62e3ce` |
| 5-1d | episodes/SH-37/images/SH-37_5-1d_v01.png | `c2581520b3acea4d9eccc542f86a90620419ab70e23919573d98ab3814e31f6d` |
| 5-1e | episodes/SH-37/images/SH-37_5-1e_v01.png | `ac7935ceb079ff8524cd386db814281e9713808f7bb7da8ea96b91da78e86814` |

- reviewed_at: 2026-11-07T05:16:53.430301+09:00

## 승인 ② 확정

- 2026-11-07 사용자 “이걸로 확정하자!” — 모아 보기 v03 전체 18장 승인 ②. 2-1b v02·3-1a v03·3-1b v02 포함, 나머지 15장·기존 승인 썸네일 v02 유지. 고지한 재구성 범위 유지. 검수 생략 아님.
- 승인 기록 qa/user-image-approval-v03.json. 숏 18개·image·consistency pass. handoff는 별도 4단계 pending, 지문은 그때 채움.
- 신규 라이브러리 승격 없음(기존 LIB-J15-HWANG 공유 재사용).
- 비현행 image/motion 프롬프트 12개 삭제. 이미지·원본·실패본·기준·모아 보기는 보존.
