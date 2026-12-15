# 영상·사진 편집 워크플로우

Claude가 ffmpeg와 FilmCraft·PhotoCraft CLI로 편집한다. (2026-12-15 시험 완료)

## 도구 나누기

| 일 | 도구 | 이유 |
|---|---|---|
| 포맷 변환, 용량 줄이기, 무음 제거 | ffmpeg | 한 줄로 끝나고 빠름 |
| 컷 편집, 이어붙이기, 색 보정, 자막, 음량 | FilmCraft | 타임라인 편집, 명령 650개 이상 |
| 사진 보정, 썸네일, 폴더째 일괄 처리 | PhotoCraft | `photocraft-cli batch` |

## 폴더 흐름

```
video/raw/   촬영 원본 (깃 제외)
   ↓  ffmpeg로 거친 컷 · 변환 (필요할 때)
video/edit/  편집 작업 파일 (깃 제외)
   ↓  FilmCraft로 마무리 편집
video/out/   완성본 (깃 제외) → 유튜브 업로드 (Aside CLI)
```

## 설치 위치 (Windows)

| 항목 | 경로 |
|---|---|
| FilmCraft CLI | `%LOCALAPPDATA%\Programs\ArtCraft\FilmCraft\filmcraft-cli.exe` |
| PhotoCraft CLI | `%LOCALAPPDATA%\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe` |
| ffmpeg | WSL (`/usr/bin/ffmpeg`, 6.1.1) |

## FilmCraft CLI 사용법

- 명령 목록: `filmcraft-cli commands [검색어]`, 명령 설명: `filmcraft-cli describe <id>`
- 스크립트 실행: `filmcraft-cli run 파일.jsonl` (한 줄에 `{"id":"명령","params":{...}}` 하나)
- 줄 순서대로 실행되고, `file.exportMedia`는 파일이 만들어질 때까지 기다린다.
- 예제: [scripts/example_edit.jsonl](scripts/example_edit.jsonl) (A의 1~5초 + B의 3초를 이어 붙여 h264로 내보냄)

| 자주 쓰는 명령 | 용도 |
|---|---|
| `file.import` | 영상 가져오기 (`paths`) → 항목 번호를 돌려줌 |
| `file.newSequence` | 새 타임라인 (이름, 해상도, fps) |
| `timeline.place` | 클립 올리기 (`item`, `track`, `seconds`, `sourceIn`, `duration`) |
| `timeline.razor` | 지정 시간에서 자르기 |
| `clip.audioGain` | 음량 조절 |
| `file.exportMedia` | 내보내기 (`format`, `path`, `wait`) |

## 주의할 점 (시험에서 확인)

- 스크립트 파일은 **BOM 없는 UTF-8**로 저장한다. PowerShell 5.1의 `Set-Content -Encoding utf8`은 BOM이 붙어 오류가 난다.
- 경로는 `C:/Users/...`처럼 슬래시를 쓰면 편하다.
- 항목 번호(id)는 가져오기 결과로 알 수 있다. 같은 스크립트 안에서 이어 쓴다.
- 이 노트북에서 1080p 7초 영상 내보내기에 약 16초 걸렸다 (소프트웨어 인코딩, 약 13fps). 긴 영상은 시간이 걸린다.
- GoPro HEVC·4K 영상은 아직 시험하지 않았다 (확인 필요).

## 시험 기록

| 날짜 | 내용 | 결과 |
|---|---|---|
| 2026-12-15 | ffmpeg 생성 1080p 6초 영상 2개 → import, 시퀀스 생성, 2클립 배치, h264 내보내기 | 성공: 1920x1080, 정확히 7초, 오디오 포함 |

## 아직 안 한 것

- MCP 등록 (`filmcraft-cli mcp`, `photocraft-cli mcp`). 지금은 CLI만 사용한다.
- 자막, 색 보정, 음악 낮추기 시험
- 실제 GoPro 영상 시험
- Aside CLI로 유튜브 업로드 시험
