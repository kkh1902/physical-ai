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
| 7 | 2026-12-15 | 메카트로닉스·로봇 HW 입문서 (한국어판 중심) |
| 8 | 2026-12-15 | 쉬운 HW 입문 자료, 보유 책 2권 확인 시도 |
| 9 | 2026-12-15 | 책으로 HW 감 잡기: 쉬운 회로·아두이노 입문서 |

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

## 7. 메카트로닉스·로봇 HW 입문서 (2026-12-15)

**질문:** 제어·펌웨어·회로 등 HW 감을 잡을 수 있는 한국어 책이 있나?
**결론:** 한 권으로 다 해결하는 책은 확인하지 못했다. 한국어로는 Bolton 「메카트로닉스」 번역서가 가장 넓게 다루는 후보이고, 기구학은 Modern Robotics 한국어판이 후보다. 둘 다 서점에서 목차 확인이 먼저다.

| 분야 | 후보 | 확인된 것 | 확인 못 한 것 |
|---|---|---|---|
| 메카트로닉스 전반 | W. Bolton, Mechatronics (번역서) | 알라딘에 씨아이알(CIR) 2018.1 출간, 옮긴이 노태정·박희재·부광석·홍대선으로 표시 | 한글 제목, 원서 몇 판 번역인지, 교보·예스24 정보 |
| 기구학·제어 | Modern Robotics (Lynch & Park) | 저자 소개 페이지에 "한국어판 구입 가능"이라고 안내 | 한글 제목, 출판사, 출간연도 |
| 메카트로닉스(영문) | Samanta, Introduction to Mechatronics (Springer, 2023) | 회로·센서·액추에이터·마이크로컨트롤러(Arduino, C++)를 한 권에 다룬다고 소개 | 번역서 없음(확인 못 함), 난이도 |
| 센서 | Regtien, Sensors for Mechatronics (Elsevier) | 센서 원리 중심 | 한국어판, 입문자 적합성 |
| 로봇공학 개요 | 「로봇 공학의 기초와 응용」 (교보 전자책, 2025.3) | 메카트로닉스·센서를 다룬다고 소개 | 펌웨어·제어 분량, 품질 |

- 한국어 "메카트로닉스 입문" 도서 목록은 검색 결과에서 거의 나오지 않았다. 알라딘 카테고리 페이지만 나왔다.
- 위키독스 「로봇은 숙녀의 소양이기에」: 목차에 기구학, PID 제어, ROS와 임베디드가 있으나 정식 도서인지 온라인 책인지 확인 못 함.
- 제가 책 내용을 읽은 것이 아니라 상품·소개 페이지의 설명만 본 것이다.
- 다음에 할 일: 교보문고·예스24·알라딘에서 "메카트로닉스 Bolton"으로 목차 확인, Bolton 번역서의 정확한 제목과 판 확인.
- 출처: [Modern Robotics (Northwestern)](https://hades.mech.northwestern.edu/index.php/Modern_Robotics), [알라딘 메카트로닉스 카테고리](https://www.aladin.co.kr/shop/wbrowse.aspx?CID=44829), [Samanta 책 소개(MathWorks)](https://kr.mathworks.com/academia/books/introduction-to-mechatronics-samanta.html), [Bolton 영문판(Pearson)](https://www.pearson.com/store/en-ca/p/mechatronics-electronic-control-systems-in-mechanical-and-electrical-engineering/P200000003775/9781292250977), [교보 전자책](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000011164891), [위키독스](https://wikidocs.net/book/17761)

## 8. 쉬운 HW 입문 자료와 보유 책 확인 (2026-12-15)

**질문:** Bolton 메카트로닉스는 어렵다. 더 쉬운 HW 입문 자료는? 그리고 보유한 책(엥지유니버스 피지컬 AI, VLA 입문)은 어떤 책인가?
**결론:** 쉬운 후보는 실습 중심 온라인 책 2개다. 보유 책 2권은 제목·저자 없이는 검색으로 특정하지 못했다.

| 자료 | 내용 | 주의 |
|---|---|---|
| tilnote 「센서와 모터로 시작하는 실전 로봇 만들기」 (무료 온라인) | 아두이노·ESP32·라즈베리파이로 센서, 모터 구동, 전원, 제어를 실습. 기초 회로부터 라인트레이서까지 | 종이책 아님, 품질 검증 안 됨 |
| wikidocs 아두이노 하드웨어 코딩 입문서 | LED 켜기부터 버튼·센서·모터까지, 이론보다 실습 | 집필 중인 원고라고 표시됨 |

- 입문 자료를 고를 때는 모터 드라이버(예: L298N)와 별도 전원을 다루는지 확인하는 것이 좋다고 검색 결과에서 공통으로 언급됨.
- 보유 책: "엥지유니버스" 이름은 검색에 나오지 않았다. VLA 입문 책도 한국어 종이책으로 특정되는 것이 없었다. 비슷한 주제로 『피지컬 AI 메가 트렌드』(최홍섭·원미레, 위즈덤하우스)가 나오지만 사용자의 책인지는 확인 못 함.
- VLA 입문 참고 자료(온라인): tilnote 「VLA와 Physical AI: 로봇의 다음 세대」, 인프런 「Physical AI 개론: 모방학습과 VLA 원리 이해」 (강의).
- 다음에 할 일: 보유 책 표지의 제목·저자·출판사 확인, 쉬운 HW 자료는 목차를 직접 열어 보기.
- 출처: [tilnote 센서와 모터로 시작하는 실전 로봇 만들기](https://tilnote.io/books/6a05cbbcc9380346b3cbfbdb.md), [wikidocs](https://wikidocs.net/309935), [tilnote VLA와 Physical AI](https://tilnote.io/books/6a16ebe7bbdbcae87fd743cd), [인프런 Physical AI 개론](https://www.inflearn.com/course/introduction-to-phys)

- 추가 확인 (2026-12-15): 보유 책 『피지컬 AI 시스템 설계』(엥지유니버스 저, 한빛미디어)는 한빛미디어·알라딘·교보문고·예스24 페이지가 검색에 나와 실존을 확인했다. 목차는 1부 피지컬 AI 시대, 2부 핵심 아키텍처(LLM 플래닝, PaLM-E, RT 계열, VLA, 듀얼 시스템, 장면 그래프), 3부 실전 개발(행동 데이터, 시뮬레이터, 합성 데이터, 파인튜닝, 온디바이스, 지속 학습, 개발자 로드맵). 출간일은 서점별로 6/17, 6/25, 6/26으로 다르게 표기됨 (종이책·전자책 차이로 추정, 확인 못 함). 「VLA 로보틱스 입문」은 여전히 확인 못 함. 출처: [한빛미디어](https://www.hanbit.co.kr/books/B5960109847?code=B5960109847), [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=396485688), [교보문고](https://product.kyobobook.co.kr/detail/S000220340251)

## 9. 책으로 HW 감 잡기: 쉬운 회로·아두이노 입문서 (2026-12-15)

**질문:** 책으로 HW 감을 잡고 싶다. 쉬운 한국어 책은?
**결론:** 로봇 목적이면 회로 원리 책 1권 + 아두이노 예제 책 1권이면 충분해 보인다. 모두 서점 소개글만 본 것이다.

| 책 | 성격 | 소개글에서 확인한 것 |
|---|---|---|
| 『팅커캐드&아두이노』 (최훈, 길벗) | 회로 원리 | 키트 없이 팅커캐드로 회로를 그리며 전압·전류 기초를 다룸, 29,800원, 2022.11 |
| 『예제로 쉽게 배우는 아두이노』 (김진환·장성용, 생능) | 아두이노 첫 책 | 전자·C 언어 기초 없는 비전공자 대상, 예제별 회로와 스케치 |
| 『모두의 아두이노』 (다카모토 다카요리, 길벗) | 그림 위주 | 센서 예제로 회로 공작 익힘, 16,000원 |
| 『한 권으로 끝내는 아두이노 입문+실전(종합편)』 (서민우, 앤써북) | 프로젝트 | 2025 개정판, 약 380쪽, 130여 개 프로젝트, 19,800원 |
| 『처음 만나는 전자회로』 (한빛) | 이론 | 공학계열 학생 대상이라 비전공자에게는 어려울 수 있음 |

- 로봇에 맞는 순서 제안: 회로 원리(팅커캐드&아두이노) → 아두이노 예제 → 모터 드라이버·전원은 tilnote 「센서와 모터로 시작하는 실전 로봇 만들기」로 보완. 이 순서는 제 제안이다.
- 확인 못 한 것: 목차 전체, 최신 판, 모터 드라이버·전원 설계를 다루는 정도, 재고·가격(서점별 변동).
- 출처: [길벗 팅커캐드&아두이노](https://www.gilbut.co.kr/book/view?bookcode=BN003553), [알라딘 예제로 쉽게 배우는 아두이노](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=159930760), [길벗 모두의 아두이노](https://www.gilbut.co.kr/book/view?bookcode=BN001477&perdevice=pc), [교보 한 권으로 끝내는 아두이노](https://product.kyobobook.co.kr/detail/S000216026365), [알라딘 처음 만나는 전자회로](https://www.aladin.co.kr/m/mproduct.aspx?ItemId=274125387), [tilnote 센서와 모터](https://tilnote.io/books/6a05cbbcc9380346b3cbfbdb.md)
