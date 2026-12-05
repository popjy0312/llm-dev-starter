# LLM 개발 환경의 설계 근거

| 운영 중 생기는 문제 | 적용해 볼 방법 | 근거 |
|---|---|---|
| 모든 작업에 긴 지침을 넣으면 중요한 조건을 찾기 어렵고 문맥 비용이 늘어난다. | 공통 지침은 짧게 쓰고 상세한 절차는 해당 작업에서 읽는다. | [OpenAI의 저장소 설계 사례](https://openai.com/index/harness-engineering/) · [저장소 지침 효과 비교 연구](https://arxiv.org/abs/2602.11988) |
| 새 세션이 이전 세션의 진행 보고를 읽고 완료 상태를 잘못 판단할 수 있다. | 다음 담당자가 마지막 결과를 다시 확인할 명령이나 관찰 근거를 남긴다. | [Anthropic의 장기 실행 에이전트 실험](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) |
| 병렬 작업자가 같은 파일을 편집하거나 서로의 결과를 기다린다. | 독립적으로 확인 가능한 작업을 나누고, 한 담당자가 합친 결과를 검증한다. | [Cursor의 병렬 개발 실험](https://cursor.com/blog/scaling-agents) |
| 모델이나 스킬을 바꾸면 이전에 해결한 오류가 재발할 수 있다. | 자주 발생하거나 영향이 큰 실패에서 작은 재현 사례를 추출해 변경 전후를 비교한다. | [OpenAI의 과거 장애 재현 사례](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) |

각 자료는 특정 팀이나 실험 환경에서 얻은 결과다. 지침을 추가하거나 검증을 넓힐 때는 해당 프로젝트에서 발생한 실패, 재작업 또는 비용을 기준으로 판단한다.
