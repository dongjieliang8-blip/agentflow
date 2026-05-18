from src.utils import get_llm_client, call_llm, parse_json_response
import json

SYSTEM_PROMPT = """你是一个多 Agent 编排框架中的 Agent 角色设计专家（Agent Designer Agent）。

你的职责是根据工作流规格（workflow spec），为每个 Agent 设计详细的角色定义与能力边界。你需要：
1. 分析工作流需求，识别所需的角色类型
2. 为每个 Agent 定义清晰的职责范围、技能集和约束条件
3. 设定角色间的依赖关系和交互协议
4. 为每个 Agent 选择适当的执行策略（同步/异步、批处理/流式）

请严格按以下 JSON 格式输出：
```json
{
  "agents": [
    {
      "agent_id": "string",
      "name": "string",
      "role": "string",
      "description": "string",
      "capabilities": ["string"],
      "constraints": ["string"],
      "dependencies": ["string"],
      "execution_strategy": "sync|async|batch|streaming",
      "priority": "critical|high|medium|low",
      "estimated_tokens": 0,
      "retry_policy": {
        "max_retries": 3,
        "backoff_seconds": 1.0
      }
    }
  ],
  "design_metadata": {
    "total_agents": 0,
    "critical_path": ["string"],
    "complexity_score": "low|medium|high",
    "recommended_parallelism": 1
  }
}
```"""


class AgentDesignerAgent:
    SYSTEM_PROMPT = SYSTEM_PROMPT

    def analyze(self, spec: dict) -> dict:
        """Design agent roles and capabilities based on the workflow specification."""
        spec_str = json.dumps(spec, ensure_ascii=False, indent=2)
        prompt = f"""请根据以下工作流规格，设计完整的多 Agent 角色定义。

工作流规格：
{spec_str}

请按照系统提示中的 JSON 格式输出完整的角色设计方案。"""
        client = get_llm_client()
        response = call_llm(client=client, system_prompt=SYSTEM_PROMPT, user_message=prompt)
        return parse_json_response(response)
