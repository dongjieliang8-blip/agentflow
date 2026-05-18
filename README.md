# AgentFlow — 多 Agent 编排框架流水线

基于多 Agent 协作的智能工作流编排系统，由 MiMo API 驱动。

## Architecture / 架构

AgentFlow 采用四阶段 Agent 编排架构：

1. **Agent Designer Agent** — 设计 Agent 角色定义与能力边界，输出角色规格
2. **Workflow Builder Agent** — 构建多 Agent 协作工作流，定义执行顺序与数据流
3. **Executor Agent** — 按工作流规范执行 Agent 任务链，管理状态与异常
4. **Monitor Agent** — 监控 Agent 运行性能，输出瓶颈分析与优化建议

## Installation / 安装

```bash
pip install -r requirements.txt
```

## Configuration / 配置

在项目根目录创建 `.env` 文件：

```
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://token-plan-cn.xiaomimimo.com/v1
DEEPSEEK_MODEL=mimo-v2.5
```

## Usage / 使用

```bash
# 设计 Agent 角色
python -m src.main design --input demo/sample_data/workflow_spec.yaml

# 构建工作流
python -m src.main build --input demo/sample_data/workflow_spec.yaml

# 执行工作流
python -m src.main execute --input demo/sample_data/workflow_spec.yaml

# 监控性能
python -m src.main monitor --input demo/sample_data/workflow_spec.yaml

# 运行完整流水线
python -m src.main run --input demo/sample_data/workflow_spec.yaml --output output/result.json
```

## Project Structure / 项目结构

```
agentflow/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── pipeline.py
│   ├── utils.py
│   └── agents/
│       ├── __init__.py
│       ├── agent_designer.py
│       ├── workflow_builder.py
│       ├── executor.py
│       └── monitor.py
├── demo/sample_data/
│   └── workflow_spec.yaml
├── 截图/
├── requirements.txt
└── README.md
```
