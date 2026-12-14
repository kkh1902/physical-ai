# physical-ai

오픈소스 로봇 8대를 2년(2026.12 ~ 2028.12) 동안 직접 만들고, 각 로봇을 우리 버전으로 개조하는 기록입니다.

조립 · 3D 설계/출력 · 회로 · 펌웨어 · 소프트웨어 · AI 학습을 모두 다룹니다.

## 로드맵

| 단계 | 폴더 | 로봇 | 기간 |
|---|---|---|---|
| 1 | [01-so101](01-so101/) | SO-101 (로봇팔) | 2026.12 ~ 2027.02 |
| 2 | [02-lekiwi](02-lekiwi/) | LeKiwi → XLeRobot (이동 로봇 + 팔) | 2027.03 ~ 04 |
| 3 | [03-ruka](03-ruka/) | RUKA (다섯 손가락 손) | 2027.05 ~ 07 |
| 4 | [04-mini-pupper-2](04-mini-pupper-2/) | Mini Pupper 2 (로봇 개) | 2027.08 ~ 09 |
| 5 | [05-electronbot](05-electronbot/) | ElectronBot (데스크톱 소셜 로봇) | 2027.10 ~ 12 |
| 6 | [06-jetracer](06-jetracer/) | JetRacer + Jetson Orin Nano Super (자율주행) | 2028.01 ~ 03 |
| 7 | [07-flix](07-flix/) | Flix (드론) | 2028.04 ~ 05 |
| 8 | [08-toddlerbot](08-toddlerbot/) | ToddlerBot (휴머노이드) | 2028.06 ~ 11 |

현재 단계: **1단계 SO-101**

상세 일정·비용·라이선스는 [ROADMAP.md](ROADMAP.md)에 있습니다.

## 폴더 구성

각 로봇 폴더는 같은 구조를 씁니다.

| 항목 | 내용 |
|---|---|
| README.md | 작업 일지, 성공률 기록표 |
| links.md | 원본 오픈소스·포크·데이터셋 주소 |
| cad/ · electronics/ · firmware/ · software/ | 직접 수정한 파일 |

원본 오픈소스는 포크로 따로 두고, 여기에는 링크와 수정한 파일만 둡니다.
