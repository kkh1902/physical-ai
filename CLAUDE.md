# CLAUDE.md — physical-ai

## 프로젝트
- 오픈소스 로봇 8대를 2년(2026.12 ~ 2028.12) 안에 직접 만들고, 각 로봇을 우리 버전으로 개조한다.
- 목표: 조립 · 3D 설계/출력 · 회로 · 펌웨어 · 소프트웨어 · AI 학습을 모두 다루는 만능 로봇 엔지니어 + 로봇 콘텐츠 제작
- 상세 로드맵: ROADMAP.md
- 로드맵 아티팩트: https://claude.ai/artifact/GVW7usB2VJ4Vv9hARkr2px

| 단계 | 폴더 | 로봇 | 기간 |
|---|---|---|---|
| 1 | 01-so101 | SO-101 (로봇팔) | 2026.12 ~ 2027.02 |
| 2 | 02-lekiwi | LeKiwi → XLeRobot (이동 로봇 + 팔) | 2027.03 ~ 04 |
| 3 | 03-ruka | RUKA (다섯 손가락 손) | 2027.05 ~ 07 |
| 4 | 04-mini-pupper-2 | Mini Pupper 2 (로봇 개) | 2027.08 ~ 09 |
| 5 | 05-electronbot | ElectronBot (데스크톱 소셜 로봇) | 2027.10 ~ 12 |
| 6 | 06-jetracer | JetRacer + Jetson Orin Nano Super (자율주행) | 2028.01 ~ 03 |
| 7 | 07-flix | Flix (드론) | 2028.04 ~ 05 |
| 8 | 08-toddlerbot | ToddlerBot (휴머노이드) | 2028.06 ~ 11 |

현재 단계: **1단계 SO-101**

## 환경
- Windows + WSL (Ubuntu), 작업 폴더: ~/projects/physical-ai
- GPU: RTX 4060 Ti 8GB (큰 학습은 클라우드 GPU)
- 주요 도구: LeRobot, ROS 2, Hugging Face Hub, KiCad, FreeCAD (CAD 확정, 2026-12-15)
- USB 장치(모터 보드·웹캠)는 WSL 연결 설정(usbipd)이 필요할 수 있음

## 폴더 규칙
- 단계별 폴더(01~08)는 미리 만들어 두고, 작업은 현재 단계 폴더에서 한다
- 각 로봇 폴더: README.md(작업 일지) · links.md(포크·데이터셋 주소) · cad/ · electronics/ · firmware/ · software/
- 여러 로봇이 같이 쓰는 코드가 생기면 그때 common/ 를 만든다
- 원본 오픈소스는 GitHub 포크로 따로 두고, 이 레포에는 링크와 우리가 수정한 파일만 둔다

## 저장 위치 규칙
- 깃에 넣는 것: 코드, 문서, KiCad 파일, 직접 수정한 STL·STEP, BOM
- 설계는 FreeCAD 원본(.FCStd)과 STEP을 함께 저장한다 (툴을 바꿔도 쓰기 위해)
- 깃에 넣지 않는 것: 데이터셋·모델(→ Hugging Face Hub), 영상(→ 유튜브·클라우드), 빌드 결과(→ GitHub Releases)
- 50MB가 넘는 파일은 커밋하기 전에 먼저 물어볼 것
- 토큰·비밀번호는 절대 커밋하지 않는다 (.env 사용)

## 작업 방식
- 명령어를 실행하기 전에 무엇을 하는지 한 줄로 설명한다
- 설치·삭제·하드웨어 동작(모터 구동 등)은 실행 전에 확인을 받는다
- 작업이 끝나면 묻지 않고 커밋·푸시한다 (강제 푸시, 비밀 정보, 50MB 초과 파일은 제외)
- 공식 문서를 우선한다 (SO-101: https://huggingface.co/docs/lerobot/so101)
- 작업이 끝나면 해당 로봇 폴더 README.md 작업 일지에 기록한다 (날짜, 한 일, 막힌 점, 해결 방법)
- 실험 결과(데이터 수, 카메라, 학습 설정, 성공률)는 성공률 기록표에 남긴다
- 커밋 메시지는 한국어로, "[01-so101] 무엇을 했는지" 형식

## 답변 방식
- 한국어 존댓말, 결론 1줄 먼저, 표 위주, 설명은 짧게
- 모르는 것은 추측하지 말고 "확인 필요"로 표시한다
- 라이선스(판매 가능 여부)가 걸린 작업은 미리 알려준다
