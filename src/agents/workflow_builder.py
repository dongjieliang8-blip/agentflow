from src.utils import get_llm_client, call_llm, parse_json_response
import json

SYSTEM_PROMPT = """你是一个多 Agent 编排框架中的工作流构建专家（Workflow Builder Agent）。

你的职责是根据 Agent 角色设计和工作流规格，构建完整的多 Agent 协作工作流。你需要：
1. 确定 Agent 执行顺序和并行分支
2. 定义 Agent 间的数据传递格式和管道
3. 配置错误处理和回退策略
4. 设计工作流的检查点和恢复机制

请严格按以下 JSON 格式输出：
```json
{
  "workflow": {
    "name": "string",
    "version": "1.0",
    "description": "string",
    "steps": [
      {
        "step_id": "string",
        "agent_id": "string",
        "step_name": "string",
        "step_type": "transform|aggregate|validate|route",
        "input_mapping": {},
        "output_mapping": {},
        "timeout_seconds": 300,
        "retry_on_failure": true,
        "fallback_step_id": "string|null",
        "parallel_group": "string|null",
        "conditions": {}
      }
    ],
    "data_flow": {
      "shared_state_keys": ["string"],
      "output_format": "json|yaml|text"
    },
    "error_handling": {
      "strategy": "retry|skip|abort|fallback",
      "max_retries": 3,
      "notify_on_failure": true
    },
    "checkpoint": {
      "enabled": true,
      "interval_steps": 1,
      "storage": "memory|disk"
    }
  },
  "build_metadata": {
    "total_steps": 0,
    "parallel_groups": ["string"],
    "estimated_total_tokens": 0,
    "estimated_duration_seconds": 0
  }
}
```"""


class WorkflowBuilderAgent:
    SYSTEM_PROMPT = SYSTEM_PROMPT

    def analyze(self, spec: dict, agent_design: dict) -> dict:
        """Build a multi-agent workflow from the spec and agent design."""
        spec_str = json.dumps(spec, ensure_ascii=False, indent=2)
        design_str = json.dumps(agent_design, ensure_ascii=False, indent=2)
        prompt = f"""请根据以下工作流规格和 Agent 角色设计，构建完整的多 Agent 协作工作流。

工作流规格：
{spec_str}

Agent 角色设计：
{design_str}

请按照系统提示中的 JSON 格式输出完整的工作流方案。"""
        client = get_llm_client()
        response = call_llm(client=client, system_prompt=SYSTEM_PROMPT, user_message=prompt)
        return parse_json_response(response)
