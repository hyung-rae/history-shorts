# SH-50 이미지 생성 기록

## 2026-11-29 · 기준 시트 v01
- 도구 · Codex 내장 ImageGen
- 프롬프트 · `prompts/SH-50_reference-sheet_v01.txt` · SHA256 `e2912346739e540c7b4fdfa4560103d0100ad2b48a447ca210707afd029e3011`
- TAEJONG · `images/refs/SH-50_REF-TAEJONG_v01.png` · 1536×1024 원본 · SHA256 `6cd50b56f259b7455846b0e600c52dd674ae48627346eadd1b8c0872fdb3a686` · 도구 출력 `exec-7cdb4b03-818d-4b32-ac55-048412977c36.png`
  - 점검 · 정면·¾ 모두 낮은 앞과 조금 높은 뒤가 구분된다. 작은 양각 두 개가 뒤에 붙어 보이고 얼굴과 수염의 연결이 유지된다. 사용자 확인 대기.
- SEJONG · `images/refs/SH-50_REF-SEJONG_v01.png` · 1536×1024 원본 · SHA256 `0db180bff831fdf40a7486c497a49514388f0ba3c3a66f374a423014fe632d2a` · 도구 출력 `exec-f85329bc-9de8-431e-a654-7eafb51d2cc0.png`
  - 점검 · 윗줄 대군·가운데 왕세자·아랫줄 상복. 정면·¾ 얼굴이 이어지며 사모의 옆 날개, 익선관의 위 날개, 삼베 상관이 구분된다. 사용자 확인 대기.
- 확인용 모아 보기 · `images/SH-50_reference-overview_v01.jpg`

## 2026-11-29 · 기준 시트 v02
- 사용자 요청 · 태종 익선관 양각은 조금 크게, 세종 익선관 양각은 조금 두껍게.
- 도구 · Codex 내장 ImageGen
- 프롬프트 · `prompts/SH-50_reference-sheet_v02.txt` · SHA256 `368c1f4d47d63a91649adfbdb671266865f8baacb1dcd90d754faecf2920eb41`
- TAEJONG · 입력 `images/refs/SH-50_REF-TAEJONG_v01.png` · 보정본 `images/refs/SH-50_REF-TAEJONG_v02.png` · 1536×1024 원본 · SHA256 `406e98bbc3c4b249816decfff732445bdd2c95ff078bb8cfa76940f845f2fc02` · 도구 출력 `exec-5abdc7dd-c0e4-4403-8324-50ad4921116d.png`
  - 점검 · 정면과 ¾에서 두 양각이 조금 커졌다. 뒤쪽 부착과 낮은 실루엣을 유지한다. 사용자 확인 대기.
- SEJONG · 입력 `images/refs/SH-50_REF-SEJONG_v01.png` · 보정본 `images/refs/SH-50_REF-SEJONG_v02.png` · 1536×1024 원본 · SHA256 `d8b5e1698242a8f7287ae707a30da0c06de3cd5b119da3b4f293031270c8526e` · 도구 출력 `exec-2ea50582-eb69-4d9c-a72c-52ba5c03dd60.png`
  - 점검 · 가운데 왕세자 차림에서 두 양각의 폭이 조금 넓어졌다. 위 대군의 사모와 아래 상복 차림이 구분된다. 사용자 확인 대기.
- 확인용 모아 보기 · `images/SH-50_reference-overview_v02.jpg`

## 2026-11-29 · 세종 기준 시트 v03

- 사용자 승인한 수정 방향 · 세종의 왕세자 익선관 양각은 v02 폭을 살리고 안쪽으로 휘어진 끝을 둥글게.
- 도구 · Codex 내장 ImageGen. 입력 `images/refs/SH-50_REF-SEJONG_v02.png`.
- 프롬프트 · `prompts/SH-50_reference-sejong_v03.txt` · SHA256 `16c05f1ed82506b35b67bbfaaff35fb1ac82a7641cbd8ce79806ee0a760ef4fe`.
- 보정본 · `images/refs/SH-50_REF-SEJONG_v03.png` · 1536×1024 원본 · SHA256 `523ce7d803cb8101e4a19e857aa1ef328f9cfd20e233187c4937291a7cd66edb` · 도구 출력 `exec-5d8d2a30-6058-45f7-9fa3-1f3539903829.png`.
- 점검 · 왕세자 차림 정면·¾ 확대 대조에서 끝의 안쪽 갈고리 형태가 사라지고 둥글게 보인다. 높이는 비슷하며 끝부분은 둥글어진 만큼 약간 더 넓어 보인다.
- 확인용 모아 보기 · 태종 v02와 세종 v03을 합친 `images/SH-50_reference-overview_v03.jpg`. 정면·¾ 전후 비교는 `images/SH-50_sejong-ikseongwan-comparison_v03.png`.

- 기준 시트 승인 ① · 2026-11-29 사용자 “진행하자”. 태종 v02 및 세종 v03 승인 기록과 세종 복식별 입력 해시를 manifest에 고정했다.

## 2026-11-29 · 장면 이미지 15숏

Codex 내장 ImageGen. 도구 출력은 원본 941×1672이며 원본 그대로 보존했다. 선택본은 중앙의 미세 크롭과 리사이즈로 1080×1920을 맞췄다.
세종은 각 숏에 해당하는 기준 시트의 복식 한 줄만 첨부했다. 위치와 실물 예가 확인되지 않은 궤·소반·실내 배치는 재구성이다.

| 숏 | 도구 출력 | 원본 · SHA256 | 이미지 프롬프트 · SHA256 | 선택본 · SHA256 | 실제로 첨부한 기준 이미지 |
|---|---|---|---|---|---|
| 1-1a v01 | `exec-b7690239-0c1e-45d2-86b3-6f7d245943d1.png` | `images/sources/SH-50_1-1a_v01_original.png` · `9ccf51b2e135b8514421139f1ddfe2004e6c8239a6bd578d343449d44d782251` | `prompts/SH-50_1-1a_v01_image.txt` · `97a0fc4f6c40822ddb3987a494d22f76c23f1d0d70a17ec554624143a6241967` | `images/SH-50_1-1a_v01.png` · `d29417a0f84931b94b93e28193457f12798a8c39254f2de4dc8c1ae391ee5371` | `SH-50_REF-TAEJONG_v02.png` |
| 1-2a v01 | `exec-9994286b-02d4-4156-99b3-254e15629324.png` | `images/sources/SH-50_1-2a_v01_original.png` · `4cdbff2d300c20c52cadc00db374cd2f8324d8d7d25d8d858b6abc86a69342a1` | `prompts/SH-50_1-2a_v01_image.txt` · `b2dbe9189f8e0bbf9731e8ec0ecd1bfaf11bf631d3cb9fbe29bea56fad994fdb` | `images/SH-50_1-2a_v01.png` · `398a8d9da0d4bd1d634b0157ac7a6d28c8f611590ab0423647653d2c0d986160` | 글 참조 |
| 2-1a v01 | `exec-c14d0a61-953b-4f81-8481-78baaae1d262.png` | `images/sources/SH-50_2-1a_v01_original.png` · `18869f67ee23c6ce41d8a933e514d52a5f0d72afe2f4595729bc8d2251b59d7e` | `prompts/SH-50_2-1a_v01_image.txt` · `d235681af0d7b30f13df3bf6e398e176254a27e6b66833d18036066b6c3bb86a` | `images/SH-50_2-1a_v01.png` · `287225e54c5383e4c99d1e273ec964ede49ef49af8b179818bb243277b1022b0` | `SH-50_REF-TAEJONG_v02.png` |
| 2-2a v01 | `exec-bedeb59c-7230-43bc-aca7-d9f0503ff1ee.png` | `images/sources/SH-50_2-2a_v01_original.png` · `9faea5327e5e82db3baa0dd6de37c942e4a8563e04cce0145fca9ea897f694c7` | `prompts/SH-50_2-2a_v01_image.txt` · `15948f83310dd5b4d0444e171f580ee5e1a626aec70b789aca1f5646ee0d67ce` | `images/SH-50_2-2a_v01.png` · `4ba162152508e66794798b404d9b98e84fead453fb325fa673a1fac11d3f21be` | `SH-50_REF-SEJONG_grand-prince_v03.png` |
| 3-1a v01 · 보정 전 | `exec-7ef483f0-dd7e-43c1-ad17-21f623ec16c7.png` | `images/sources/SH-50_3-1a_v01_original.png` · `e14d7ab050cdfd4d799561fee7471a5db34f4a8b80bf7b4bfe4dd4f7d53c6e87` | `prompts/SH-50_3-1a_v01_image.txt` · `b04b63ca52bdc0f8b57a0b81175136f411f88526ea381ed1215e7be016a0fd52` | 보정 입력으로 보존 | `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_grand-prince_v03.png` |
| 3-1a v02 | `exec-6d5b77f4-96bb-4147-bd2f-996269136ca4.png` | `images/sources/SH-50_3-1a_v02_original.png` · `fb05177fcbf9c8ee0a74d2f184aec0a24e631bf3caa71e31557ea6f6611fd432` | `prompts/SH-50_3-1a_v02_image.txt` · `8aa88fd822f947aeb9841ed319723aa679dad4d987253088a5216d83c71590ab` | `images/SH-50_3-1a_v02.png` · `23b5bf0250b639db9d292a581a3e5441d3516f59fd230cd019e759c9954f55f1` | `SH-50_3-1a_v01.png`, `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_grand-prince_v03.png` |
| 3-2a v01 | `exec-4910b2cc-f439-4747-8cb6-6e62add853f0.png` | `images/sources/SH-50_3-2a_v01_original.png` · `a2f9cc1b6efdb0e40281da51522d329c9c786300a4c5fc4eb05f60ea8f0cb914` | `prompts/SH-50_3-2a_v01_image.txt` · `e36a8e02db5a29ca16a71240f4b7d09e66c23e02b4bad069d9f97de0e66c4fe7` | `images/SH-50_3-2a_v01.png` · `8be864d8758ca6bdc927b84ded3300f247b24544f7331e482910c15f3de14c70` | `SH-50_REF-TAEJONG_v02.png` |
| 3-3a v01 · 보정 전 | `exec-9d03df7a-996b-4b00-8245-797b2fa8ba88.png` | `images/sources/SH-50_3-3a_v01_original.png` · `b35474a7227d6da97115de930d0da68d7bb65cea6863cf97c688d605cd3afb1f` | `prompts/SH-50_3-3a_v01_image.txt` · `4f3628535d327c21c501b8feb0e2f50706dd44dd8c1a83a5d95019946acf0296` | 보정 입력으로 보존 | `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_crown-prince_v03.png` |
| 3-3a v02 | `exec-8e01a506-d4c9-4b34-975c-4ba177b1e16f.png` | `images/sources/SH-50_3-3a_v02_original.png` · `eb530560f55905e4a29594b880402661a2683f96d73d42288af17539c135a53b` | `prompts/SH-50_3-3a_v02_image.txt` · `29d0968380519c349fe76831f9dec6a08bd619aaed6e2546a620e5b066d9a715` | `images/SH-50_3-3a_v02.png` · `3dfbb2ee3add99e9d9e696f2a99d9d4d9f24d8d579b472cf6635466ff0c0be22` | `SH-50_3-3a_v01.png`, `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_crown-prince_v03.png` |
| 4-1a v01 | `exec-c61e0ab0-88c0-424c-88a2-48bf3e417448.png` | `images/sources/SH-50_4-1a_v01_original.png` · `f0ad3712a0cfe1e319cc6c0192e0f45bc9dcf436c60ed749747078e6eac41409` | `prompts/SH-50_4-1a_v01_image.txt` · `41c7105be52e619d5d4dd238499628a07198f7f0c103ce50374fe6ac42a83f76` | `images/SH-50_4-1a_v01.png` · `94a8fa35c0d4d8c6bcbdb4a9a14b126a091050f59845d98692e84681920637d7` | `SH-50_REF-SEJONG_mourning_v03.png` |
| 4-2a v01 · 보정 전 | `exec-14fb0a25-e0be-4f40-a558-db2ae30d9325.png` | `images/sources/SH-50_4-2a_v01_original.png` · `200d626393125a0ea3c1a06c0a76d599beddbfe7f3db86e1cb16b04144968390` | `prompts/SH-50_4-2a_v01_image.txt` · `7dd8e5ead8ab78f44b4efa4d0ede857c330d6ffca54d69dfaadaa78bef6d6198` | 보정 입력으로 보존 | `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_mourning_v03.png` |
| 4-2a v02 | `exec-bc01c20d-fa7e-44a0-8968-cf1022cc1c63.png` | `images/sources/SH-50_4-2a_v02_original.png` · `eb9a2098404c759e35932b13a6ffb7671d4e7199d89c0cc092fd6f24532b708a` | `prompts/SH-50_4-2a_v02_image.txt` · `a2d56373373104a49c33242f9a2f23822b48971d9042a119adfe6d671abe1ecd` | `images/SH-50_4-2a_v02.png` · `20891224164537ff85e0b79285e0d51a32e03da3413ca9951ef17cb5cd84be94` | `SH-50_4-2a_v01.png`, `SH-50_REF-TAEJONG_v02.png`, `SH-50_REF-SEJONG_mourning_v03.png` |
| 5-1a v01 | `exec-c581f623-0876-4b6a-b3fc-884b182a998e.png` | `images/sources/SH-50_5-1a_v01_original.png` · `0557f3b3401483faa29ce823a8a96ff177cf6987d5fa394cca9bd21a813edda2` | `prompts/SH-50_5-1a_v01_image.txt` · `862443a8ac7831a41abfbb79494651e863e085e751c3c621b8c88d81590484da` | `images/SH-50_5-1a_v01.png` · `04c55af62d3b1b6e61115fcd20e9bc7421df11d10b893ad9a53ae48489fc0e69` | `SH-50_REF-SEJONG_mourning_v03.png` |
| 5-2a v01 | `exec-c0194c70-28f0-4efb-9d42-a9f96542adfa.png` | `images/sources/SH-50_5-2a_v01_original.png` · `d94ddd52627234346690a6f030b6edb04eb7add329720a902324708f8c3dcaa7` | `prompts/SH-50_5-2a_v01_image.txt` · `ec22d6c93a0c63f2b9df92153e5f3009f233bac3e84ac426593e86b7d97aa059` | `images/SH-50_5-2a_v01.png` · `89d12469c2776f25e93958a769ac5005f2bdcaacb1ee65541c08e540c4f00f16` | `SH-50_REF-SEJONG_mourning_v03.png` |
| 5-3a v01 | `exec-388ab5cc-1212-4107-9704-0fe4118d4b4c.png` | `images/sources/SH-50_5-3a_v01_original.png` · `43dabf1d8df51b461974f09382a4e37398c6b6064ec9a37317eaf9ebfd0126e9` | `prompts/SH-50_5-3a_v01_image.txt` · `8fbd81022fec5fe8edc5e8f63c34faf7e3bb1397617d3d8461c0135f5b9dccd4` | `images/SH-50_5-3a_v01.png` · `b0096282028654a71a5e99c941af591c6aefce104f00b688a43ec0246eb24ef8` | 글 참조 |
| 5-4a v01 | `exec-ada679cb-2704-49fe-9d2a-7fd404f73385.png` | `images/sources/SH-50_5-4a_v01_original.png` · `79abf8fa359c5a11adc90863d8da8d081a2ed9df574d8e38008ec2ea66df2fde` | `prompts/SH-50_5-4a_v01_image.txt` · `f02664f1ef6e9bf45011d4abe6d8c9ce4db1cd92b8d4a19065e41d0363080a09` | `images/SH-50_5-4a_v01.png` · `7bd946734752be7540b10fb7ff9015ec04c493b8a4cf0f878ec941ac33f2e755` | `SH-50_REF-SEJONG_mourning_v03.png` |
| 6-1a v01 | `exec-bbcd05a6-1f39-423d-9941-ed7794fc3f9e.png` | `images/sources/SH-50_6-1a_v01_original.png` · `b661a962d11ca0eae7beb1d8eb2949b92dab7e13b140eaf0033b1e4113952952` | `prompts/SH-50_6-1a_v01_image.txt` · `61f672276ad3750fe0faa6e46ef8352d47b7787f7cb6aad95ec21c73947dbcb4` | `images/SH-50_6-1a_v01.png` · `efa0fdab3113ee0605801244bddcad6896458927b8049c71c5fab8caf4f0f8b8` | `SH-50_REF-SEJONG_mourning_v03.png` |
| 6-2a v01 | `exec-ed0c317d-a45b-4204-b8d9-19859712aa41.png` | `images/sources/SH-50_6-2a_v01_original.png` · `3cf04131cca6b39e56975fc726324013b21b93886fbff76e3c4e6ff2afdaf579` | `prompts/SH-50_6-2a_v01_image.txt` · `7e4d620e187b4c6d4ff81b310fcfb10b8f8c8b79a76e1a45be9db1d6d9cb2b1b` | `images/SH-50_6-2a_v01.png` · `8be420fbd219285a2605e6047c4f06acce2c66f722deebc9fd9f63cc50ba8501` | 글 참조 |
