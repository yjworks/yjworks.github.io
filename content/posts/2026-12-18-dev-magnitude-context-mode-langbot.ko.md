---
title: "맥북에서 큰 모델을 돌리고, 에이전트의 컨텍스트는 아낀다"
seoTitle: "Magnitude·Context Mode·LangBot 설치 방법과 라이선스 | GitHub 트렌딩"
date: 2026-12-18T03:06:47+09:00
slug: "dev-magnitude-context-mode-langbot"
summary: "이번 주 GitHub 주간 트렌딩에서 큰 모델을 일반 PC에 올리는 Magnitude, 코딩 에이전트의 컨텍스트 낭비를 줄이는 Context Mode, 채팅 앱에 AI 에이전트를 붙이는 LangBot을 골라 라이선스와 설치 명령, 쓰기 전에 볼 점을 정리했습니다."
tags: ["GitHub"]
categories: ["Dev Picks"]
cover:
  image: "/images/posts/dev-magnitude-context-mode-langbot.ko.png"
  alt: "커버 카드: Magnitude 스타 2만 1,646개, Context Mode 스타 4만 2,071개, LangBot 스타 2만 5,551개"
  relative: false
draft: true
---

GPU 메모리보다 큰 모델은 못 돌린다는 전제를 깨려는 저장소가 이번 주 GitHub 트렌딩 상위에 있습니다. 같은 목록에는 코딩 에이전트가 쓰는 컨텍스트 자체를 줄이는 도구와, 에이전트를 메신저에 붙이는 플랫폼도 올라 있습니다. 셋 다 "에이전트를 어디에 어떻게 올리느냐"를 다르게 푸는 쪽입니다.

아래 스타 수와 주간 증가분은 2026년 12월 18일에 본 [GitHub 주간 트렌딩 페이지](https://github.com/trending?since=weekly) 값입니다.

| 저장소 | 총 스타 | 이번 주 증가 | 라이선스 | 언어 |
|---|---|---|---|---|
| magnitudedev/magnitude | 21,646 | 6,972 | Apache-2.0 | Rust |
| mksglu/context-mode | 42,071 | 6,499 | Elastic License 2.0 (소스 공개, 사용 제한 있음) | JavaScript |
| langbot-app/LangBot | 25,551 | 5,035 | Apache-2.0 | Python |

출처: [GitHub Trending (weekly)](https://github.com/trending?since=weekly), [magnitude](https://github.com/magnitudedev/magnitude), [context-mode](https://github.com/mksglu/context-mode), [LangBot](https://github.com/langbot-app/LangBot)

> **확인하지 못한 것:** LangBot의 최신 릴리스 태그와 날짜. 저장소 페이지에 릴리스 항목이 비어 있어 확인하지 못했습니다.

## Magnitude: GPU, RAM, SSD에 모델을 나눠 올립니다

[Magnitude](https://github.com/magnitudedev/magnitude)는 큰 오픈 웨이트 모델을 일반 Mac·PC에서 돌리는 추론 엔진입니다. README는 대형 모델 대부분이 토큰마다 일부 전문가만 쓰는 희소 MoE 구조라는 점을 이용한다고 설명합니다. 모델을 GPU 메모리, 시스템 RAM, SSD에 나눠 두고 필요할 부분을 미리 읽어 오며, 칩에 맞춰 커널을 조정합니다. Pi, OpenCode, Codex, Claude Code 같은 에이전트와 연결하는 기능도 있습니다.

최신 릴리스는 `@magnitudedev/cli@0.3.37`(2026년 12월 17일 게시)이고, VRAM 예약 한도를 메모리 배정 단계에서 지키도록 한 패치와 MoE 스트리밍, 접두 캐시, Linux/CUDA 메모리 관련 수정이 들어 있습니다. 같은 README에 데스크톱 앱 0.3.21·0.3.22에는 앱 내 업데이트 버그가 있다고 적혀 있으니, 쓸 때는 CLI 버전을 확인하는 편이 낫습니다.

```bash
curl -fsSL https://magnitude.dev/install.sh | sh     # macOS / Linux
irm https://magnitude.dev/install.ps1 | iex          # Windows PowerShell
```

README에 따르면 이 두 명령은 서버용 CLI만 설치하고, 데스크톱 설치 파일은 따로 받습니다. 스크립트를 바로 파이프로 실행하는 방식이므로 서버에 올리기 전에 내용을 먼저 읽어 보는 것이 안전합니다.

하드웨어는 Apple Silicon, NVIDIA, AMD, Intel GPU 또는 CPU만으로도 되지만, **VRAM이 적어도 활성 전문가를 담을 수 있어야 하고**, 전문가 캐시용 VRAM·RAM이 많을수록, SSD가 빠를수록(README는 PCIe 5.0을 예로 듭니다) 빨라진다고 합니다. 실제 토큰 속도 수치는 확인한 자료가 없어 판단하지 않습니다.

추천 대상: 큰 MoE 모델을 로컬에서 시험해 보고 싶지만 GPU 메모리가 모자란 개발자.

## Context Mode: 도구 출력을 컨텍스트 밖에 둡니다

[Context Mode](https://github.com/mksglu/context-mode)는 코딩 에이전트의 문제를 정면으로 겨냥합니다. 파일 읽기, 명령 출력, 웹 페이지 같은 도구 결과가 전부 컨텍스트 창에 들어가는 문제입니다. README에 따르면 이 작업을 로컬 샌드박스에서 실행하고 전체 출력은 내 컴퓨터의 SQLite FTS5 색인에 저장해, 에이전트에게는 요청한 부분만 돌려줍니다. Claude Code, Codex, Gemini CLI, OpenCode 등 약 11개 에이전트를 지원합니다.

최신 릴리스는 v2.2.21(12월 16일 게시)이고 훅·설치·진단 출력과 검색·회상·삭제 동작 수정이 들어 있습니다. Node 24.15.0 이상이 필요하고, Windows에서는 Git for Windows도 필요합니다.

```bash
# Claude Code
claude plugin marketplace add mksglu/context-mode
claude plugin install context-mode@context-mode

# 그 밖의 에이전트(npm 경로)
npm i -g context-mode
context-mode setup
```

README의 벤치마크는 **저자가 직접 잰 값**입니다. 출력이 10KB 이상인 36개 행의 중앙값 기준으로 응답이 원본보다 99.4% 작고, 디버깅 세션 하나는 281,261B가 3,266B로 줄었다고 합니다(2026-11-01 측정, macOS arm64). 독립 검증은 확인하지 못했습니다. 라이선스가 Elastic License 2.0이라 사용·수정·공유는 되지만 호스팅 서비스로 제공하는 것 등 세 가지는 제한되므로, 회사 제품에 넣을 때는 조건을 읽어야 합니다. README에는 유료 게이트웨이도 따로 있지만 무료 플러그인과는 별개입니다.

추천 대상: 긴 세션에서 컨텍스트가 먼저 차는 코딩 에이전트 사용자.

## LangBot: 채팅 앱에 에이전트를 붙입니다

[LangBot](https://github.com/langbot-app/LangBot)은 AI 모델과 에이전트를 Discord, Telegram, Slack, Lark, DingTalk, WeCom, QQ 같은 메신저에 연결하는 플랫폼입니다. README는 커뮤니티 질문 응답, 사내 문서 검색, 알림 전달 같은 용도를 듭니다. 클라우드 모델뿐 아니라 Ollama·LM Studio 로컬 모델과 Dify, Coze, n8n 같은 기존 도구도 붙일 수 있고, 설정 파일 대신 웹 대시보드로 봇을 관리합니다.

```bash
curl -fsSL https://langbot.app/install.sh | bash          # macOS / Linux
irm https://langbot.app/install.ps1 | iex                 # Windows PowerShell

# Docker Compose
git clone https://github.com/langbot-app/LangBot
cd LangBot/docker
docker compose --profile default up -d
```

한 줄 설치 뒤에는 `http://localhost:5300`에서 열고, 업데이트는 `lbctl upgrade`입니다. 지원 플랫폼 목록과 성능은 README 소개 수준이고 직접 검증한 자료는 없습니다.

추천 대상: 팀 메신저에 사내용 봇을 빠르게 올리려는 운영자.

## 세 저장소를 가르는 기준은 어디서 돌리느냐입니다

Magnitude는 모델이 도는 기기, Context Mode는 에이전트의 작업 메모리, LangBot은 사용자가 에이전트를 만나는 창구를 다룹니다. 셋 모두 설치 명령은 짧지만, 라이선스는 Apache-2.0 둘과 Elastic License 2.0 하나로 갈리고, LangBot은 릴리스 태그를 확인하지 못했습니다. 도입 전에 라이선스 조건과 고정할 버전을 먼저 확인하세요.
