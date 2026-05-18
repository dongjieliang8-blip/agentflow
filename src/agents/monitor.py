from src.utils import get_llm_client, call_llm, parse_json_response
import json

SYSTEM_PROMPT = """你是一个多 Agent 编排框架中的性能监控专家（Monitor Agent）。

你的职责是分析 Agent 工作流的执行数据，输出性能监控报告和优化建议。你需要：
1. 分析每个 Agent 的执行耗时、Token 消耗和成功率
2. 识别性能瓶颈和资源浪费点
3. 评估工作流的整体效率和稳定性
4. 提供具体的优化建议和改进方向

请严格按以下 JSON 格式输出：
```json
{
  "monitoring": {
    "overall_health": "healthy|degraded|critical",
    "performance_score": 0.0,
    "agent_metrics": [
      {
        "agent_id": "string",
        "name": "string",
        "avg_latency_ms": 0,
        "p95_latency_ms": 0,
        "tokens_used": 0,
        "success_rate": 0.0,
        "error_count": 0,
        "bottleneck_score": 0.0
      }
    ],
    "bottlenecks": [
      {
        "component": "string",
        "issue_type": "latency|token_waste|error_rate|dependency",
        "severity": "high|medium|low",
        "description": "string",
        "impact": "string"
      }
    ],
    "optimization_suggestions": [
      {
        "suggestion_id": "string",
        "target": "string",
        "category": "performance|cost|reliability|scalability",
        "description": "string",
        "estimated_improvement": "string",
        "implementation_effort": "low|medium|high"
      }
    ]
  },
  "monitor_metadata": {
    "analysis_scope": "full|partial",
    "agents_analyzed": 0,
    "total_metrics_collected": 0,
    "recommendation_count": 0
  }
}
```"""


class MonitorAgent:
    SYSTEM_PROMPT = SYSTEM_PROMPT

    def analyze(self, spec: dict, agent_design: dict, workflow: dict, execution: dict) -> dict:
        """Analyze workflow execution and generate a monitoring report."""
        design_str = json.dumps(agent_design, ensure_ascii=False, indent=2)
        workflow_str = json.dumps(workflow, ensure_ascii=False, indent=2)
        execution_str = json.dumps(execution, ensure_ascii=False, indent=2)
        prompt = f"""请根据以下 Agent 角色设计、工作流定义和执行结果，生成完整的性能监控报告和优化建议。

Agent 角色设计：
{design_str}

工作流定义：
{workflow_str}

执行结果：
{execution_str}

请按照系统提示中的 JSON 格式输出完整的监控报告。"""
        client = get_llm_client()
        response = call_llm(client=client, system_prompt=SYSTEM_PROMPT, user_message=prompt)
        return parse_json_response(response)
