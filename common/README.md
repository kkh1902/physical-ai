# common — 여러 로봇이 같이 쓰는 것

| 폴더 | 용도 | 예시 |
|---|---|---|
| scripts/ | 공용 스크립트 | 캘리브레이션, 포트 확인, usbipd 연결 |
| configs/ | 공용 설정 | LeRobot 설정, 학습 하이퍼파라미터 |
| docs/ | 공용 노하우 | WSL·USB 세팅, 모터(Feetech/Dynamixel) 팁 |

## 규칙
- 2개 이상의 로봇이 쓰는 것만 여기에 둔다. 한 로봇만 쓰면 그 로봇 폴더에 둔다.
- 데이터셋·모델·50MB 초과 파일은 넣지 않는다 (Hugging Face Hub 사용).
