# SO-101 부품 목록 (리더 + 팔로워 2대)

- 상태: 배송 중 (주문 구성이 키트인지 낱개인지 확인 필요)
- 출처: [SO-ARM100 공식 README](https://github.com/TheRobotStudio/SO-ARM100#sourcing-parts) (2026-12-14 확인)
- 가격: 공식 표의 미국 기준. 국내 가격·배송비·관세는 **확인 필요**

## 구매 부품

| 부품 | 수량 | 단가(USD) | 금액(USD) | 입고 확인 |
|---|---|---|---|---|
| STS3215 7.4V, 1/345 (C001) | 7 | 13.89 | 97.23 | [ ] |
| STS3215 7.4V, 1/191 (C044) | 2 | 13.89 | 27.78 | [ ] |
| STS3215 7.4V, 1/147 (C046) | 3 | 13.89 | 41.67 | [ ] |
| 모터 제어 보드 (Waveshare) | 2 | 10.60 | 21.20 | [ ] |
| USB-C 케이블 (2개 묶음) | 1 | 7.00 | 7.00 | [ ] |
| 전원 어댑터 5V | 2 | 10.00 | 20.00 | [ ] |
| 테이블 클램프 (4개 묶음) | 1 | 9.00 | 9.00 | [ ] |
| 드라이버 세트 (+0, +1) | 1 | 6.00 | 6.00 | [ ] |
| **합계** | | | **229.88** | |

## 모터 배분

| 팔 | C001 | C044 | C046 | 계 |
|---|---|---|---|---|
| 팔로워 (따라 움직임) | 6 | 0 | 0 | 6 |
| 리더 (사람이 조종) | 1 | 2 | 3 | 6 |

## 주의

- 모터는 **기어비가 다르므로** 섞지 않는다.
- 팔로워를 12V 모터로 바꾸면 전원도 12V 5A 이상이 필요하다. 리더는 항상 7.4V다.

## 3D 출력 (위 합계에 없음)

| 항목 | 값 |
|---|---|
| 재료 | PLA+ |
| 노즐 / 레이어 | 0.4mm / 0.2mm |
| 채움 | 15% |
| 서포트 | 45도 초과 경사는 무시 |

| 출력판 크기 | 팔로워 | 리더 |
|---|---|---|
| 220×220mm | [STL](https://github.com/TheRobotStudio/SO-ARM100/blob/main/STL/SO101/Follower/Ender_Follower_SO101.stl) | [STL](https://github.com/TheRobotStudio/SO-ARM100/blob/main/STL/SO101/Leader/Ender_Leader_SO101.stl) |
| 205×250mm | [STL](https://github.com/TheRobotStudio/SO-ARM100/blob/main/STL/SO101/Follower/Prusa_Follower_SO101.stl) | [STL](https://github.com/TheRobotStudio/SO-ARM100/blob/main/STL/SO101/Leader/Prusa_Leader_SO101.stl) |

## 별도 검토 (위 합계에 없음)

- 카메라: AI 학습용 데이터 수집에 필요. 모델·개수 미정
- 국내 키트 판매처(공식 목록): [RoboSEasy](https://smartstore.naver.com/roboseasy), [BrainUs](https://www.brainus.io/) — 가격·구성 확인 필요
