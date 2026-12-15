# 01-so101 소프트웨어 (LeRobot 명령어 순서)

- 근거: PyPI lerobot 0.7.1 패키지의 명령어 목록·폴더 구조 (2026-12-15 확인). Python 3.12 이상 필요.
- 명령어의 옵션(포트, 로봇 종류 등)은 공식 문서(https://huggingface.co/docs/lerobot/so101)에서 확인해야 한다. 이 세션에서는 huggingface.co에 접속할 수 없어 옵션은 확인하지 못했다.

## 작업 흐름 (명령어)

```
설치
├─ 설치: lerobot[feetech] + lerobot[core_scripts]   (학습은 lerobot[training])
│
로봇 도착 후
├─ 1. lerobot-find-port        USB 포트 찾기 (리더·팔로워 각각)
├─ 2. lerobot-setup-motors     모터 ID 설정 (12개)
├─ 3. (조립)                   영상 시청 완료
├─ 4. lerobot-calibrate        캘리브레이션 (팔로워, 리더)
├─ 5. lerobot-teleoperate      리더로 팔로워 원격조작
├─ 6. lerobot-find-cameras     카메라 확인 (6주차)
├─ 7. lerobot-record           데이터 수집 (6~7주차)
├─ 8. lerobot-dataset-viz      수집 데이터 확인
├─ 9. lerobot-train            학습 (8주차, 큰 학습은 클라우드 GPU)
└─ 10. lerobot-eval / lerobot-rollout   평가·추론 (9주차)
```

## 이 레포의 software 폴더 구조

```
01-so101/software/
├─ README.md     명령어 순서 (이 문서)
├─ scripts/      우리가 만든 보조 스크립트 (설치 확인, 결과 정리 등)
├─ configs/      우리 설정 (포트 이름 메모 등, 비밀번호·토큰 금지)
└─ notes/        실험 메모 (카메라 위치, 데이터 수, 학습 설정)
```

- lerobot 코드 자체는 이 레포에 복사하지 않는다. 원본·포크에서 설치해서 쓴다 (CLAUDE.md: 이 레포에는 링크와 우리가 수정한 파일만).
- 아래 "코드 폴더"는 LeRobot 원본의 내부 구조이며, 포크도 똑같다.

## 코드 폴더 (LeRobot 내부 구조, 직접 고칠 때 읽을 곳)

```
lerobot/src/lerobot/
├─ robots/so_follower/        SO-101 팔로워 (모터 읽기·쓰기)
├─ teleoperators/so_leader/   SO-101 리더 (사람이 움직이는 팔)
├─ motors/                    모터 통신 (feetech 포함)
├─ cameras/                   카메라
├─ datasets/                  데이터셋 저장·불러오기
├─ policies/                  학습 모델 (ACT 등)
└─ scripts/                   위 명령어들의 실제 코드
```

## 직접 짤 코드

| 항목 | 내용 |
|---|---|
| 1단계 기본 작업 | 직접 짤 코드는 거의 없음 (위 명령어로 진행) |
| 우리 버전 개조 | robots/so_follower, teleoperators/so_leader 읽고 필요 시 수정 (포크한 lerobot에서) |
| 보조 스크립트 | 설치 확인, 실험 결과 기록(성공률 기록표) 정리 정도 |

## 확인 필요

| 항목 | 이유 |
|---|---|
| 명령어 옵션 | 공식 문서 접속 불가로 미확인 |
| 포크 lerobot과 0.7.1 패키지의 버전 차이 | 포크 기준 버전을 모름 |
