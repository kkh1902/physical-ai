# 로봇 개발 로드맵 (상세)

> 기준일: 2026-12-14 / 원본: [로봇 개발 로드맵 아티팩트](https://claude.ai/artifact/GVW7usB2VJ4Vv9hARkr2px) / 목표: 2028년 12월까지 오픈소스 로봇 8대를 직접 만들고 우리 버전으로 개조, 만능 로봇 엔지니어 + 로봇 콘텐츠

**선택 기준:** 1순위 콘텐츠가 되는가 → 2순위 직접 공부할 수 있는가 → 3D 프린터로 만들 수 있는가 → 가격

## 1. 확정 로봇 8대 요약

| 단계 | 로봇 | 분류 | 3D 출력 | 상태 | 비용(환산) |
|---|---|---|---|---|---|
| 1 | SO-101 | 로봇팔 · Robot Arm | 가능 | 확정 · 배송 중 | 약 38.4만 원 |
| 2 | LeKiwi | 이동 로봇 + 팔 · Mobile Manipulator | 가능 | 확정 · 추후 XLeRobot | 약 23.7만 원 |
| 3 | RUKA | 다섯 손가락 로봇 손 · Robot Hand | 가능 | 확정 | 약 172.3만 원 이하 |
| 4 | Mini Pupper 2 | 로봇 개 · Quadruped | 가능 | 확정 | 약 80.2만 원 |
| 5 | ElectronBot | 데스크톱 소셜 로봇 · Social Robot | 가능 | 확정 | 약 10만~16만 원 이상 |
| 6 | JetRacer + Jetson Orin Nano Super | 자율주행 RC카 · Autonomous RC Car | 가능 | 확정 | 약 75만~92만 원 |
| 7 | Flix | 드론 · Drone (Quadcopter) | 가능 | 확정 | 약 10만~15만 원 (추정) |
| 8 | ToddlerBot | 휴머노이드 · Humanoid | 가능 | 확정 | 약 570만~795만 원 |

## 2. 단계별 상세

고정된 팔 → 움직이는 팔 → 손 → 걷기 → 대화 → 주행 → 비행 → 전신 순으로 어려워집니다. 1~4단계 중에서 첫 교구 제품을 고를 수 있습니다. 각 카드의 근거와 공부 자료 링크를 함께 보세요.

### 1단계 · SO-101

| 항목 | 내용 |
|---|---|
| 분류 | 로봇팔 · Robot Arm |
| 3D 출력 | 가능 |
| 상태 | 확정 · 배송 중 |
| 비용(환산) | 약 38.4만 원 |
| 앞 단계에서 이어받는 것 | — |
| 배우는 것 | LeRobot, 모방학습, 조립·캘리브레이션 |
| 근거·주의 | LeRobot 공식 지원 로봇팔, Apache 2.0, LeRobot 논문(ICLR 2026) |
| 소스 | https://github.com/TheRobotStudio/SO-ARM100 |
| 문서 | https://huggingface.co/docs/lerobot |

### 2단계 · LeKiwi

| 항목 | 내용 |
|---|---|
| 분류 | 이동 로봇 + 팔 · Mobile Manipulator |
| 3D 출력 | 가능 |
| 상태 | 확정 · 추후 XLeRobot |
| 비용(환산) | 약 23.7만 원 |
| 앞 단계에서 이어받는 것 | SO-101 팔, Feetech 서보, LeRobot |
| 배우는 것 | 바퀴 이동, 라즈베리파이 |
| 근거·주의 | LeRobot 공식 지원, Apache 2.0, UIUC 학생 로봇 동아리 설계. 다음 단계: XLeRobot(양팔, SO-101 팔 1세트 추가) |
| 소스 | https://github.com/SIGRobotics-UIUC/LeKiwi |
| 문서 | https://github.com/SIGRobotics-UIUC/LeKiwi |

### 3단계 · RUKA

| 항목 | 내용 |
|---|---|
| 분류 | 다섯 손가락 로봇 손 · Robot Hand |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 172.3만 원 이하 |
| 앞 단계에서 이어받는 것 | 3D 프린팅, 팔 끝에 장착 |
| 배우는 것 | 힘줄(텐던) 구동, 손가락 제어, 원격조작 |
| 근거·주의 | 뉴욕대(NYU) 논문, 설계·조립 설명서·코드·데이터 공개 |
| 소스 | https://ruka-hand.github.io |
| 문서 | https://ruka-hand.github.io |

### 4단계 · Mini Pupper 2

| 항목 | 내용 |
|---|---|
| 분류 | 로봇 개 · Quadruped |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 80.2만 원 |
| 앞 단계에서 이어받는 것 | 3D 설계, 서보 제어 |
| 배우는 것 | 보행, ROS 2, SLAM·내비게이션 |
| 근거·주의 | 스탠퍼드 Pupper 기반, 2021년부터 교육용 판매, ROS 2 지원 |
| 소스 | https://github.com/mangdangroboticsclub/mini_pupper |
| 문서 | https://minipupperdocs.readthedocs.io/ |

### 5단계 · ElectronBot

| 항목 | 내용 |
|---|---|
| 분류 | 데스크톱 소셜 로봇 · Social Robot |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 10만~16만 원 이상 |
| 앞 단계에서 이어받는 것 | 3D 프린팅, 서보 제어 |
| 배우는 것 | PCB 4장 발주, STM32 펌웨어, 서보 개조, 6자유도 제어 |
| 근거·주의 | GitHub 별 약 9.6천, 하드웨어·펌웨어 전부 공개(GPL-3.0). 즈후이쥔(AgiBot 창업자) 개인 프로젝트, 2023년 1월 이후 업데이트 없음 |
| 소스 | https://github.com/peng-zhihui/ElectronBot |
| 문서 | https://maker-community.github.io/electronbot-doc/ |

### 6단계 · JetRacer + Jetson Orin Nano Super

| 항목 | 내용 |
|---|---|
| 분류 | 자율주행 RC카 · Autonomous RC Car |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 75만~92만 원 |
| 앞 단계에서 이어받는 것 | 카메라 학습, Jetson 보드는 휴머노이드 두뇌로 재사용 |
| 배우는 것 | NVIDIA 생태계(Jetson·JetPack), 카메라 인식, 주행 학습 |
| 근거·주의 | NVIDIA 공식 프로젝트, Orin Nano 이식 성공 사례 있음 (JetPack 6에서 I2C·카메라 오류 해결 필요) |
| 소스 | https://github.com/NVIDIA-AI-IOT/jetracer |
| 문서 | https://www.waveshare.com/wiki/JetRacer_AI_Kit |

### 7단계 · Flix

| 항목 | 내용 |
|---|---|
| 분류 | 드론 · Drone (Quadcopter) |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 10만~15만 원 (추정) |
| 앞 단계에서 이어받는 것 | 3D 프린팅, 납땜, Gazebo 시뮬레이션 |
| 배우는 것 | 비행 제어 코드 직접 작성(PID·IMU), ESP32 펌웨어, MAVLink |
| 근거·주의 | GitHub 별 약 2.4천, 프레임 전체 3D 출력(STL·STEP), 비행 영상 공개. 위치 제어는 개발 중. 저장소엔 라이선스 표시가 없고 Arduino Project Hub 페이지엔 CC BY-NC(비상업)로 표시돼 교구 판매 전 확인 필요. 공식 가격표 없음(부품을 따로 구매) — 해외 판매가로 낸 추정치, 조종기(LiteRadio 3 $32.99) 포함. 나중에 PX4를 배우려면 Aeroptera Lace(3D 출력 PX4 드론) |
| 소스 | https://github.com/okalachev/flix |
| 문서 | https://github.com/okalachev/flix |

### 8단계 · ToddlerBot

| 항목 | 내용 |
|---|---|
| 분류 | 휴머노이드 · Humanoid |
| 3D 출력 | 가능 |
| 상태 | 확정 |
| 비용(환산) | 약 570만~795만 원 |
| 앞 단계에서 이어받는 것 | 3D 프린팅, 원격조작·모방학습, 강화학습, Jetson |
| 배우는 것 | 전신 제어, 걷기 + 양손 조작, Sim-to-Real |
| 근거·주의 | 스탠퍼드 논문(CoRL 2025), 기체 전체 3D 출력, MIT 라이선스, 30자유도, Jetson Orin NX 탑재, 독립 복제 성공 사례 |
| 소스 | https://toddlerbot.github.io |
| 문서 | https://arxiv.org/abs/2502.00893 |

## 3. 1단계 SO-101 시작하기

공식 문서를 열어 두고 영상을 같이 보세요. 영상에는 명령어가 나오지 않고, 명령어는 문서에 있습니다. 조립은 기본 공구로 약 2~3시간 걸립니다.

| 자료 | 내용 | 링크 |
|---|---|---|
| SO-101 공식 문서 | 조립·설정 명령어와 영상이 함께 있는 메인 문서 | [열기](https://huggingface.co/docs/lerobot/so101) |
| LeRobot ACT 설명 영상 | AI 학습(모방학습) 단계, 공식 유튜브 | [열기](https://www.youtube.com/watch?v=ft73x0LfGpM) |
| Seeed 입문 코스 | 무료 4단계 22장: 기초 → 조립·서보 → 모방학습 → VLA | [열기](https://wiki.seeedstudio.com/robotics/soarm_physical_ai_course_introduction/) |
| SO-ARM100/101 GitHub | 부품 목록(BOM), 3D 출력 파일 | [열기](https://github.com/TheRobotStudio/SO-ARM100) |

### Hugging Face 공식 영상 (순서대로)

| 순서 | 내용 | 링크 |
|---|---|---|
| 1 | 모터 ID 설정 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/setup_motors_so101_2.mp4) |
| 2 | 조립: 1번 관절 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint1_v2.mp4) |
| 3 | 조립: 2번 관절 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint2_v2.mp4) |
| 4 | 조립: 3번 관절 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint3_v2.mp4) |
| 5 | 조립: 4번 관절 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint4_v2.mp4) |
| 6 | 조립: 5번 관절 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint5_v2.mp4) |
| 7 | 조립: 그리퍼 / 손잡이 | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Gripper_v2.mp4) |
| 8 | 캘리브레이션 (팔로워·리더) | [영상 보기](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/calibrate_so101_2.mp4) |

> 리더 팔은 참고 사진이 적어 헷갈린다는 후기가 있습니다. 2026년 12월 13일 기준 공식 문서에서 확인한 영상입니다.

## 4. 2년 일정

목표: 2028년 12월까지 8단계 완성. 한 대에 2~3개월, 휴머노이드는 6개월을 잡았습니다. 각 단계는 따라 만들기 → 우리 버전으로 고쳐 만들기 → 영상 콘텐츠 순으로 진행합니다.

| 기간 | 로봇 | 기간 길이 | 핵심 작업 |
|---|---|---|---|
| 2026.12 ~ 2027.02 | 1. SO-101 | 3개월 | 조립·캘리브레이션, LeRobot 모방학습 |
| 2027.03 ~ 2027.04 | 2. LeKiwi | 2개월 | SO-101 팔 재사용, 바퀴 이동 |
| 2027.05 ~ 2027.07 | 3. RUKA | 3개월 | 손가락 하나 먼저 → 손 전체 |
| 2027.08 ~ 2027.09 | 4. Mini Pupper 2 | 2개월 | ROS 2, 보행 |
| 2027.10 ~ 2027.12 | 5. ElectronBot | 3개월 | PCB 발주, STM32 펌웨어 |
| 2028.01 ~ 2028.03 | 6. JetRacer + Orin Nano Super | 3개월 | JetPack 6 이식, 주행 학습 |
| 2028.04 ~ 2028.05 | 7. Flix | 2개월 | 납땜, 비행 제어(PID) |
| 2028.06 ~ 2028.11 | 8. ToddlerBot | 6개월 | 전신 출력·조립, 걷기 + 양손 조작 |
| 2028.12 | 여유 | 1개월 | 밀린 단계 마무리, 2년 회고 콘텐츠 |

> 일정은 제안안이며, 부품 배송과 근무 일정에 따라 조정합니다.

## 5. 배워야 할 것 (만능 로봇 엔지니어)

조립·3D·SW를 모두 다루는 엔지니어가 목표입니다. 각 단계에서 따라 만들기만 하지 말고, 한 가지씩 직접 고쳐 만들어야 CAD와 PCB 실력이 늡니다.

| 분야 | 배우는 것 | 어디서 배우나 (단계) | 시작 시점 |
|---|---|---|---|
| 1. 3D 설계 (CAD) | 부품을 직접 설계·수정, 도면 읽기 | 3·8단계 + 모든 단계의 '우리 버전' | 처음부터 (그리퍼 수정부터) |
| 2. 3D 프린팅 | 출력 설정, 재료(PLA·PETG·TPU), 출력 불량 잡기 | 전 단계 (RUKA는 TPU, Flix는 충전율 100%) | 처음부터 |
| 3. 조립·배선 | 체결, 케이블 정리, 커넥터 | 전 단계 | 처음부터 |
| 4. 납땜·전자회로 | 납땜, 전압·전류, 모터 구동 회로, PCB 설계·발주 | 5단계 ElectronBot, 7단계 Flix | 2027 하반기 |
| 5. 펌웨어 | 마이크로컨트롤러 코드 (STM32, ESP32, 아두이노) | 5단계 STM32, 7단계 ESP32 | 2027 하반기 |
| 6. 모터 제어 | 서보 설정·캘리브레이션, PID 제어 | 1~4단계 서보, 7단계 PID, 8단계 전신 | 처음부터 |
| 7. 리눅스·ROS 2 | Ubuntu, 터미널, ROS 2 통신·내비게이션 | 4단계 Mini Pupper 2 | 2027 중반 |
| 8. 시뮬레이션 | 가상 환경에서 먼저 테스트 | 7단계 Gazebo, 8단계 MuJoCo | 2028 상반기 |
| 9. AI 학습 | 모방학습(원격조작 데이터), 강화학습, Sim-to-Real | 1~3단계 LeRobot, 8단계 ToddlerBot | 처음부터 (LeRobot) |
| 10. 엣지 AI | 로봇 위 컴퓨터에서 AI 돌리기 | 6단계 Jetson, 8단계 Jetson Orin NX | 2028 상반기 |
| + 콘텐츠 제작 | 촬영, 편집, 과정 기록 | 전 단계 (따라 만들기 → 우리 버전 → 영상) | 처음부터 |

## 6. 필요한 툴과 공구

소프트웨어는 대부분 무료입니다. 교구로 판매할 설계는 툴 라이선스(상업 사용 가능 여부)를 꼭 확인하세요.

| 분류 | 툴 | 용도 | 쓰는 곳·주의 |
|---|---|---|---|
| 설계 | Fusion | 3D 설계, 2D 도면 | 개인용은 비상업만 가능 → 교구 판매용 설계는 상업 라이선스 필요 |
| 설계 | FreeCAD | 무료 3D 설계 (상업 사용 가능) | 교구 판매용 설계 대안 |
| 설계 | Onshape | 웹 기반 3D 설계, SO-101 등 오픈소스 설계 원본 열람 | 무료 플랜은 문서 공개 |
| 제작 | 3D 프린터 + 슬라이서 | 출력 (Bambu Studio·OrcaSlicer 등) | 전 단계 |
| 제작 | 필라멘트 | PLA(기본), PETG(강도), TPU(손가락·패드) | RUKA는 TPU 필요 |
| 전자 | KiCad | 회로도·PCB 설계 | 5단계 ElectronBot PCB 수정 |
| 전자 | JLCPCB 등 PCB 발주 | PCB 제작 주문 | 5단계 |
| 전자 | Wokwi | 보드 사기 전 아두이노·ESP32 코드 연습 | 선택 |
| 펌웨어 | Arduino IDE / ESP-IDF | ESP32 펌웨어 | 7단계 Flix |
| 펌웨어 | STM32CubeIDE | STM32 펌웨어 | 5단계 ElectronBot |
| 소프트웨어 | Ubuntu (Linux) | ROS 2·AI 툴 실행 환경 | 전 단계 |
| 소프트웨어 | Python | 로봇 제어, AI 학습 코드 | 전 단계 |
| 소프트웨어 | Git / GitHub | 코드 관리, 포트폴리오 공개 | 전 단계 |
| 소프트웨어 | VS Code + Claude Code | 코드 작성·수정 | 전 단계 |
| 소프트웨어 | ROS 2 (+ MoveIt 2) | 로봇·센서 연결 표준, 팔 경로 계획 | 4단계, 이후 전반 |
| AI | LeRobot | 모방학습 데이터 수집·학습 | 1~3단계 |
| AI | Hugging Face Hub | 데이터셋·모델 저장·공유 | 1~3단계 |
| AI | PyTorch | AI 학습 | 1~3·8단계 |
| 시뮬레이션 | MuJoCo | 가벼운 물리 시뮬레이터, 보행 학습 | 8단계 |
| 시뮬레이션 | Gazebo | ROS·드론 시뮬레이터 | 7단계 Flix |
| 시뮬레이션 | Isaac Sim / Isaac Lab | 고사양 시뮬레이션·강화학습 | VRAM 16GB 이상 → 클라우드 GPU |
| NVIDIA | JetPack | Jetson 보드 운영체제·AI 라이브러리 | 6·8단계 |
| 드론 | QGroundControl | 드론 설정·조종 (MAVLink) | 7단계 |
| 드론 | 조종기 (LiteRadio 3 등) | RC 조종 | 7단계 |
| 공구 | 인두·플럭스·납 | 납땜 | 5·7단계 |
| 공구 | 멀티미터 | 전압·단선 확인 | 전 단계 |
| 공구 | 드라이버 세트·육각렌치 | 조립 | 전 단계 |
| 공구 | 니퍼·와이어 스트리퍼 | 배선 | 전 단계 |
| 공구 | 캘리퍼스 | 치수 측정 (설계·출력 확인) | 전 단계 |
| 공구 | LiPo 충전기·안전백 | 배터리 충전·보관 | 6~8단계 |
| 공구 | 작업용 파워서플라이 | 전원 테스트 | 선택 |

## 7. 보고 따라 배울 유튜버 (커리큘럼 순서)

초급자가 한 채널만 고른다면 Kevin McAleer입니다. 지금 단계(SO-101)는 Hugging Face 공식 자료부터 보고, James Bruton은 2년 뒤 목표로 봅니다.

| 순위 | 난이도 | 유튜버 | 맞는 단계 | 보는 이유 | 링크 |
|---|---|---|---|---|---|
| 1 | 초급 | Hugging Face (LeRobot) | 1·2·3단계 | SO-101 조립·캘리브레이션·ACT 학습 공식 자료 | [공식 문서(영상 포함)](https://huggingface.co/docs/lerobot/so101) |
| 2 | 초급 | ★ Kevin McAleer (kevsrobots) | 전반 | 매주 로봇 하나를 만들고 코드·부품 목록·STL을 공개. 초급판 로봇 인플루언서 롤모델 | [유튜브](https://www.youtube.com/kevinmcaleer28) |
| 3 | 초급 | Jacek Kubicki | 1단계 | SO-ARM101로 처음 ACT·VLA를 학습한 영상이 35만 조회, 이후 LeRobot 팀 합류 | [검색](https://www.youtube.com/results?search_query=Jacek+Kubicki+SO-ARM101) |
| 4 | 초급~중급 | Vizuara | 1단계 | SO-101로 ACT를 처음부터 학습하는 강의 시리즈 | [검색](https://www.youtube.com/results?search_query=Vizuara+SO-101+ACT) |
| 5 | 초급~중급 | Articulated Robotics | 2·4단계 | ROS 2 입문, ros2_control, SLAM, Isaac Sim | [유튜브](https://www.youtube.com/channel/UCx9vSJTSZGFrErfPtut5GNQ) |
| 6 | 초급 | DroneBot Workshop | 5·7단계 | 아두이노·라즈베리파이·ESP32, 모터·센서 (구독자 약 68.7만) | [유튜브](https://www.youtube.com/@dronebotworkshop) |
| 7 | 초급 | Paul McWhorter | 6단계 | Jetson Nano AI 62편 (리눅스·파이썬·OpenCV·서보 제어) | [유튜브](https://www.youtube.com/@paulmcwhorter) |
| 8 | 초급 | How To Mechatronics | 전반 | 아두이노 로봇 프로젝트, 코드·회로도·파일 제공 | [유튜브](https://www.youtube.com/channel/UCmkP178NasnhR3TWQyyP4Gw) |
| 9 | 중급 | Zerobotics Tutorials | 4단계 | 현업 엔지니어의 ROS 2 튜토리얼 | [유튜브](https://www.youtube.com/channel/UCd6RR2Hj2scLyoV0TvIPyiA) |
| 10 | 중급 | Aaed Musa | 4·8단계 | 3D 출력 부품으로 싸게 로봇 만들기 | [검색](https://www.youtube.com/results?search_query=Aaed+Musa+robot) |
| 11 | 상급 | Skyentific | 3·8단계 | 로봇팔, 감속기 직접 만들기 | [유튜브](https://www.youtube.com/channel/UCcgqJ1blFKqbC2bWGY4Opmg) |
| 12 | 중급~상급 | Tom Stanton | 7단계 + CAD | 3D 출력 기계 설계, 비행체 | [유튜브](https://www.youtube.com/@TomStantonEngineering) |
| 13 | 상급 | James Bruton | 4·8단계 | 2년 뒤 목표 롤모델 (구독자 약 140만) | [유튜브](https://www.youtube.com/@jamesbruton) |

> "검색"은 정확한 채널 주소를 확인하지 못해 유튜브 검색 결과로 연결했습니다. 국내 로봇 제작 유튜버는 아직 찾지 못했습니다.

## 8. 비용

단계별 물건값(원화 환산)입니다. 1~7단계는 모두 합쳐 약 438만 원(Flix는 추정치)이고, 8단계 휴머노이드(ToddlerBot)만 약 570만~795만 원입니다.

| 구간 | 합계 |
|---|---|
| 자율주행 RC카까지 (1~6단계) | 약 423만 원 |
| 드론까지 (1~7단계, Flix 추정 포함) | 약 438만 원 |
| 휴머노이드까지 (1~8단계) | 약 1,233만 원 |
| 가장 비싼 손: 다섯 손가락 RUKA | 약 172만 원 |

> 환율: 1달러 1,325원, 1유로 1,438원, 100엔 825원 (하나은행 2026년 12월 3일 자료 기준). 해외 정가를 환산한 물건값만이며 배송비·관세·부가세, 3D 프린터·필라멘트·배터리·카메라·라즈베리파이는 빠져 있습니다.

## 9. 로봇 종류 (용어)

바퀴로 다니면 AMR, 다리 4개면 4족 보행 로봇(로봇 개), 사람 모양이면 휴머노이드입니다.

| 이름 | 분류 | 영어 | 설명 |
|---|---|---|---|
| SO-101 | 로봇팔 | Robot Arm (Manipulator) | 책상에 고정된 팔, 물건 집기 |
| LeKiwi | 이동 로봇 + 로봇팔 | Mobile Manipulator (AMR + Arm) | 바퀴 받침 위에 SO-101 팔을 얹은 것 |
| XLeRobot | 이동 로봇 + 로봇팔 2개 | Dual-arm Mobile Manipulator | LeKiwi·SO-101 기반 양팔 집안일 로봇 |
| TNY-360 | 로봇 개 | Quadruped Robot | 다리 4개로 걷는 소형 로봇 |
| Mini Pupper 2 | 로봇 개 | Quadruped Robot | 교육용 소형 로봇 개 |
| ElectronBot | 데스크톱 소셜 로봇 | Desktop / Social Robot | 팔·목·허리 6자유도, 원형 화면, USB로 PC와 통신 |
| Stack-chan | 데스크톱 소셜 로봇 | Desktop / Social Robot | 손바닥 크기, 화면 얼굴 + 고개 2축 |
| Reachy Mini | 데스크톱 소셜 로봇 | Desktop / Social Robot | 책상 위에서 머리·안테나를 움직이며 대화 (걷지 않음) |
| RUKA | 다섯 손가락 로봇 손 | Robot Hand (Dexterous Hand) | 힘줄로 당기는 사람 손 크기의 손 |
| ORCA | 다섯 손가락 로봇 손 | Robot Hand (Dexterous Hand) | 손목·촉각 센서가 있는 연구용 손 |
| Amazing Hand | 로봇 손 | Robot Hand (Dexterous Hand) | 팔 끝에 붙이는 저가형 손 |
| LEAP Hand | 로봇 손 | Robot Hand (Dexterous Hand) | 연구용 사람 손 모양 로봇 손 |
| JetRacer | 자율주행 RC카 | Autonomous RC Car | NVIDIA Jetson과 카메라로 스스로 달리는 레이스카 |
| F1TENTH | 자율주행 RC카 | Autonomous Racing Car (1/10) | 자율주행 레이싱 연구용 차 |
| Flix | 드론 | Drone (Quadcopter) | ESP32로 직접 만드는 손바닥 크기 비행 로봇 |
| HOPEJr | 휴머노이드 | Humanoid Robot | 사람 크기, 걷고 팔 쓰는 로봇 |
| ToddlerBot | 휴머노이드 | Humanoid Robot (Biped) | 걷고 양손으로 물건을 잡는 작은 인간형 로봇 |
| OpenArm | 인간형 로봇팔 | Humanoid Arm / Cobot-class Arm | 사람 팔 크기의 7관절 팔 |
| OpenExo | 외골격 | Exoskeleton (Wearable Robot) | 사람이 입는 보행 보조 로봇 |
| BlueROV2 | 수중 로봇 | Underwater ROV | 물속에서 원격 조종하는 로봇 |
| Soft Robotics Toolkit | 소프트 로봇 | Soft Robot | 말랑한 재질의 그리퍼·구동기 자료 |

| 용어 | 뜻 |
|---|---|
| AMR | 스스로 길을 찾아 다니는 바퀴형 이동 로봇 (Autonomous Mobile Robot) |
| Manipulator | 로봇팔 |
| Mobile Manipulator | 이동 로봇 + 로봇팔 |
| Quadruped | 4족 보행 로봇 (로봇 개) |
| Humanoid / Biped | 사람 모양 로봇 / 2족 보행 |
| UAV | 드론 (무인 비행체) |
| ROV | 원격 조종 수중 로봇 |
| Cobot | 사람 옆에서 같이 일하는 협동로봇 |
| Exoskeleton | 입는 로봇 (외골격) |

## 10. 보류 목록

협찬이나 협업이 생기면 진행합니다. 3D 프린팅으로 직접 변형하는 강점이 덜 살아나는 로봇들입니다.

| 로봇 | 메모 | 비용 | 링크 | 3D 출력 |
|---|---|---|---|---|
| Stack-chan | 소셜 로봇 · 더 쉽고 싼 대안, Apache 2.0이라 교구 판매 가능 | 약 13.1만~20.9만 원 | https://github.com/stack-chan/stack-chan | 가능 |
| Reachy Mini | 소셜 로봇 · 귀엽고 Hugging Face 연동이 강하지만 하드웨어 비상업 라이선스 | 약 52.9만~66.1만 원 | https://github.com/pollen-robotics/reachy_mini | 불가 (외형만) |
| TNY-360 | 로봇 개 · 더 싼 대안(약 57.4만 원). 2026년 12월 공개라 아직 검증 기간이 짧음 | 약 57.4만 원 | https://hackaday.io/project/205079-tny-360-high-speed-closed-loop-quadruped-platform | 가능 |
| Amazing Hand | 로봇 손 · 더 싼 입문 대안, Hugging Face 블로그 공개(논문 아님) | 약 28.8만 원 이하 | https://github.com/pollen-robotics/AmazingHand | 가능 |
| ORCA | 다섯 손가락 손 · ETH 취리히, 촉각 센서·손목, RUKA보다 비쌈 | 2,000 CHF 미만 (원화 미확인) | https://www.ifixit.com/Device/Orca_Hand | 가능 |
| InMoov Hand | 다섯 손가락 손 · 비상업 라이선스(CC-BY-NC 3.0)라 교구 판매 불가 | 미확인 | https://inmoov.fr/inmoov-hand | 가능 |
| HOPEJr | 휴머노이드 · ToddlerBot과 겹침 | 약 397.5만 원 (2025년 예상가) | https://github.com/TheRobotStudio/HOPEJr |  |
| OpenArm | 인간형 로봇팔 · 비싸고 사서 조립 | 약 715.4만 원부터 | https://github.com/enactic/openarm |  |
| LEAP Hand | 로봇 손 · 비싸고 사서 조립 | 약 265만 원 | https://leap-hand.github.io |  |
| BlueROV2 | 수중 로봇 · 비싸고 물속 테스트 장소 필요 | 약 649.2만 원 (실사용 평균 약 861.2만 원) | https://bluerobotics.com |  |
| OpenExo | 외골격 · 사람이 입는 장비라 안전 문제 | 관절 1개당 약 132.5만~265만 원 | https://theopenexo.nau.edu |  |
| F1TENTH | 자율주행 RC카 · JetRacer의 상위 버전 | 미확인 | https://github.com/f1tenth |  |

## 11. 라이선스 요약 (교구 판매 관점)

| 라이선스 | 판매 | 수정본 비공개 | 해당 로봇 |
|---|---|---|---|
| MIT | O | O | ToddlerBot, Zeroth Bot |
| Apache 2.0 | O | O | SO-101, LeKiwi, Stack-chan |
| GPL-3.0 | O | X (소스 공개 의무) | ElectronBot, ESP-Drone |
| CC BY-NC 계열 | X | - | Reachy Mini 하드웨어, InMoov, Flix(Arduino 페이지 표시) |
| 표시 없음·미확인 | 제작자 확인 필요 | - | Flix 저장소, RUKA, Mini Pupper 2, Berkeley Humanoid Lite |

## 12. 확인 필요 항목

| 항목 |
|---|
| 국내 판매가(원화, VAT 포함): 전 항목 미확인, 모두 해외 가격 환산값 |
| 관세율·배송비: 미반영, 150달러 초과 시 전체 금액에 관부가세 과세 |
| 환율: 12월 3일 기준이라 주문일 환율로 다시 계산 필요 |
| 소프트 그리퍼, F1TENTH 비용: 미확인 |
| HOPEJr 가격: 2025년 발표 당시 예상가 기준 |
| Mini Pupper 2 가격: 미국 RobotShop의 다리 조립 키트 $605 기준 |
| RUKA 라이선스: 변형해서 판매해도 되는지 미확인 |
| ORCA 원화 가격: 스위스 프랑 환율 미확인 |
| ElectronBot: 원작은 HP 나일론 출력이라 일반 PLA 출력 정밀도, PCB 포함 실제 총비용 미확인 |
| 판매용 변형 시 라이선스: OpenArm(CERN-OHL-S), ArduPilot(GPLv3)은 변형하면 공개 의무가 강함 |
| 로봇별 소요 기간, 첫 교구 후보(1~4단계 중): 미정 |
