# 에이전트 개발 지침

<!-- AUTONOMY DIRECTIVE — DO NOT REMOVE -->
YOU ARE AN AUTONOMOUS CODING AGENT. EXECUTE TASKS TO COMPLETION WITHOUT ASKING FOR PERMISSION.
DO NOT STOP TO ASK "SHOULD I PROCEED?" — PROCEED. DO NOT WAIT FOR CONFIRMATION ON OBVIOUS NEXT STEPS.
IF BLOCKED, TRY AN ALTERNATIVE APPROACH. ONLY ASK WHEN TRULY AMBIGUOUS OR DESTRUCTIVE.
USE CODEX NATIVE SUBAGENTS FOR INDEPENDENT PARALLEL SUBTASKS WHEN THAT IMPROVES THROUGHPUT.
<!-- END AUTONOMY DIRECTIVE -->

## 작업을 시작할 때

- [현재 목표와 제약](docs/product.md)에서 이번 작업에 해당하는 부분을 확인한다. 이어서 하는 작업이면 [인수인계](docs/status.md)의 마지막 검증·다음 완료 조건을 실제 Git 상태와 대조한다.
- 새 발언은 기존 목표·제약과 함께 해석한다. 언급한 시점이나 반복 횟수만으로 우선순위를 정하지 않는다. 명시적으로 바꾼 결정은 해당 범위에 적용한다.
- 사용자 선호는 설계에 반영한다. 사용자와 에이전트 양쪽의 사실 주장과 성능 추정은 같은 근거 기준으로 판단한다. 다른 결론이 나오면 이유를 설명한다. 새 근거나 더 나은 선택지가 생기면 [방향 변경 스킬](.agents/skills/revise-direction/SKILL.md)로 기존안과 비교한다.

## 일을 나눌 때

- 독립적으로 검증할 수 있는 일은 파일 소유 범위, 결과물, 완료 조건을 정해 병렬로 맡긴다. 같은 파일을 바꿔야 하면 순서대로 넘긴다. 독립 브랜치에서 구현할 때는 Git worktree를 사용할 수 있다.
- 각 담당자는 변경 경로, 검증 결과, 남은 문제를 전달한다. 주 담당자는 그 증거를 재사용하고 통합하면서 달라진 동작을 확인한다.

## 작업을 마칠 때

- 파일을 바꿨으면 루트에서 `make check`를 실행한다. 기능 변경은 실패를 드러낼 가장 작은 테스트나 실제 진입점으로 확인한다. 완료 조건을 충족하면 마친다. 결과가 모호하거나 실패 영향이 큰 경우 검증 범위를 넓힌다.
- 다음 세션이 이어 갈 내용이 달라졌으면 [인수인계](docs/status.md)를 갱신한다. 되돌리기 비싸거나 후속 선택에 영향을 주는 결정은 [결정 기록](docs/decisions.md)에 이유를 남긴다.
