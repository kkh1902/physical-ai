# 로봇 폴더 구조 (A안, 2026-12-15 우선 확정)

나중에 수정할 수 있다. 지금은 A안으로 간다.

## 구조

```
0N-로봇/
├─ README.md   작업 일지, 성공률 기록표
├─ links.md    원본·포크·데이터셋 주소
├─ BOM.md      부품 목록, 입고 점검표
├─ cad/        3D 설계 (.FCStd, STEP, STL)
├─ electronics/ 회로·배선 (KiCad 등)
├─ firmware/   칩 안에 넣는 코드
└─ software/   PC 쪽 코드 (scripts/, configs/, notes/)
```

- 1단계(01-so101)는 문서가 늘어 2026-12-15에 A+ 일부를 적용했다: `plan/`(TODO, SCHEDULE), `study/`(VIDEOS, WATCHED, PAPERS). 다른 로봇도 문서가 늘면 같은 방식으로 나눈다.
- 공통 코드는 `common/`, 공통 설명 문서는 `docs/`에 둔다.

## 선택 이유 (우선순위 평가, 제 판단)

| 기준 | 가중치 |
|---|---|
| CLAUDE.md 규칙과 일치 | 5 |
| 혼자 관리하기 단순함 | 4 |
| 8대 모두 같은 구조 | 3 |
| 파일 찾기 쉬움 | 2 |
| 콘텐츠(영상) 연계 | 1 |

합계: A 39, A+ 35, C 24, B 19

## 수정 검토 조건

| 조건 | 대안 |
|---|---|
| 최상위 md가 늘어 찾기 불편해짐 | A+ (`plan/`, `study/`, `experiments/` 추가) |
| 문서가 많아짐 | 기존 문서를 `docs/`로 이동 (CLAUDE.md 링크 함께 수정) |
