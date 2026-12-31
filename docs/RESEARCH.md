# 조사 기록

조사한 내용은 여기에 날짜별로 계속 추가한다 (새 조사는 맨 아래에 붙인다).
형식: 질문 → 결론 → 근거 → 확인 못 한 것. 결과가 실제 작업에 쓰인 곳은 링크를 단다.

| # | 날짜 | 주제 |
|---|---|---|
| 1 | 2026-12-15 | FreeCAD와 CAD 도구 비교 (CADCraft) |
| 2 | 2026-12-15 | Aside (AI 브라우저) CLI·MCP |
| 3 | 2026-12-15 | 영상 편집 도구 (CapCut, DaVinci, ArtCraft 앱 모음) |
| 4 | 2026-12-15 | 무료 AI 영상 서비스 공식 조건 6곳 (Kling 포함) |
| 5 | 2026-12-15 | Threads에서 반응 좋은 편집 방식 |
| 6 | 2026-12-15 | Claude로 영상 편집·제작하는 방식 |
| 7 | 2026-12-31 | FreeCAD Part Design 입문 영상·자료 |

---

## 1. FreeCAD와 CAD 도구 비교 (2026-12-15)

**결론:** 3D 설계는 FreeCAD로 간다. CADCraft는 2D 제도용이라 보조로만 쓴다.

| 항목 | FreeCAD | CADCraft |
|---|---|---|
| 성격 | 3D 파라메트릭 설계 | AutoCAD 같은 2D 제도 (선·원·치수) |
| 파일 | .FCStd, STEP, STL | DXF·DWG, PDF·SVG·PNG |
| 3D·STEP·STL | 지원 | README에서 못 찾음 (확인 필요) |
| Claude 연결 | CLI(`freecadcmd`) + 커뮤니티 MCP | 자체 CLI(`cadcraft-cli`) + MCP 내장 |
| 성숙도 | 오래되고 안정적 | "early, fast development"라고 스스로 밝힘 |

- FreeCAD 26.3 (2026-12-03 출시), 라이선스 LGPL-2.0-or-later. 위키에 "개인·상업·기관 어떤 목적으로도 자유롭게 사용"이라고 적혀 있어 상업 이용 가능.
- FreeCAD용 MCP 후보: neka-nat/freecad-mcp (가장 많이 쓰임), spkane/freecad-addon-robust-mcp-server (Claude Code용). 어느 쪽이 더 활발한지는 확인 못 함.
- 설치: 2026-12-15 FreeCAD 26.3.0 설치 완료 (SHA-256 일치). MCP는 아직 연결하지 않음.
- 출처: [FreeCAD 다운로드](https://www.freecad.org/download/), [FreeCAD 라이선스 위키](https://wiki.freecad.org/License), [Headless FreeCAD](https://wiki.freecad.org/Headless_FreeCAD), [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp), [CADCraft](https://github.com/storytold/cadcraft)

## 2. Aside (AI 브라우저) CLI·MCP (2026-12-15)

**결론:** CLI가 더 자유로워서 CLI로 쓴다. MCP(`aside mcp`)도 있어서 필요하면 추가한다.

- Aside는 로그인된 브라우저에서 자연어 작업을 실행하는 AI 브라우저. Windows에 CLI가 이미 설치돼 있었다 (v1.26.1028.2335).
- 주요 명령: `aside exec "프롬프트"`(브라우저 에이전트), `aside repl`(JS 코드), `account`, `host profiles`.
- 프로젝트 작업용 프로필: "김기훈 (PhysicalAI)" (`--profile 384394aa-26d0-449a-805b-0519e68afcc9`). 이 프로필의 첫 번째 구글 계정이 프로젝트용.
- 한글 출력은 터미널에서 깨져 보이므로, 결과를 파일로 저장해 읽는다 (BOM 있는 UTF-8).
- 확인 못 한 것: WSL에서 Windows의 aside를 호출하는 방법, 가격 정책 (자료마다 다름), `aside host list`의 403 오류 원인.
- 출처: [Aside 설치·CLI 연동(브런치)](https://brunch.co.kr/@sukistory/133), [Aside 소개(daleseo)](https://daleseo.com/aside/), [Aside 요약(EveryDev)](https://www.everydev.ai/tools/aside)

## 3. 영상 편집 도구 (2026-12-15)

**결론:** 거친 컷은 ffmpeg, 마무리는 FilmCraft CLI. 안 맞으면 CapCut. 사진·썸네일은 PhotoCraft.

| 도구 | 가격 | 용도 / 판단 |
|---|---|---|
| CapCut | 무료 있음 | 자동 자막, 템플릿, 입문용 |
| DaVinci Resolve | 무료 있음 | 본격 타임라인·색 보정 |
| OpusClip | 확인 필요 | 긴 영상을 쇼츠로 자르기 |
| Descript | 확인 필요 | 말 위주 영상, 대본 보며 편집 |
| FilmCraft | 무료 오픈소스 | 영상 편집기, 명령 650개 이상, CLI·MCP 내장 |
| PhotoCraft | 무료 오픈소스 | 사진 편집, 명령 500개 이상, `batch` 일괄 처리 |
| ArtCraft | 무료 오픈소스 | AI 이미지·영상 생성 (편집기 아님) |

- ArtCraft 팀(storytold)의 "Craft" 앱이 여럿 있다 (FilmCraft, PhotoCraft, LightCraft, EffectCraft, SoundCraft, LoopCraft, VectorCraft, CADCraft 등). 대부분 Apache-2.0, ArtCraft 백엔드(artcraft-services)만 "Other"라 확인 필요.
- FilmCraft는 v0.21.1 (2026-12-07), 스스로 "young and moving fast"라고 밝힘. 열린 이슈 약 2,600개. GoPro HEVC·4K 성능은 시험 전.
- 이 노트북(i7-1165G7, RAM 15.7GB, MX450 2GB)에서 1080p 7초 영상 내보내기에 16초 걸림 (약 13fps).
- 설치: FilmCraft 0.21.1, PhotoCraft 0.24.6 (msi, SHA-256 일치). 위치 `%LOCALAPPDATA%\Programs\ArtCraft`.
- 컴퓨터 화면 직접 조작(computer use)은 이 세션에서 쓸 수 없었다. 대신 FilmCraft CLI가 그 역할을 한다.
- 시험 결과와 사용법: [video/WORKFLOW.md](../video/WORKFLOW.md)
- 출처: [FilmCraft](https://github.com/storytold/filmcraft), [PhotoCraft](https://github.com/storytold/photocraft), [ArtCraft](https://github.com/storytold/artcraft), [CapCut 비교글](https://www.capcut.com/resource/top-7-autocut-agents-for-vlog-editing), [OpusClip 비교글](https://www.opus.pro/blog/best-ai-vlog-editors)

## 4. 무료 AI 영상 서비스 공식 조건 6곳 (2026-12-15)

**결론:** 무료 플랜 결과물을 유튜브 수익화에 써도 된다고 공식적으로 밝힌 곳은 하나도 없다. 무료는 연습·아이디어 확인용으로만 쓴다. 수익화용은 유료 플랜이나 vidIQ 크레딧.

방법: Aside로 각 사이트의 공식 요금제·FAQ·약관 페이지를 읽기만 함 (가입·결제·생성 안 함). 앞서 본 블로그 비교글(Krea·ImagineArt가 매일 무료로 영상 생성 가능)은 **공식 확인 결과와 달랐다.**

| 서비스 | 매일 무료 | 무료로 영상 | 워터마크 | 무료 상업 이용 |
|---|---|---|---|---|
| Google Flow | 50크레딧 (이월 없음) | 가능: Omni Flash 3~10초, Veo 3.1 Lite 4·6·8초 (720p) | 한국 등은 보이는 워터마크 자동 + SynthID | 명시 없음 (소유권 주장 안 함만 언급) |
| PixVerse | 최대 60크레딧 (당일 소멸) | 가능 (해상도 확인 못 함) | 있음 | 불가 (비상업용) |
| Dreamina | 지역별 (미국 120, 한국은 확인 못 함) | 확인 못 함 | 무료는 있는 것으로 보임 | 사실상 불가 (약관) |
| Krea | 100유닛 | **불가** (모든 비디오 모델 제외) | - | 무료는 불가 |
| ImagineArt | 100크레딧 (일부 이미지 모델) | **불가** (영상은 구독 필요) | - | 무료는 불가 (출처 표기) |
| Kling | **없음** (무료는 월 1회 지급, 개수 확인 못 함) | 1080p·4K 불가, 4.5 모델은 구독자 전용 | 있음 (제거는 구독) | 불가 (약관 4.6조), 유료 구독자만 가능 |

- Kling 유료 최저: Standard 월 $8.8 (첫 달 $6.99), 연 $79.2. 660크레딧, 상업 이용·워터마크 제거 포함. 할인은 2026년 12월 말까지 행사 조건이 섞여 있음.
- 블로그의 "Kling 매일 66크레딧"은 현재 공식 문구와 맞지 않았다.
- vidIQ 연결: 5초 영상이 30크레딧 (minimax-h3), 보유 150크레딧. 상업 이용 조건은 확인 필요.
- 확인 못 한 것: Dreamina 한국 크레딧과 무료 해상도, PixVerse 무료 해상도, Kling 월 무료 크레딧 개수, Flow의 유튜브 수익화 허용 여부.
- 출처(공식): [Kling 요금제·FAQ](https://kling.ai/app/membership/membership-plan), [Kling 이용약관](https://kling.ai/docs/user-policy), Krea·Google Flow·ImagineArt·Dreamina·PixVerse 공식 사이트 (요금제·FAQ·약관)
- 참고(블로그, 공식과 다른 부분 있음): [Krea 비교글](https://www.krea.ai/blog/best-free-ai-video-generators-in-2026), [ImagineArt 비교글](https://www.imagine.art/insights/best-free-ai-video-generators)

## 5. Threads에서 반응 좋은 편집 방식 (2026-12-15)

**결론:** 규칙을 한 번 정해두고 반복 실행하는 방식(5번)이 우리와 가장 잘 맞는다. 1·2번은 규칙의 기본값으로 넣는다.

방법: Aside로 Threads에서 '쇼츠 편집', '숏폼 편집 팁', '브이로그 편집', '유튜브 편집 방법'을 검색해 글 약 100개를 읽음 (좋아요·댓글·팔로우 안 함). 반응 수는 12/15 기준 좋아요/답글.

| # | 편집 방식 | 핵심 | 근거 |
|---|---|---|---|
| 1 | 첫 3초에 결과부터 | 인사말 빼고 결과·반전을 바로 보여줌 | @marketer.log 372/79 |
| 2 | 컷 리듬 설계 | 2초마다 컷, 3초마다 자막 강조, 순서는 결과→과정→디테일→반전 | @edit.lab_kr 487/27 |
| 3 | 효과보다 장면 선택·배치 | 효과 없이 순서만 바꿔도 반응이 달라짐 | @co.p.d 57/10 |
| 4 | AI 컷편집 자동화 | 무음·추임새 삭제, 자막, 음량(-14 LUFS) | @bibl_tm 218/17 |
| 5 | 편집 규칙을 고정해 반복 실행 | 화면 배치·폰트·컷 길이를 한 번 정해 Claude로 계속 실행 | @bareun_stretching 783/123 |
| 6 | 숏폼은 캡컷, 꼼꼼한 컷은 프리미어 | 자막·템플릿은 캡컷이 빠름 | @shortform.gram 1,300/108 |
| 7 | 브이로그는 1~2초 클립 이어붙이기 | 짧게 잘라 이어붙임 | @shardee_official 2,200/198 (자사 앱 홍보) |

- 주의: "댓글 남기면 자료 보내줌" 식 글은 답글 수가 부풀려져 제외했다. @boorilog_ 글(좋아요 803, 630)은 본문이 이미지라 확인 못 해 제외. 글에 나온 수치(조회수 500→78만 등)는 검증된 것이 아니다.

## 6. Claude로 영상 편집·제작하는 방식 (2026-12-15)

**결론:** 크게 세 갈래다. (1) ffmpeg + Whisper로 실제 촬영본 편집, (2) Remotion으로 코드 기반 영상·모션그래픽, (3) 이미지·음성·편집·업로드를 묶은 자동 파이프라인. 우리는 (1)을 FilmCraft CLI로 하고 있고, (2)는 인트로·자막 애니메이션용으로 검토할 만하다.

| 방식 | 도구 | 잘 맞는 일 | 주의 |
|---|---|---|---|
| 촬영본 편집 | ffmpeg, Whisper(자막), FilmCraft CLI | 말 위주·작업 영상 컷, 무음 제거, 자막 | 자동 컷이 호흡을 자를 수 있음, 최종 확인은 사람 |
| 코드로 영상 생성 | Remotion (공식 Claude Code 스킬) | 로고·제목·자막 애니메이션, 데이터 시각화, 쇼츠 대량 생성 | 타임라인 편집보다 오버레이용, 한글 경로 오류 사례 |
| 전체 자동 파이프라인 | 이미지 생성 + TTS + ffmpeg + 업로드 | 영상 1개를 약 450원에 제작한 후기 | 개인 경험담, 품질·재현은 검증 안 됨 |

- Remotion 설치(공식): `claude plugin marketplace add remotion-dev/claude-code-plugin` 후 `claude plugin install remotion@remotion` (또는 `npx skills add remotion-dev/skills`). 설치 방법이 바뀌었을 수 있어 README 확인 필요. 아직 설치하지 않음.
- 커뮤니티 스킬: digitalsamba Claude-Code-Video-Toolkit (ffmpeg·Remotion), `/shorts-editor`(70초 영상에 약 40분, 클립 98개), affaan-m 영상 편집 스킬. 품질·관리 상태는 확인 못 함. 설치 전에 스킬 내용을 읽어야 한다.
- 우리 환경 확인: WSL ffmpeg 6.1.1에 `drawtext` 필터가 있어 글자 넣기가 동작했다 (한 사례는 ffmpeg에 해당 필터가 없어 실패). 한글은 DejaVu 폰트에 없어 한글 폰트 확인 필요.
- CapCut을 Claude Code와 직접 연동하는 방법은 찾지 못했다.
- 출처: [Remotion 에이전트 스킬 사용법(Tella)](https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code), [Claude Code로 영상 편집(Kapwing)](https://www.kapwing.com/resources/how-to-edit-videos-with-claude-code-free-ai-video-editing-skill/), [영상 편집 자동화(MindStudio)](https://www.mindstudio.ai/blog/automate-video-editing-claude-code), [Claude Code Video Toolkit](https://github.com/wilwaldon/Claude-Code-Video-Toolkit), [Claude로 숏폼 편집 워크플로(tilnote)](https://tilnote.io/pages/6af98989e798a84fdf823439), [450원 AI 쇼츠 후기(gpters)](https://www.gpters.org/nocode/post/create-ai-shorts-video-QsMbDiR0FQyvKmC), [Remotion으로 Claude를 영상 감독으로(apidog)](https://apidog.com/kr/blog/claude-code-remotion)

## 7. FreeCAD Part Design 입문 영상·자료 (2026-12-31)

**질문:** FreeCAD로 첫 부품(스케치→Pad→Pocket)을 만들 때 볼 영상은?

**결론:** 공식 위키의 "Creating a simple part with PartDesign"(약 1시간)을 따라 하는 것이 가장 직접적이고, 영상은 DigiKey Part 2와 JOKO Engineering이 후보다. 한국어 영상은 찾지 못했다.

| 자료 | 종류 | 비고 |
|---|---|---|
| 공식 위키 PartDesign 튜토리얼 | 글 | 스케치·Pad·Pocket, 약 1시간 |
| DigiKey Intro to FreeCAD Part 2 | 영상 | 구속조건·Part Design |
| JOKO Engineering Part Design | 유튜브 32편 | 2022년 제작, 버전 차이 가능 |

- 근거: 웹 검색 2회(2026-12-31). 위키 튜토리얼 일부는 FreeCAD 0.17 기준으로 적혀 있어 1.x 메뉴와 다를 수 있다. 일부 Udemy 강의는 1.1 이상에서 달라진 점이 많아 개정했다고 밝힌다.
- 확인 못 한 것: 영상 길이·최신 버전 호환, 한국어 영상, 우리가 쓰는 FreeCAD 26.3과의 일치 여부.
- 반영 위치: [01-so101/study/VIDEOS.md](../01-so101/study/VIDEOS.md) 4번 CAD 입문
