# SH-49 이미지 생성 기록

## 2026-11-26 · 기준 시트 v01

- 도구 · Codex 내장 ImageGen
- 프롬프트 · `prompts/SH-49_reference-sheet_v01.txt` · SHA256 `b0c05d35688f74f3aa3559e9b711b60e03b7d4636efe2bbaf54b004c4080932f`
- 이미지 · `images/rejected/SH-49_REF-SUKJONG_v01.png` · 1774×887 원본 · SHA256 `81201e393a6c5db2f98e717a9c04bd71feb59a477d313811a525d704af447cdc`
- 생성 도구 원본 · `~/.codex/generated_images/01a216ef-2d9e-7223-8a0e-f11972d88fdf/exec-36f9d98a-eeb3-4274-ae8f-836c87651b78.png`
- 점검 · SH-41 승인 시트에서 파생했다. 두 연령 모두 설정 나이보다 성숙하게 보여 제외했다.

## 2026-11-26 · 기준 시트 v02

- 도구 · Codex 내장 ImageGen
- 프롬프트 · `prompts/SH-49_reference-sheet_v02.txt` · SHA256 `d7233cb11424da0920db78c3f6f3b15e4b89ec0e51edc405ec7ef2c09f9a5687`
- 이미지 · `images/refs/SH-49_REF-SUKJONG_v02.png` · 1774×887 원본 · SHA256 `e77d6c12d26d066d1b3f5806bff580c053e56e885183f4de6b468e585dbe8ab2`
- 생성 도구 원본 · `~/.codex/generated_images/01a216ef-2d9e-7223-8a0e-f11972d88fdf/exec-1f9ec6b7-efec-4f31-a35d-08fcf11a1980.png`
- 점검 · 왼쪽 1689년은 짧은 턱수염과 매끈한 눈가, 오른쪽 1703년은 조금 더 풍성한 짙은 수염과 눈가 주름으로 구분된다. 정면·3/4 모두 얼굴 골격, 익선관의 두 둥근 돌기, 대홍 곤룡포와 옥대가 이어진다. 사용자 승인 ① · 2026-11-26 사용자 “진행하자”.

## 장면 이미지 생성

- Codex 내장 ImageGen · 2026-11-26
- 장면 원본은 images/sources에 보관했다. 1080×1920 선택본은 중앙 크롭으로 비율을 맞추고 Lanczos로 리사이즈했다.
- 숙종 기준 시트는 해당 연령 절반을 잘라 첨부했다.
  - 1689년 · `images/refs/SH-49_REF-SUKJONG_1689_v02.png` · SHA256 `5609d68dc05d7fe449d06aa8c280e8612186b55aa2b93d5b810344e4e12ad941`
  - 1703년 · `images/refs/SH-49_REF-SUKJONG_1703_v02.png` · SHA256 `760514f7ad2d1b7c903f294a278bbd01eacc8218b64bb3b5b5c0e8a5557c1e66`

| 숏 | 생성 프롬프트 | 도구 출력 파일 | 로컬 원본 · SHA256 | 선택 이미지 · SHA256 |
|---|---|---|---|---|
| 1-1a v01 | `prompts/SH-49_1-1a_v01_image.txt` | `exec-73e013b9-7a9d-4b0e-8225-cbffced4cbfd.png` | `images/sources/SH-49_1-1a_v01_original.png` (941×1672) · `a8a2be30697a5914ecec4e542ed732c996e91daf093ca98a5e3ca5350a45566b` | `images/SH-49_1-1a_v01.png` · `fea135acfb3cc82c392fb78d62e7c89295749493aaf4dbd5a04235945ca69f4f` |
| 1-2a v01 | `prompts/SH-49_1-2a_v01_image.txt` | `exec-be40da02-9874-4117-8717-413e0a908b34.png` | `images/sources/SH-49_1-2a_v01_original.png` (941×1672) · `d168113927928c43504da0c3e347f4d32afad608d4786816591d132fd0610b9e` | `images/SH-49_1-2a_v01.png` · `631f5854dce5e6db1ba90fc47a98102a8a6e3eb0bed5e356b312e876f3e30501` |
| 1-3a v01 | `prompts/SH-49_1-3a_v01_image.txt` | `exec-529402fc-4846-4b56-88ce-6f7114a1d4dd.png` | `images/sources/SH-49_1-3a_v01_original.png` (941×1672) · `87efdd968c72e800fe2944bc30b4a701865fc5c7a572d59aa9c9c5644182db68` | `images/SH-49_1-3a_v01.png` · `4286f25d14f5c1f4a55f6940489bf4d429feebf4efc9c85d69ecb82a1447293f` |
| 1-4a v01 | `prompts/SH-49_1-4a_v01_image.txt` | `exec-a1804272-f783-4e2f-b1f1-3e2821a8b6a8.png` | `images/sources/SH-49_1-4a_v01_original.png` (941×1672) · `5b0c6d6ff36d148906b2719dbe6122cd6b7a2b588e8859838eb23cdb5e13e546` | `images/SH-49_1-4a_v01.png` · `22bb7a0740519bea8edf28d88fe2a4d9c8b31b810412bc092431567d32fbbf39` |
| 1-5a v01 | `prompts/SH-49_1-5a_v01_image.txt` | `exec-c1e2c234-5e5f-44ab-84e5-1b790e5b0e03.png` | `images/sources/SH-49_1-5a_v01_original.png` (941×1672) · `14b4abc29e4f6165b782ce127b6020518da02515d43eece3dab3c85883b89d1e` | `images/SH-49_1-5a_v01.png` · `8d2008fd85b4f0e25e679d0d75c2744c3757ba106f943731c3d46085478aa3f8` |
| 1-6a v01 | `prompts/SH-49_1-6a_v01_image.txt` | `exec-69acb6a3-5957-4e6c-b491-4d88e643f2c5.png` | `images/sources/SH-49_1-6a_v01_original.png` (941×1672) · `4d60b07754135c02fd00f044030fcf1b07476def99c25dd9e5c0db8a800e6b44` | `images/SH-49_1-6a_v01.png` · `7b688a33ba845941a9f71dbb7979d5f8ebc26c7b556174d65a1db99e35be8166` |
| 1-7a v01 | `prompts/SH-49_1-7a_v01_image.txt` | `exec-ff35b5fe-7841-431b-80a3-c28e00d7833b.png` | `images/sources/SH-49_1-7a_v01_original.png` (941×1672) · `0975e5571b0ad6359d34549c5e57a0d4853c790d28576363eecb17355d5621c4` | `images/SH-49_1-7a_v01.png` · `e28f225dd21b6eb0d67f1654eaa7f726c7318b0a2728f743ee3aa408e9ebfd5d` |
| 1-8a v01 | `prompts/SH-49_1-8a_v01_image.txt` | `exec-60f4ab7b-b1a6-48f9-a89e-4d1b0dc459b3.png` | `images/sources/SH-49_1-8a_v01_original.png` (941×1672) · `fb6074dde8647bc2fc6771286e3828293f7f9deaf0ed5a564940062ebd14acac` | `images/SH-49_1-8a_v01.png` · `e76a30ea22ca679d4945e662dadd216225e8e930f89acf603a6fd0a5a2c5fc86` |
| 2-1a v01 | `prompts/SH-49_2-1a_v01_image.txt` | `exec-6583adbb-5f9c-410f-9d45-9b47b7d7f2f5.png` | `images/sources/SH-49_2-1a_v01_original.png` (941×1672) · `b1dbf92b5eec666ea9e69e3b28131b541a2805f7007642204ace4175f5b6d25a` | `images/SH-49_2-1a_v01.png` · `9451ed7b9536a512c1210689dea8d023882cedb0c6ae82941182f43664d03bcf` |
| 2-2a v01 | `prompts/SH-49_2-2a_v01_image.txt` | `exec-c5991241-5835-4bb1-b900-796281eee93e.png` | `images/sources/SH-49_2-2a_v01_original.png` (941×1672) · `5a6f9c179076dd52d38ba220fcef86f13cc50bf9196bd38c59ae9a8cd83c77de` | `images/SH-49_2-2a_v01.png` · `bc958af8ecc77051df977166062f868768502e7e2a4544ad1179353381292387` |
| 2-3a v01 | `prompts/SH-49_2-3a_v01_image.txt` | `exec-71c390ac-38b2-47f1-9c86-d51c41385168.png` | `images/sources/SH-49_2-3a_v01_original.png` (941×1672) · `2aee756fa6a7d2493219ef8b0bf613cdaad7f106191109d7671c35656e680e8d` | `images/SH-49_2-3a_v01.png` · `7d2641633fddef8fef52536b2af12404c139f56ef0da63891a978469c7f511eb` |
| 2-4a v01 | `prompts/SH-49_2-4a_v01_image.txt` | `exec-d959a78d-f064-490e-8478-0c007a270fe5.png` | `images/sources/SH-49_2-4a_v01_original.png` (941×1672) · `230a9b09f0fed666aad1460ae4cdd368e9e4a59baef64d1434c0d83de53ff708` | `images/SH-49_2-4a_v01.png` · `bf222d3213ba4be61fa1c0e0e627e14711088766e5cc59040b250b7b1e352a76` |
| 3-1a v01 | `prompts/SH-49_3-1a_v01_image.txt` | `exec-14f89f99-e435-4b58-9f8b-b1da8199660e.png` | `images/sources/SH-49_3-1a_v01_original.png` (940×1672) · `3080f8295c6b789dae8aca9ccaf00c50932c689bc98e2f9cc8654653611249d6` | `images/SH-49_3-1a_v01.png` · `c1474aeed69b62e0a74bbb251c9f84f91cf4a35241c6d5015c44f2502d494840` |
| 3-2a v01 | `prompts/SH-49_3-2a_v01_image.txt` | `exec-ece4e06b-56aa-4944-aa9c-b809067db698.png` | `images/sources/SH-49_3-2a_v01_original.png` (941×1672) · `9449b6af420bc48834e60d3d0485e484e52821d789365fc91e741a244982810e` | `images/SH-49_3-2a_v01.png` · `dd7cc841ce74f34717b38ebd878b4a9a76689307f6d7b305f80f3f56838d8814` |
| 3-3a v01 | `prompts/SH-49_3-3a_v01_image.txt` | `exec-0bede397-0178-4594-b230-278c60e54df3.png` | `images/sources/SH-49_3-3a_v01_original.png` (941×1672) · `b27601acafdf717eb751ccadaa1b2ac6bcacb03b3d5a29ae6724bb46feed8861` | `images/SH-49_3-3a_v01.png` · `4280505581b503859a252fe88ee8d2ad69751f13dfd0fd6b5fc8dc8ed03fe0c4` |
| 3-4a v01 | `prompts/SH-49_3-4a_v01_image.txt` | `exec-efa84d37-3acd-4c5b-9915-f5f6a87002bf.png` | `images/sources/SH-49_3-4a_v01_original.png` (941×1672) · `056339b04ce59a761e47d8acc2e348dfc7dad9b3c4b05a8fe5893fdd75f2707f` | `images/SH-49_3-4a_v01.png` · `64e7391bf6b8c9b73f31e480eee51a0839e41b181bc04ea0fd020e6d957dedd2` |
| 3-5a v02 | `prompts/SH-49_3-5a_v02_image.txt` | `exec-81cc596d-1f82-408f-8256-52bb318ba7cd.png` | `images/sources/SH-49_3-5a_v02_original.png` (941×1672) · `bb47cadd3b53a37c8f5592b9cccce0833d317adee51e1358c30fbb3dc0cbe0a2` | `images/SH-49_3-5a_v02.png` · `069d087bfdf1cf74869f323753b5355bfc0725a56e1ab0aed827370ec7547b6f` |
| 3-6a v01 | `prompts/SH-49_3-6a_v01_image.txt` | `exec-6d3fe13d-5853-4790-b5e6-b04fb1413bc7.png` | `images/sources/SH-49_3-6a_v01_original.png` (941×1672) · `0e641c321c9614e5db1f1310dd54dd8307519e222f406179aadf293abe3ca4dd` | `images/SH-49_3-6a_v01.png` · `9c91d5a7c13fd1fd7af8d36a90cc1447aa826158b9314699a5f1a9fd40da58bc` |
| 4-1a v01 | `prompts/SH-49_4-1a_v01_image.txt` | `exec-3d878e62-778c-4d92-b4d2-87165396bcc7.png` | `images/sources/SH-49_4-1a_v01_original.png` (941×1672) · `770930057c4a693c3aa6798e36df98d383ea9962ceb9616ac5866ed91be7cb39` | `images/SH-49_4-1a_v01.png` · `ac5bd3f1acdb70efcd37b48f9f681b8d94df7dd6983ff74e75f20d349ed89f7e` |
| 4-2a v01 | `prompts/SH-49_4-2a_v01_image.txt` | `exec-00480d68-18ca-481e-9182-449e1bbe3a30.png` | `images/sources/SH-49_4-2a_v01_original.png` (941×1672) · `71fe0392fc284970b07acd7230b313dd4fda005e20cc53e77b819a3fe53bb809` | `images/SH-49_4-2a_v01.png` · `32e396d93e959c9a8740a3c6dc9b5271ac3f261031bdd4f4c3dc8acdb784edc8` |

### 3-5a 재생성
- v01의 궤안 위치가 덜 분명해 바닥 선과 책상 방향이 비교되는 각도로 v02를 만들었다. v02는 젊은 숙종의 1689년 기준 참조와 v01 장면을 사용했다.
- v01 선택본은 images/rejected/SH-49_3-5a_v01.png에 보존. 원본은 images/sources/SH-49_3-5a_v01_original.png에 보존.


## 2026-11-27 · 호통·구도 재작업 후보

- Codex 내장 ImageGen. 해당 연령의 승인 숙종 기준 이미지와 각 숏 v01을 참조했다. v02 원본(941×1672)을 보관하고 1080×1920 확인본을 만들었다.
- 후보 3숏은 승인 대기. 비교는 `images/SH-49_revision-comparison_v02.jpg`.

| 숏 | 생성 프롬프트 | 도구 출력 | 원본 SHA256 | 후보 SHA256 |
|---|---|---|---|---|
| 1-5a v02 | `prompts/SH-49_1-5a_v02_image.txt` | `exec-0491dcf0-898a-4605-9c73-a22f12ab0093.png` | `66009363c2b80f72e3c6616a7fb00ba1c1434b8243404e71cb9dbed0b878be0f` | `22302ed8e80fe7d58c43679d3d5fd2880abadafb7a2b4daf332ff9b904fd24fa` |
| 2-3a v02 | `prompts/SH-49_2-3a_v02_image.txt` | `exec-bc8e6179-196c-4d1e-ae3c-80906b8a594f.png` | `a056bb6c3fc1ef62a607dd434740c01ff7190a49d636d1651e5abe84280c03e8` | `3bd535d309e2e9edfb2b315421cb90cc235e16a4bd2285b0b590b30ad4684c69` |
| 3-3a v02 | `prompts/SH-49_3-3a_v02_image.txt` | `exec-5c28727b-19a9-461e-a58d-4b7b15a14389.png` | `9a236e42a4b6085b8ce758b7f7dd91b10f3795f2ad14e54d6520fe17d975263e` | `a7f2df32c3699dd10ec75faec1ded6984eb046b8882ce4dec7f6221312be63e6` |

## 2026-11-27 · 1-7a 감형 구도 후보

- Codex 내장 ImageGen. 1703년 승인 숙종 참조, 1-7a v01의 천막과 빛, 1-5a v01의 녹색 단령 관원을 참조했다.
- 프롬프트 · `prompts/SH-49_1-7a_v02_image.txt`. 도구 출력 · `exec-ee233ccd-11f0-4aa3-a1dd-000380237367.png`.
- 원본(941×1672) · `images/sources/SH-49_1-7a_v02_original.png` · SHA256 `d264d46ce4f476cd90a7eddae014b967c92f864000a9d5e99811f4dad76992ce`.
- 후보(1080×1920) · `images/SH-49_1-7a_v02.png` · SHA256 `8275b98ca5882a031eff8e02ff2c8acf0127aa03add2fc688e7d7170a6817b70`.
