# LLM 개발 스타터

여러 코딩 에이전트가 같은 지침을 읽고, 세션이 바뀌어도 제품의 목표와 검증 결과를 이어받기 위한 GitHub 템플릿이다.

## 새 프로젝트 시작

1. GitHub에서 **Use this template → Create a new repository**를 선택한다. 새 프로젝트의 소유자와 공개 범위를 정한 뒤 저장소를 만들고 로컬에 복제한다.
2. [제품 방향](docs/product.md)에 첫 목표, 확정된 제약, 완료 조건을 적는다. [인수인계](docs/status.md)에 첫 작업을 남기고 이 README의 도입부를 프로젝트에 맞게 바꾼다.
3. Git, Make, Python 3.11이 있는 환경에서 저장소 루트의 `make check`를 실행한다. 기본 검사는 오프라인으로 문서 링크, 스킬 정의, 클라이언트 연결을 확인한다. 제품 테스트가 생기면 [Makefile](Makefile)에 해당 명령을 추가한다.

기존 프로젝트에 도입할 때는 현재 AGENTS.md·Makefile·CI·클라이언트 설정과 비교해 필요한 항목만 병합한다. 템플릿에서 생성한 프로젝트는 독립적으로 변경되므로 공통 지침의 후속 변경도 차이를 검토해 선택적으로 반영한다.

## 파일을 어디서 바꾸나

| 내용 | 원본 |
|---|---|
| 공통 작업 원칙, 병렬 작업, 검증 종료 기준 | [AGENTS.md](AGENTS.md) |
| 목표·가설, 장기 결정, 다음 세션의 시작점 | [제품 방향](docs/product.md) · [결정 기록](docs/decisions.md) · [인수인계](docs/status.md) |
| 새로운 근거를 평가하고 확정된 변경을 반영하는 절차 | [방향 변경 스킬](.agents/skills/revise-direction/SKILL.md) |
| 지침을 짧게 유지하고 일을 나누는 근거 | [설계 근거](docs/engineering-notes.md) |
| 로컬 검사와 GitHub Actions | [검사 코드](scripts/check_repo.py) · [CI](.github/workflows/check.yml) |

Codex와 Google Antigravity는 루트 지침과 [.agents/skills](.agents/skills)를 사용한다. Claude Code의 AGENTS.md 지원 모드에서는 같은 지침을 읽고, [.claude/skills](.claude/skills) 링크로 같은 스킬을 찾는다. 기존 Gemini CLI용 [설정](.gemini/settings.json)도 포함했다. 심볼릭 링크를 보존하는 Git 체크아웃을 사용한다.
