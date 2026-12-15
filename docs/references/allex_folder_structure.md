# 참조: ALLEX 모노레포 폴더 구조

- 출처: 사용자가 제공한 ALLEX 개요 문서 (2026-12-15). 폴더 구조와 역할만 발췌했다.
- 내부 저장소 정보(브랜치, 커밋, 클라우드 경로, 계정, 팀 규칙)는 넣지 않았다.
- 문서의 "디렉터리 지도"를 트리로 옮긴 것이고, 문서에 없는 하위 폴더는 적지 않았다.

## 트리

```
ALLEX 모노레포/
├─ model/            로봇 모델 원본 (spec/proto_v1~v4 → URDF/MJCF/USD 생성, POLICY.md)
├─ embodiment/       state/action 벡터를 관절 그룹으로 나누는 규칙
├─ viz/              3D 궤적·메시 렌더링
├─ devices/          마스터 장치 STM32 펌웨어 (common/은 벤더 코드, 수정 안 함)
├─ ros2_workspace/   ROS 2 패키지 (텔레옵, 손 리타게팅, IK, sim 브리지)
├─ apps/
│   ├─ teleop_dashboard/       텔레옵 런처 웹 GUI
│   ├─ teleop_eval_dashboard/  새 버전 대시보드 (core.py 상태기계 + adapters/ leaders/ simlink/ recording/)
│   ├─ sim2real_dashboard/     학습 정책 → 실기 추론
│   └─ camera, quest_mirror, counter_viewer, manus_calibration, setup
├─ sim/
│   ├─ allexlab/               엔진 독립 sim
│   ├─ isaaclab, maniskill, libero
│   └─ service/                sim 공통 통신 계층
├─ learning/         train.py, rl/, retarget/, data/, eval/, scripts/
├─ interaction_demo/ 인식 데모
├─ sandbox/          개인 작업 공간
├─ third_party/      외부 SDK
└─ .githooks/  .github/workflows/
```

## 배울 점

| 특징 | 우리 프로젝트에 적용 |
|---|---|
| 모노레포 + 역할별 폴더 | 이 레포도 한 레포에 8대 로봇 |
| 모델·규칙을 한 곳에 두고(`model/`, `embodiment/`) 코드가 따라감 | 여러 로봇이 같은 설정을 쓰게 되면 `common/`에 모으기 |
| 장치 펌웨어(`devices/`), 로봇 SW(`ros2_workspace/`), 앱·sim·학습 분리 | 우리 A안(cad / electronics / firmware / software)과 같은 철학 |
| 벤더 코드는 수정하지 않고 분리 | 원본은 포크에 두고 이 레포에는 우리가 고친 파일만 (CLAUDE.md 규칙) |
