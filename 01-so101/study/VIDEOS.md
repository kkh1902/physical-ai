# 01-so101 시청 목록 (아침·출퇴근용)

- 출처: ROADMAP.md 3·7번 (2026-12-13 확인 자료). 영상 길이는 확인하지 못해 비워 둠
- 원칙: 아침 1시간 = 문서+영상 / 출근 1시간 = 영상 / 퇴근 30분 = 복습·내일 계획

## 1. 공식 영상 (필수, 조립 순서대로)

| 순서 | 내용 | 주차 | 권장 시간대 | 링크 |
|---|---|---|---|---|
| 1 | 모터 ID 설정 | 2 | 아침 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/setup_motors_so101_2.mp4 |
| 2 | 조립: 1번 관절 | 2~3 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint1_v2.mp4 |
| 3 | 조립: 2번 관절 | 3 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint2_v2.mp4 |
| 4 | 조립: 3번 관절 | 3 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint3_v2.mp4 |
| 5 | 조립: 4번 관절 | 3 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint4_v2.mp4 |
| 6 | 조립: 5번 관절 | 3 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Joint5_v2.mp4 |
| 7 | 조립: 그리퍼 / 손잡이 | 3~4 | 출근 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/Gripper_v2.mp4 |
| 8 | 캘리브레이션 (팔로워·리더) | 5 | 아침 | https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/lerobot/calibrate_so101_2.mp4 |

- 영상에는 명령어가 없고 명령어는 공식 문서에 있다: https://huggingface.co/docs/lerobot/so101
- 리더 팔은 참고 사진이 적어 헷갈린다는 후기가 있으므로 4주차에 영상 7번을 다시 본다.

## 2. AI 학습 (6~9주차)

| 자료 | 내용 | 주차 | 권장 시간대 | 링크 |
|---|---|---|---|---|
| LeRobot ACT 설명 영상 (공식) | 모방학습 개념 | 6~7 | 아침 | https://www.youtube.com/watch?v=ft73x0LfGpM |
| Seeed 입문 코스 (무료, 22장) | 기초 → 조립·서보 → 모방학습 → VLA | 전 기간 | 아침 (글+영상) | https://wiki.seeedstudio.com/robotics/soarm_physical_ai_course_introduction/ |
| Vizuara SO-101 ACT 강의 시리즈 | ACT를 처음부터 학습 | 8~9 | 출근 | https://www.youtube.com/results?search_query=Vizuara+SO-101+ACT |
| Jacek Kubicki SO-ARM101 영상 | 처음 ACT·VLA 학습한 영상 | 7~8 | 출근 | https://www.youtube.com/results?search_query=Jacek+Kubicki+SO-ARM101 |

## 3. 콘텐츠 제작 참고 (10~11주차)

| 채널 | 보는 이유 | 링크 |
|---|---|---|
| Kevin McAleer (kevsrobots) | 매주 로봇 하나를 만들고 코드·부품·STL 공개, 롤모델 | https://www.youtube.com/kevinmcaleer28 |

## 4. CAD 입문 (9~10주차, 웹 검색 2026-12-14 확인)

| 자료 | 종류 | 내용 | 링크 |
|---|---|---|---|
| FreeCAD for Beginners - 3D Printing Basics (Make With Tech) | 유튜브 영상 (약 28분) | 설치, 구속조건, 출력용 내보내기 | https://classcentral.com/course/youtube-freecad-for-beginners-3d-printing-basics-125988 (유튜브 직접 주소 미확인) |
| FreeCAD 1.1 튜토리얼 (Deltahedra) | 영상 (유튜브 여부 미확인) | 부품을 처음부터 모델링 | https://hackaday.com/2026/05/13/freecad-1-1-tutorial-for-beginners-who-like-clear-instructions/ |
| FreeCAD Tutorial for 3D Printing: 8 Simple Steps | 글 | 초보자용 출력 모델링 | https://all3dp.com/2/freecad-tutorial-3d-printing/ |
| Creating a simple part with PartDesign (공식 위키) | 글 (약 1시간) | 스케치·Pad·Pocket 입문, 우리 첫 실습과 같은 내용 | https://wiki.freecad.org/Creating_a_simple_part_with_PartDesign |
| Introduction to FreeCAD Part 2 (DigiKey) | 영상 (영어) | 스케치·구속조건·Part Design | https://www.digikey.com/en/maker/tutorials/2024/intro-to-freecad-part-2-sketches-constraints-and-part-design |
| FreeCAD Complete Beginners Guide to Part Design (JOKO Engineering) | 유튜브 32편, 약 2.5시간 (2022) | Part Design 전 과정, Pocket 포함 | https://classcentral.com/course/youtube-freecad-the-2022-complete-beginners-guide-to-part-design-joko-engineering-90504 |
| FreeCAD 영상 모음 (공식 위키, 한국어 페이지) | 영상 목록 | 제품 설계용 영상 모음 | https://wiki.freecad.org/Video_tutorials_for_product_design/ko |

- 2026-12-31 추가. JOKO 영상은 2022년 제작이라 FreeCAD 1.x와 메뉴 위치가 다를 수 있음 (확인 필요)
- 한국어 입문 영상은 검색에서 제목·채널을 확인하지 못함. 유튜브에서 "FreeCAD 1.0 입문"으로 직접 검색 필요

## 주차별 시청 계획

| 주차 | 아침 (1시간) | 출근 (1시간) |
|---|---|---|
| 1 | 공식 문서 읽기 | Seeed 코스 기초 장 |
| 2 | 영상 1 (모터 ID) | 영상 2, Seeed 조립 장 |
| 3 | 조립 문서 확인 | 영상 3~6 |
| 4 | 영상 7 + 리더 팔 후기 확인 | 영상 7 복습 |
| 5 | 영상 8 (캘리브레이션) | Seeed 원격조작 장 |
| 6 | LeRobot 데이터 기록 문서 | ACT 설명 영상 |
| 7 | Seeed 모방학습 장 | Jacek Kubicki 영상 |
| 8 | 학습 설정 문서 | Vizuara 강의 |
| 9 | 추론·평가 문서 | Vizuara 강의 |
| 10 | CAD 기초 (FreeCAD/Fusion) | Kevin McAleer |
| 11 | 영상 구성 정리 | Kevin McAleer |

## 확인 필요

| 항목 | 이유 |
|---|---|
| 영상별 길이 | 확인하지 못함, 출근 1시간에 들어가는지 미확인 |
| Vizuara·Jacek Kubicki 정확한 영상 주소 | 채널 주소를 확인하지 못해 유튜브 검색 링크로 대체 |
| 10주차 CAD 영상 | 로드맵에 구체적 영상 없음, 추천 영상 미확정 |
| 출근 중 영상 시청 가능 여부 | 이동 수단 정보 없음 |
| Seeed 코스 장별 목차 | 실제 장 구성 미확인, 주차 매칭은 제안값 |
