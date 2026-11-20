# History Shorts를 위한 Agentic Development 제안

> 이 문서는 도입 제안이다. 현행 운영 규칙과 실행 원본은 [AGENTS.md](AGENTS.md) 및 [docs/제작_운영가이드.md](docs/제작_운영가이드.md)이며, 이 문서만으로 역할·승인·검수 규칙을 변경하지 않는다.

History Shorts는 대본을 작성하고 이미지를 생성하는 단일 작업이 아니라, 여러 단계가 연결되고 반복되는 콘텐츠 제작 프로젝트다. 따라서 Agentic Development를 적용하기에 적합하다.

현재도 다음 기반을 갖추고 있다.

- Codex 중심의 개발·작업 환경
- Notion을 통한 콘텐츠와 작업 관리
- 대본 → 컷 구성 → 이미지 → 영상화 프롬프트 → 외부 영상 제작의 연결된 흐름
- SH-42, SH-43, SH-46 등 편별 작업 관리 경험
- `WORK_STATE.md`를 통한 진행 상태와 추가 작업 관리
- 이미지 생성 결과를 검토하고 수정하는 반복적 검수

목표는 AI에게 작업을 하나씩 요청하는 방식을 넘어, 여러 전문 Agent가 협업하는 콘텐츠 제작 시스템을 만드는 것이다.

## 1. Agentic Pipeline

### 현재 제작 프로세스

1. 역사 인물·사건 조사
2. 대본 작성
3. 9컷 스토리보드 구성
4. 컷별 이미지 생성
5. 이미지별 영상화 프롬프트 작성
6. 외부 플랫폼에서 영상 제작·편집
7. 최종 품질 검수
8. Notion 기록 및 작업 완료

현행 저장소의 실제 단계는 다음과 같이 대응한다.

| 현행 단계 | Agentic Pipeline에서의 중심 작업 |
| --- | --- |
| 1 대본 | 조사, 근거 정리, 대본 작성·검수, 사용자 확정 |
| 2 프롬프트 | 장면 구성, 컷·이미지·영상화 프롬프트 작성 |
| 3 이미지 | Codex 이미지 생성, 점검 기록, 사용자 장면 승인 |
| 4 인계 | 업로드 정보, 품질 게이트, 인계 패키지, Notion 이정표 갱신 |
| 5 게시 | 사용자의 외부 영상·업로드, 요청 시 최종본 회수·검사 |

```mermaid
flowchart TD
  H[Human Director: 주제·방향·최종 승인] --> O[Orchestrator Agent]
  O --> R[Research Agent]
  R --> S[Script Agent]
  S --> HG1{대본 승인}
  HG1 --> B[Storyboard Agent]
  B --> I[Image Agent: Codex 생성]
  I --> V[Visual QA Agent]
  V --> HG2{이미지 승인}
  HG2 --> M[Motion Agent]
  M --> F[Final QA & Publishing Agent]
  F --> N[Notion 이정표·인계]
  N --> U[사용자: 외부 영상·음성·업로드]
```

### 역할 구성

- **Human Director(사용자)**: 주제 선정, 방향 결정, 대본·이미지·최종 콘텐츠의 최종 승인.
- **Orchestrator Agent**: 작업 분배, 의존성·상태 관리, 승인 대기, 결과 통합.
- **Research Agent**: 역사적 사실과 근거 조사.
- **Script Agent**: 내레이션과 대본 작성.
- **Storyboard Agent**: 9컷 장면 구성과 이미지·영상화 프롬프트의 구조화.
- **Image Agent**: 기준·장면 이미지 생성과 수정. 현행 규칙상 생성은 Codex가 맡는다.
- **Visual QA Agent**: 이미지 품질과 일관성 점검.
- **Motion Agent**: 각 이미지에 맞는 작은 동작과 카메라의 영상화 프롬프트 작성.
- **Final QA & Publishing Agent**: 최종 결과 확인, 인계 자료·Notion 이정표 정리. 실제 영상 생성·편집·음성·업로드는 사용자 외부 도구의 역할이다.

모든 Agent를 독립적으로 늘리는 것이 목적은 아니다. Orchestrator는 작업의 순서와 흐름을 관리하고, 전문 Agent는 정의된 책임에 집중한다.

## 2. 전문 Agent의 책임

### Research Agent — 자동화 적합도 높음

- 인물의 생애와 주요 사건 조사
- 사건의 연도와 시대 배경 확인
- 역사적 사실, 연구 추정, 편집 해석, 야사·설화의 구분
- 참고 자료와 출처 정리
- 대본에 사용할 핵심 사건 추출 및 claim 연결

출처가 불분명한 정보를 사실처럼 대본에 넣지 않도록 하는 역할이 특히 중요하다.

### Script Agent — 자동화 적합도 높음

- 초반 3초 후킹 구성
- 이야기 전개와 갈등 구조 설계
- 내레이션 대본 작성
- 영상 길이에 맞춘 분량 조절
- 마지막 반전 또는 여운 구성

역사 사실을 나열하는 것이 아니라 시청 지속 시간을 고려한다. 사용자에게 “이걸로 반영” 받은 문구는 임의로 윤문하지 않으며, 확정 전후 변경점은 프로젝트의 대본 학습 기록에 남긴다.

### Storyboard Agent — 자동화 적합도 높음

대본을 9개 장면으로 분리하고 후속 작업에 필요한 정보를 구조화한다.

| 항목 | 예시 |
| --- | --- |
| Cut ID | 1-1a |
| 장면 설명 | 인물의 등장 |
| 등장인물 | 인목대비 |
| 장소 | 궁궐 내부 |
| 감정 | 긴장감 |
| 카메라 | Medium Shot |
| 이미지 프롬프트 | 이미지 생성용 시작 상태 |
| 영상화 프롬프트 | 작은 동작·카메라·보존 조건 |

### Image Agent — 사람 승인 필요

이미지 생성과 수정에 집중한다. 이 단계에서는 실패 원인을 분석하고 수정 지침을 축적해야 한다.

SH-46에서 관찰된 유형의 문제는 다음과 같다.

- 모자 위치가 너무 낮게 생성됨
- 손과 손목 연결이 부자연스러움
- 손을 억지로 가리기보다 자연스럽게 보이도록 수정할 필요

무조건 재생성하는 대신 원인을 분석해 프롬프트와 검수 기준에 반영한다. 장면 이미지는 Codex만 생성하며, 기준 이미지는 2개 이상 장면에 나오는 인물에게만 만든다. 최종 이미지 승인권은 사용자에게 둔다.

### Visual QA Agent — 자동화 적합도 높음

- 손가락·손목 형태
- 얼굴과 신체 비율
- 의상·장신구의 일관성
- 인물 자세와 표정
- 배경과 시대 고증
- 컷별 이미지 스타일 일관성

판정은 `PASS`(다음 단계 진행), `REVISION`(수정 프롬프트 후 재검수), `REJECT`(재작업 필요)로 분류할 수 있다. 다만 자동 검수는 보조 수단이며, 실제 자료를 본 점검과 사용자 승인을 대체하지 않는다.

### Motion Agent

- 카메라 줌 인·아웃
- 인물의 시선·표정 변화
- 옷과 머리카락의 자연스러운 움직임
- 주변 환경의 움직임
- 장면별 모션 강도 설정

이미지와 영상화 프롬프트만 제공한다. 실제 영상 제작과 편집은 현행 역할 경계대로 사용자가 외부 도구에서 수행한다.

## 3. 경험을 축적하는 Knowledge Base

Agentic 시스템의 핵심은 Agent 수가 아니라, 이전 작업의 문제와 해결책을 다음 작업에서 활용하는 능력이다. SH-42부터 SH-46까지의 이미지 수정·검수 경험은 프로젝트 지식으로 축적되어야 한다.

### 제안 구조와 현행 구조의 대응

아래는 개념 구조다. 새 최상위 `knowledge/`, `skills/`, `agents/`, `projects/` 폴더를 즉시 만들자는 뜻이 아니다. 현재 저장소에서는 `docs/production/`, `library/`, `.agents/skills/`, `episodes/`가 각각 같은 역할을 수행한다.

```text
history-shorts/
├── AGENTS.md                         # 모든 Agent의 공통 규칙
├── docs/production/                   # production guide, style, lessons
│   ├── common_시각기준.md
│   ├── 이미지_수정_학습.md
│   ├── 대본_수정_학습.md
│   └── ...
├── library/                           # 승인 기준 이미지·시대별 고증
├── .agents/skills/                    # 조사·대본·이미지·QA 등 작업 방법
├── episodes/
│   └── SH-47/
│       ├── WORK_STATE.md
│       ├── script.md
│       ├── storyboard.md
│       ├── image-prompts/
│       ├── images/
│       ├── motion-prompts/
│       └── qa-report.md
└── (향후 선택) agents/                # Orchestrator·전문 Agent 역할 명세
```

원래 제안에서의 각 지식 항목은 다음 목적을 가진다.

| 지식 항목 | 역할 | 현행 우선 위치 |
| --- | --- | --- |
| `AGENTS.md` | 모든 Agent가 따를 프로젝트 규칙 | `AGENTS.md` |
| production guide | 콘텐츠 제작 전체 가이드 | `docs/제작_운영가이드.md` |
| image style guide | 이미지 스타일·연출 기준 | `docs/production/common_시각기준.md`, `standards/` |
| character guide | 인물 외형·복식 기준 | `library/refs/`, `library/eras/` |
| anatomy/pose/costume rules | 이미지 QA 기준 | 이미지 QA 스킬·시각 기준 |
| failure cases | 생성 실패 사례와 해결책 | `docs/production/이미지_수정_학습.md` |
| lessons learned | 이전 편의 개선점 | 대본·이미지 수정 학습 문서 |
| `WORK_STATE.md` | 편별 진행·승인·다음 작업 | `episodes/<ID>/WORK_STATE.md` |

특히 실패 사례가 중요하다.

```md
## Image Failure Case

### Issue
인물의 손목과 손이 분리되어 생성됨.

### Cause
손을 가리도록 지시했으나 손목과 팔의 연결 관계가 불명확해짐.

### Solution
- 손을 자연스럽게 노출하도록 지시
- 손목과 팔의 연결 구조 명시
- 불필요한 가림 표현 제거

### Rule
손을 가리는 방식으로 오류를 회피하지 않는다.
자연스러운 신체 구조를 우선한다.
```

이 기록은 다음 이미지 생성에서 참고되는 규칙이 된다. 단순 프롬프트 개선이 아니라, 프로젝트가 경험을 축적하는 구조다.

### `WORK_STATE.md`를 작업의 중심으로 사용

`WORK_STATE.md`를 다음과 같이 발전시킬 수 있다.

```md
# SH-47 WORK STATE

## Current Status
IMAGE_REVIEW

## Production Progress

- [x] Historical Research
- [x] Script
- [x] Storyboard
- [x] Image Generation
- [ ] Image Review
- [ ] Motion Prompt
- [ ] Final QA
- [ ] Notion Sync

## Approved Assets

| Cut | Version | Status |
| --- | --- | --- |
| 1-1a | v02 | APPROVED |
| 2-1a | v03 | APPROVED |
| 3-1a | v01 | REVIEW |

## Pending Issues

- 3-1a: 손가락 형태 확인 필요

## Lessons Learned

- 기존 인물 외형 유지
- 손을 억지로 가리지 않도록 주의

## Next Action

Visual QA Agent가 3-1a 검수 진행
```

이 구조는 Orchestrator의 현재 위치 파악, 중단 후 재개, 승인 자산의 실수로 인한 덮어쓰기 방지, 다른 Agent로의 안전한 인계를 지원한다. `APPROVED` 자산은 사용자가 다시 승인하지 않는 한 자동 변경하지 않는 규칙이 필요하다.

## 4. Codex 기능 매핑

Codex 중심 환경에서는 새 플랫폼보다 Codex 기능을 활용하는 것이 우선이다.

| 구성 요소 | 질문 | History Shorts 적용 |
| --- | --- | --- |
| Orchestrator | 누가 흐름을 관리하는가? | `AGENTS.md`와 `WORK_STATE.md`를 읽고 단계·의존성·승인을 관리 |
| Skills | 어떻게 작업하는가? | 조사, 대본, 장면 구성, 이미지 생성·QA, 영상화 프롬프트, Notion 기록 방법 |
| Subagents | 누가 전문 작업을 수행하는가? | 조사, 대본, 이미지, QA의 분리된 역할. 필요할 때만 병렬화 |
| Hooks | 언제 검사하는가? | 작업 전 가이드 확인, 단계 전환 시 상태·품질 게이트 검증 |
| MCP | 어떤 외부 도구를 쓰는가? | 프로젝트 전용 Notion 연결 및 필요 외부 도구 접근 |
| Project Knowledge | 무엇을 기억하는가? | Notion, Markdown, 이미지 레퍼런스, 작업 이력 |

설계 원칙은 명확하다. **Skill은 작업 방법을 정의하고, Subagent는 그 작업을 수행하는 역할이다.** 예를 들어 Image QA Skill이 검수 기준과 절차를 정의하면 Visual QA Agent가 이를 활용해 실제 이미지를 검수한다.

현행 훅은 이미 SessionStart·Stop의 공정 검사 요약과 Notion 상태 전환 전 검증을 제공한다. 새 훅은 명령마다 실행하는 방식보다, 이 품질 게이트와 호환되는 단계 전환 검증으로 한정해야 한다. Notion은 상세 원본이 아니라 제작상태 이정표를 보여 주는 상태판으로 유지한다.

## 5. SH-47 예시 워크플로

사용자는 다음과 같이 요청할 수 있다.

> “SH-47 제작을 시작해 줘. 기존 History Shorts 제작 가이드를 참고하고, 역사 조사부터 대본, 9컷 구성, 이미지 생성, 검수 및 영상화 프롬프트까지 진행해 줘. 각 단계가 끝나면 결과를 검증하고, 승인이 필요한 단계에서는 나에게 확인받아.”

Orchestrator의 실행 흐름은 다음과 같다.

1. **프로젝트 초기화**: SH-47 폴더 생성, 가이드와 기존 편 분석.
2. **Research Agent 실행**: 역사 자료 조사와 근거 정리.
3. **Script Agent 실행**: 대본 작성과 사료 검수.
4. **사용자 승인**: 대본 확정.
5. **Storyboard Agent 실행**: 9컷 구성과 장면별 프롬프트 작성.
6. **Image Agent 실행**: 공통 캐릭터 기준을 확정한 뒤 장면 이미지 작업. 생성은 Codex가 수행.
7. **Visual QA Agent 실행**: 이미지 검수와 필요한 수정 반복.
8. **사용자 승인**: 기준·장면 이미지 확정.
9. **Motion Agent 실행**: 컷별 영상화 프롬프트 작성.
10. **Final QA & Notion Sync**: 결과물 정리, 단계별 품질 게이트, 인계 자료 생성, 이정표 상태 갱신.

모든 작업을 한꺼번에 병렬 실행하면 안 된다. 대본 확정 전 이미지 생성을 시작하면 수정이 중복될 수 있다. 적절한 병렬화는 다음과 같다.

- 여러 출처의 역사 자료 병렬 조사
- 캐릭터와 스타일 확정 뒤 컷별 이미지 병렬 생성
- 서로 다른 컷의 이미지 병렬 검수
- 마지막에는 전체 결과를 통합 검수

## 6. Human Approval Gates

자동화의 경계를 명확히 해야 한다. 역사 고증, 대본의 재미, 이미지의 자연스러움은 사람의 판단이 중요하다.

| 게이트 | 사용자 결정 | 자동화할 수 있는 보조 작업 |
| --- | --- | --- |
| 기획 | 주제와 방향 | 후보 조사·정리 |
| 1 대본 | 대본 문구 확정 | 근거 조사, claim 연결, 형식·사료 검사 |
| 2 프롬프트 | 장면 구성 확인 | 컷 구조화, 프롬프트 초안 |
| 3 이미지 | 기준 이미지 승인, 장면 이미지 승인 | 생성 요청 정리, QA 판정·수정안 |
| 4 인계 | 필요 시 검수 waived 결정 | 품질 게이트, 인계 패키지·Notion 이정표 준비 |
| 5 게시 | 외부 영상·업로드 결정 | 요청 시 최종본 회수·final 검사 |

검수 waived는 사용자만 결정할 수 있으며, 결정자·근거와 미확인 범위를 기록해야 한다. AI는 임의로 건너뛰지 않는다.

## 7. 단계적 도입

처음부터 모든 것을 자동화하면 관리 복잡성이 커질 수 있다. 다음 3단계 도입을 권장한다.

### Phase 1. Agent 기반 구축 — 우선 진행

목표는 현재 제작 프로세스를 Agent가 수행할 수 있도록 구조화하는 것이다.

- 공통 규칙과 제작 가이드의 역할을 명확히 유지
- 조사·대본·장면 구성·이미지·QA 관련 Skills 6~7개 정리
- Research / Script / Storyboard / Image / QA 역할 명세
- `WORK_STATE.md` 표준화
- SH-47에 시범 적용

### Phase 2. Workflow 자동화

목표는 작업 간 연결과 검증 자동화다.

- Orchestrator 도입
- 단계별 실행과 승인 대기
- Hooks를 통한 작업 상태 검증
- 이미지 QA 결과에 따른 수정 반복
- Notion MCP 연동

### Phase 3. Self-improving Pipeline

목표는 제작 경험이 다음 콘텐츠 품질 개선으로 이어지는 구조다.

- 실패 사례 자동 수집
- 반복 수정 패턴 분석
- 이미지 프롬프트 개선 규칙 축적
- 편별 제작 시간과 수정 횟수 분석
- 제작 품질 평가와 가이드 개선 제안

## 8. 운영 원칙

### 무조건 자동화하지 않기

AI는 작업을 수행하지만, 사용자가 승인해야 하는 지점을 명확히 구분한다. 역사적 고증, 대본의 재미, 이미지의 자연스러움은 사람의 판단을 필요로 한다.

### 결과물뿐 아니라 제작 과정도 관리하기

이미지를 확정하는 데 그치지 않고, 사용 프롬프트·발생 문제·수정 횟수·확정 근거를 기록한다. 그래야 다음 콘텐츠에서 같은 실수를 줄일 수 있다.

### Notion과 로컬 프로젝트의 역할 구분

| 시스템 | 역할 |
| --- | --- |
| Codex | 실제 작업 수행과 Agent 오케스트레이션, 이미지 생성 |
| 로컬 프로젝트 | 프롬프트, 이미지, 대본, 상태, QA 기록의 원본 |
| Notion | 콘텐츠 제작 현황, 최종 관리 정보, 이정표 상태판 |

Notion은 결과물 저장소가 아니라 전체 제작 현황을 확인하는 대시보드로 활용한다.

## 9. 권장 목표 아키텍처

지금 별도 Agent 플랫폼을 개발하거나 LangGraph를 도입할 필요는 없다. 우선 Codex의 Skills, 필요 시 Subagents, Hooks를 중심으로 구축하고, 실제로 복잡한 상태 관리·분기 처리가 필요해진 시점에 LangGraph 같은 별도 오케스트레이션 프레임워크를 검토한다.

```mermaid
flowchart LR
  CM[Content Manager\n콘텐츠·작업 현황] --> AO[Agent Orchestrator\n작업 분배·진행 관리]
  KB[Knowledge Base\n제작 노하우·레퍼런스] --> AO
  AO --> QC[Quality Control\n콘텐츠·이미지 품질]
  QC --> HA[Human Approval\n역사 사실·대본·이미지·최종 콘텐츠]
  HA --> AO
```

궁극적으로는 콘텐츠 주제만 정하면 조사부터 제작 가이드와 검수까지 AI Agent들이 진행하고, 사람은 중요한 의사결정과 최종 영상 제작에 집중하는 **History Shorts AI Studio**, 즉 Agentic Content Production System을 만드는 것이다.

## 10. 후속 설계 산출물

Phase 1을 실제 구현하기 전에는 기존 History Shorts 구조와 제작 가이드를 먼저 분석하고, 현재 구조를 최대한 유지하는 설계를 만든다. 우선 산출물은 다음과 같다.

1. `AGENT_ARCHITECTURE.md` — 전체 Agent 구성과 역할
2. `AGENT_WORKFLOW.md` — 콘텐츠 제작 전체 실행 흐름
3. `AGENT_RULES.md` — Agent별 작업 규칙과 승인 정책
4. `SKILL_PLAN.md` — 필요한 Skills와 담당 업무
5. `SUBAGENT_PLAN.md` — 전문 Agent 구성과 협업 관계
6. `KNOWLEDGE_BASE.md` — 기존 SH 프로젝트에서 축적한 노하우와 실패 사례

의자왕 프로토타입에서 시작해 SH-42~SH-46까지 축적한 제작 경험을 설계에 반영한다. 그 결과는 단순 AI 활용을 넘어, 운영 가능한 Agentic 콘텐츠 제작 파이프라인이 된다.
