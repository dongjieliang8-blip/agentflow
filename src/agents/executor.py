from src.utils import get_llm_client, call_llm, parse_json_response
import json

SYSTEM_PROMPT = """你是一个多 Agent 编排框架中的工作流执行专家（Executor Agent）。

你的职责是根据工作流定义和 Agent 角色设计，模拟执行整个多 Agent 工作流。你需要：
1. 按照工作流步骤顺序执行每个 Agent 任务
2. 管理 Agent 间的状态传递和数据流转
3. 处理执行过程中的异常和重试
4. 记录每个步骤的执行结果和性能数据

请严格按以下 JSON 格式输出：
```json
{
  "execution": {
    "execution_id": "string",
    "status": "success|partial|failed",
    "start_time": "string",
    "end_time": "string",
    "duration_seconds": 0,
    "steps": [
      {
        "step_id": "string",
        "agent_id": "string",
        "status": "success|failed|skipped",
        "start_time": "string",
        "end_time": "string",
        "duration_ms": 0,
        "tokens_used": 0,
        "input_summary": "string",
        "output_summary": "string",
        "error": "string|null",
        "retries": 0
      }
    ]
  },
  "results": {
    "final_output": {},
    "intermediate_outputs": {},
    "shared_state": {}
  },
  "execution_metadata": {
    "total_tokens_used": 0,
    "total_duration_seconds": 0,
    "steps_succeeded": 0,
    "steps_failed": 0,
    "steps_skipped": 0,
    "retry_count": 0
  }
}
```"""


class ExecutorAgent:
    SYSTEM_PROMPT = SYSTEM_PROMPT

    def analyze(self, spec: dict, agent_design: dict, workflow: dict) -> dict:
        """Simulate execution of the multi-agent workflow."""
        spec_str = json.dumps(spec, ensure_ascii=False, indent=2)
        design_str = json.dumps(agent_design, ensure_ascii=False, indent=2)
        workflow_str = json.dumps(workflow, ensure_ascii=False, indent=2)
        prompt = f"""请根据以下工作流规格、Agent 角色设计和工作流定义，模拟执行整个多 Agent 工作流。

工作流规格：
{spec_str}

Agent 角色设计：
{design_str}

工作流定义：
{workflow_str}

请按照系统提示中的 JSON 格式输出完整的执行结果。"""
        client = get_llm_client()
        response = call_llm(client=client, system_prompt=SYSTEM_PROMPT, user_message=prompt)
        return parse_json_response(response)
