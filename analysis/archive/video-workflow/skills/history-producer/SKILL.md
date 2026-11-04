---
name: history-producer
description: 역사 쇼츠 제작 전체를 조율하고 조사·대본·시각·영상·Notion 작업을 연결한다. 개별 자료 요약에는 적용하지 않는다.
---

# 제작 조율

프로젝트 루트의 AGENTS.md와 docs/제작_운영가이드.md를 읽는다.
- 사용자 요청 범위, 현재 편, 최신 잠금 버전, 필요한 산출물을 정한다. 기존 권한을 다시 묻지 않는다.
- 주제만 있으면 조사부터, 영상이 있으면 실제 파일 확보·해시·프레임 확인부터 시작한다.
- history-research → history-hook-script → history-video-prompts → history-video-qa → history-notion-publish 순서의 의존성을 따르되 필요한 단계만 실행한다.
- 제작 전체 실행에서는 독립 조사·고증·숏 작업을 역할별로 위임할 수 있다. 입력 버전과 출력 전용 경로를 주고 작성자·검수자를 분리한다. 최종 manifest와 Notion 쓰기는 직렬화한다.
- episodes/<ID>/manifest.json에 의미 컷과 생성 숏, 프레임, 출처, 참조를 연결한다. 예시는 episodes/SH-2/manifest.json이다.
- 구조 검사는 scripts/quality_gate.py, 영상 기술 검사는 scripts/probe_media.py로 실행한다. 초안 검사 통과와 최종 승인을 구분한다.
- 결과에는 완료한 파일·실제 확인·미실행·다음 작업을 적는다. 생성 도구 미연결 시 프롬프트 패키지를 납품하고 생성 완료로 보고하지 않는다.

