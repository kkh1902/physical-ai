# 01-so101 — SO-101 로봇팔

- 기간: 2026.12 ~ 2027.02
- 공식 문서: https://huggingface.co/docs/lerobot/so101

## 문서 찾기

| 궁금한 것 | 문서 |
|---|---|
| 지금 할 일 | [plan/TODO.md](plan/TODO.md) |
| 주차별 일정 | [plan/SCHEDULE.md](plan/SCHEDULE.md) |
| 시연 명령 순서 | [software/DEMO.md](software/DEMO.md) |
| LeRobot 명령·코드 구조 | [software/README.md](software/README.md) |
| 볼 영상 / 본 영상 | [study/VIDEOS.md](study/VIDEOS.md) / [study/WATCHED.md](study/WATCHED.md) |
| 논문 | [study/PAPERS.md](study/PAPERS.md) |
| 부품 점검표 | [BOM.md](BOM.md) |
| 원본·포크 주소 | [links.md](links.md) |

## 설치 목록

[LeRobot 설치 문서](https://huggingface.co/docs/lerobot/installation) 기준 (2026-12-14 확인)

| 항목 | 용도 | 필요 시점 | 현재 PC |
|---|---|---|---|
| Python 3.12 이상 | 실행 환경 | 처음 | 3.12.3 |
| uv | 가상 환경 | 처음 | 0.13.5 |
| ffmpeg | 영상 처리 | 처음 | 6.1.1 |
| libevdev-dev, evdev | 키보드 입력 (WSL) | 처음 | 1.13.1, 2.0.0 |
| lerobot `[feetech]` | 모터 제어 | 조립·설정 | 0.7.1 |
| lerobot `[core_scripts]` | 캘리브레이션·기록·재생 | 조립·설정 | 0.7.1 |
| lerobot `[training]` | AI 학습 | 학습 | 없음 |
| usbipd-win (Windows) | USB를 WSL에 연결 | 조립·설정 | 5.3.0 |

## 작업 일지

| 날짜 | 한 일 | 막힌 점 | 해결 방법 |
|---|---|---|---|
| 2026-12-14 | git 저장소·폴더 구조 생성 | - | - |
| 2026-12-14 | 공식 자료 기준 BOM 정리 | 국내 가격 미확인 | 구매 전 확인 |
| 2026-12-14 | 브레인어스 SO-ARM101 풀 세트 주문 확인, BOM을 입고 점검표로 변경 | 옵션(DIY/완조립)·기어비 미확인 | 주문 내역·매뉴얼 확인 |
| 2026-12-14 | 하루 일과 반영한 주차별 일정(SCHEDULE.md) 작성 | 취침·주말·배송일 미확인 | 확인 후 일정 조정 |
| 2026-12-14 | 아침·출근용 시청 목록(VIDEOS.md) 작성 | 영상 길이·일부 주소 미확인 | 확인 후 보완 |
| 2026-12-15 | CAD를 FreeCAD로 확정, 할 일 표(TODO.md) 작성 | Fusion·SolidWorks 약관 일부 미확인 | 막히면 Fusion 개인용과 비교 |
| 2026-12-15 | 기기 사양 문서(SPECS.md) 작성 | 사양 대부분 미확인 | 확인 값 받아 채움 |
| 2026-12-15 | 노트북 사양 반영 (i7-1165G7, WSL RAM 3.8GiB, ffmpeg 없음) | Windows 전체 RAM·GPU 미확인 | Windows 쪽 명령어로 확인 |
| 2026-12-15 | 회사 컴퓨터 사양 반영 (Core Ultra 7 270K Plus, RAM 62GiB, RTX 5080 16GB) | 개인 프로젝트 사용 허용 여부 미확인 | 회사 규정 확인 |
| 2026-12-15 | 보유 웹캠(로지텍, 증정품) BOM에 기록 | 수량·모델 미확인 | 확인 후 보완 |
| 2026-12-15 | 보유 GoPro(HERO12로 이해) BOM에 기록 | 모델명 미확인 | 확인 후 보완 |
| 2026-12-15 | `common/` 폴더 생성 (scripts·configs·docs, 후에 drivers·utils 추가), 원격 작업 브랜치 main에 머지 확인 | Windows git 푸시 인증 실패 | WSL git으로 푸시 (로그인은 WSL에 있음) |
| 2026-12-15 | `video/` 폴더 생성 (plan·scripts·publish, 원본 raw·edit·out은 .gitignore) | - | - |
| 2026-12-15 | FreeCAD 무료·상업 이용 가능 확인 (LGPL-2.0-or-later, Aside CLI로 공식 사이트·위키 조회) | 위키 봇 확인 화면 | 몇 초 대기 후 재조회 |
| 2026-12-15 | FreeCAD 26.3.0 설치 (공식 GitHub 설치 파일, SHA-256 일치, 사용자 폴더 `AppData\Local\Programs\FreeCAD 26.3`), 첫 실행 설정: 한국어·mm 단위·CAD 네비게이션·밝은 테마 | 시작 메뉴 바로가기 미확인 | 확인 후 보완 |
| 2026-12-15 | Aside CLI(v1.26.1028.2335) 설치·로그인·`aside repl` 동작 확인 (Windows) | `aside host list` 403, WSL에서 호출 가능 여부 미확인 | 로컬 사용에는 영향 없음, WSL 호출은 확인 필요 |
| 2026-12-15 | 영상 편집 도구 조사 (CapCut·DaVinci Resolve 추천), ArtCraft 팀의 무료 오픈소스 Craft 앱(FilmCraft·PhotoCraft·ArtCraft 등) 확인, WSL ffmpeg 6.1.1 있음 확인 | 도구 후보 조사 완료, 실제 선택은 시험 후 결정 | FilmCraft로 먼저 시험, 안 맞으면 CapCut |
| 2026-12-15 | FilmCraft 0.21.1·PhotoCraft 0.24.6 설치 (공식 GitHub msi, SHA-256 일치, `AppData\Local\Programs\ArtCraft`), `filmcraft-cli`·`photocraft-cli` 동작 확인. CADCraft는 2D 제도용이라 3D 설계는 FreeCAD 유지 | 시작 메뉴 바로가기 미확인, GoPro HEVC 영상 재생·편집 성능 미확인 | GoPro 샘플로 가져오기→내보내기 시험 |
| 2026-12-15 | FilmCraft CLI 시험 편집 성공 (시험 영상 2개 가져오기→2클립 배치→h264 내보내기, 1080p 정확히 7초, 오디오 포함). 워크플로우를 video/WORKFLOW.md, 예제를 video/scripts/example_edit.jsonl에 저장 | PowerShell이 붙인 BOM 때문에 스크립트 오류, 노트북 내보내기 약 13fps(7초 영상에 16초) | BOM 없는 UTF-8로 저장. MCP 등록·GoPro 실영상은 다음에 시험 |
| 2026-12-15 | 보유 장비 목록을 INVENTORY.md로 정리 | 웹캠 수량·모델, 공구 보유 미확인 | 확인 후 보완 |
| 2026-12-15 | 공식 문서 조립 부분 읽음, 논문 목록(PAPERS.md) 작성 | 영상이 설명한 논문 미확인 | 영상 확인 후 보완 |
| 2026-12-15 | 포크 2개(lerobot, SO-ARM100) 존재 확인 (사용자 확인) | 이 세션에서 직접 조회 불가 | 필요 시 세션에 저장소 연결 |
| 2026-12-15 | CLAUDE.md 답변 방식을 "항상 간단하게 표로"로 강화 | - | - |
| 2026-12-15 | /physical 스킬 추가 (.claude/skills/physical) | - | - |
| 2026-12-15 | 관절 조립 영상(1~5번 관절) 시청 | 어느 영상까지 봤는지 불명확 | 사용자 확인 필요 |
| 2026-12-15 | 로봇 팔 세트와 아두이노 제품이 대구에서 배송 중 (INVENTORY.md 기록) | 도착일·아두이노 제품명 미확인 | 확인 후 보완 |
| 2026-12-15 | LeRobot 명령어 순서·코드 폴더 정리 (software/README.md) | 공식 문서 접속 불가로 옵션 미확인 | 문서 확인 후 보완 |
| 2026-12-15 | software 폴더 구조(scripts, configs, notes) 생성 | - | - |
| 2026-12-15 | common/, docs/ 폴더 생성 | - | - |
| 2026-12-15 | 폴더 구조 A안 우선 확정 (docs/STRUCTURE.md) | - | 문서가 늘면 A+ 검토 |
| 2026-12-15 | 노트북에 ffmpeg, lerobot(`~/lerobot-env`), usbipd 설치, 명령 실행 확인 | VSCode 터미널이 없는 Ubuntu-20.04를 열려고 함 | 기본 프로필을 Ubuntu-24.04로 변경 |
| 2026-12-15 | 작업 브랜치를 main에 머지 | common/README.md, CLAUDE.md 충돌 | 양쪽 내용을 모두 살려 합침 |
| 2026-12-15 | 공개 데이터(`lerobot/svla_so101_pickplace`) 에피소드 0 관찰, 관절 그래프 스크립트(software/scripts/plot_joints.py) 작성 | 관절 이름 뜻을 모름 | 사람 팔에 대응해 정리 |
| 2026-12-15 | 시연 준비: USB 연결 스크립트(software/scripts/connect_usb.sh), 명령 순서표(software/DEMO.md) 작성 | 보드가 없어 실제 연결은 미확인 | 도착 후 확인 |
| 2026-12-15 | LeLab 0.1.0 설치(`uv tool`), 화면 표시 확인. 시범 비교 스크립트(software/scripts/compare_episodes.py) 작성 | Windows에서 localhost:8000 접속 안 됨 | http://127.0.0.1:8000 으로 접속 |
| 2026-12-15 | 문서를 plan/(할 일·일정), study/(영상·논문)로 정리 | - | - |
| 2026-12-15 | 시뮬레이션은 MuJoCo로 시작하기로 결정 (Isaac Sim은 나중). MuJoCo 4.1.0(`~/mujoco-env`) 설치, 공식 SO-101 모델(`~/SO-ARM100`)을 화면에 띄움 | - | - |
| 2026-12-15 | 코드로 MuJoCo 속 SO-101 움직이기(software/scripts/mujoco_move.py) | 창을 닫을 때 오류로 종료되는 경우 있음 | 동작에는 영향 없음 |
| 2026-12-15 | ROS 2 Jazzy 설치 확인 (10월에 설치된 것) | talker → listener 메시지 전달 안 됨 | 미해결, SO-101 시연에는 불필요 |

## 성공률 기록표

| 날짜 | 작업 | 데이터 수 | 카메라 | 학습 설정 | 성공률 |
|---|---|---|---|---|---|
