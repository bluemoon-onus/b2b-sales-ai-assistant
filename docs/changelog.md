# 변경 이력 (Changelog)

## [Unreleased]

### 계획된 작업
- Supabase pgvector 세팅
- 문서 임베딩 파이프라인
- 파인튜닝 JSONL 데이터셋 작성
- Next.js 프로젝트 초기화
- UI 컴포넌트 (v0 생성)
- RAG + 파인튜닝 파이프라인 연결
- Vercel 배포

---

## [0.2.0] — 2026-12-04 — 무료 데모 모드

### Changed
- 실시간 생성(유료 API: Jina·Supabase·Claude·OpenAI) 기본 OFF — `NEXT_PUBLIC_LIVE_GENERATION=true`일 때만 동작
- `/api/generate`: 플래그가 꺼져 있으면 외부 호출 없이 503 반환
- 데모 화면: 시나리오 8개(한국어 4·영어 4) 선택 → 미리 생성한 샘플 이메일 표시 ("AI 에이전트로 생성한 샘플")
- `lib/ai.ts`·`route.ts`: Anthropic·Supabase 클라이언트를 호출 시점에 생성 (키 삭제 후에도 라우트 로드 가능)

### Added
- `data/samples.json` — 샘플 이메일 8개. 같은 프롬프트·모델(Claude Haiku 4.5 / 파인튜닝 gpt-4o-mini)과 `data/documents` 기반 RAG(Jina 임베딩, 유사도 0.5 이상 상위 3개)로 생성. Supabase 프로젝트가 조회되지 않아 검색은 로컬에서 수행

### 되돌리기
- Vercel에 `NEXT_PUBLIC_LIVE_GENERATION=true` 설정 후 재배포 (Supabase 프로젝트 복구·재임베딩 필요)

---

## [0.1.0] — 2026-03-30

### Added
- 프로젝트 초기화
- `docs/requirements.md` — 요구사항 분석 문서
- `docs/changelog.md` — 변경 이력 문서
- `docs/todo.md` — 할일 목록
- `docs/architecture.md` — 시스템 아키텍처
- `README.md` — 프로젝트 소개

### Decided
- 기술 스택 확정: Next.js + OpenAI API + Supabase pgvector + Vercel
- RAG 역할: "무엇을 말할지" (제품 자료 검색)
- 파인튜닝 역할: "어떻게 말할지" (회사 톤앤매너 학습)
- 모델: gpt-4o-mini 파인튜닝
