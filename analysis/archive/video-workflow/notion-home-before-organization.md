## 제작 기준 · 2026-11-04 개선

<mention url="https://app.notion.com/p/40eaeb6ca5a981b89b1fc2ebe485f306">제작 운영 표준 · Codex Skills와 품질 게이트</mention>

<mention url="https://app.notion.com/p/40eaeb6ca5a981b8b3a0e6f89504d3af">영상제작 프롬프트 가이드 · 의자왕 결과물 기반</mention>

현재 운영 보드는 상태 기준이며, 검수·차단 대기열과 버전 목록을 추가했습니다. 버전별 검수는 실제 파일 해시에 연결하고, 무음 베이스 검수와 최종 배포를 구분합니다. 아래 기존 운영 기록은 보존하며, 최신 세부 기준은 위 두 문서를 따릅니다.

---

## 목적

한국사 유튜브 쇼츠 파이프라인. <b>쇼츠 1편 = DB 1행</b>으로 자료 수집부터 업로드까지 관리한다.

<database url="https://app.notion.com/p/e0d4a57c70b14812a2d1e5b2dcce66f6" data-source-url="collection://1064fba1-7b6f-4542-bede-d29337b7cf56" inline="false">
쇼츠 프로젝트
</database>

## 프로세스 (상태 순서)

자료 수집 → 사료검증 → 대본 작업중 → 대본 검수 → 영상 작업중 → 영상 수정 → 최종 검수 → 업로드완료 (별도: 보류)

## 역할

- <b>노션이</b>: 행 생성, 상태/단계/담당 갱신 (소스=상태)
- <b>그로기</b>: 조율·지시·주제·각도 논의(자료 수집)·최종 검수 판단
- <b>사료이</b>: 사료검증
- <b>대본이</b>: 대본 작업. 최종 대본 검수는 독립검수 역할이 담당
- <b>영상이</b>: 영상 작업·영상 수정

## 상태 → 단계·담당 매핑

| 상태 | 단계 | 담당 | 상태 그룹 |
| --- | --- | --- | --- |
| 자료 수집 | 기획 | 그로기 | to\_do |
| 사료검증 | 기획 | 사료이 | to\_do |
| 대본 작업중 | 대본 | 대본이 | in\_progress |
| 대본 검수 | 대본 | 독립검수 | in\_progress |
| 영상 작업중 | 영상 | 영상이 | in\_progress |
| 영상 수정 | 영상 | 영상이 | in\_progress |
| 최종 검수 | 최종확인 | 독립검수 | in\_progress |
| 업로드완료 | 배포 | 그로기 | complete |
| 보류 | 보류 | 그로기 | to\_do |

## 운영 규칙

- 진행 원본 = <b>상태</b>. <b>권장단계</b>는 상태에서 자동 계산한다. 기존 <b>단계</b>는 호환값으로 보존한다. 상태 변경 시 단계·담당역할·현재게이트·검수결과·차단사유·다음작업을 함께 갱신한다.
- complete 그룹은 <b>업로드완료</b>만. 최종 검수는 진행 중(in\_progress).
- 단계「최종확인」↔ 상태「최종 검수」.
- 테스트 행은 <b>테스트</b> 체크. 실제 운영 행은 체크 해제.
- 사료이는 <b>확정사실</b>(사료로 확인된 사실)과 <b>설화논쟁</b>(설화·논쟁·과장 가능성)을 구분해 기록, 출처는 <b>근거</b>에.
- ID는 SH-번호 형식, 일정은 <b>마감일</b>에.

## 뷰

- <b>제작 보드 · 상태</b>: 상태별 보드, 테스트 제외, 현재 게이트·판정·역할·다음 작업 표시
- <b>검수·차단 대기열</b>: 수정필요·확인불가 또는 차단사유가 있는 작업
- <b>운영 목록 · 버전</b>: 대본·영상·검수대상 버전과 권장단계·역할·다음 작업 비교

<page url="https://app.notion.com/p/40eaeb6ca5a981b89b1fc2ebe485f306">
제작 운영 표준 · Codex Skills와 품질 게이트
</page>

<page url="https://app.notion.com/p/40eaeb6ca5a981b8b3a0e6f89504d3af">
영상제작 프롬프트 가이드 · 의자왕 결과물 기반
</page>

<database url="https://app.notion.com/p/40eaeb6ca5a981689201cc674417927d" data-source-url="collection://1064fba1-7b6f-4542-bede-d29337b7cf56" inline="true"></database>

<database url="https://app.notion.com/p/40eaeb6ca5a9812fa8a5de8a8fa21e72" data-source-url="collection://1064fba1-7b6f-4542-bede-d29337b7cf56" inline="true"></database>
