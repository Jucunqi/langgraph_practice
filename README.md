# LangGraph 练习

本项目是一个完整的 LangGraph 学习教程，从基础概念到高级特性

## 📋 项目简介

LangGraph 是 LangChain 生态系统中的一个库，用于构建具有状态的多参与者应用程序。它通过图（Graph）结构来组织工作流，支持循环、条件分支、状态管理等复杂场景。

本项目涵盖：
- 基础概念与 Hello World
- 图结构构建
- 状态管理与 Reducer
- 节点定义与配置
- 边与条件路由
- 特殊 API 使用
- 高级特性（持久化、流式输出、子图、时间旅行）
- 多智能体系统

## 📁 项目结构

```
langgraph-practice/
├── 01_helloworld/          # 入门示例
│   ├── langgraph_hello.py      # 基础 Hello World
│   ├── langgraph_biz.py        # 业务场景示例
│   └── langgraph_llm.py        # LLM 集成示例
│
├── 02_graph/               # 图结构构建
│   └── build_whole_graph_summary.py
│
├── 03_state/               # 状态管理
│   ├── def_state.py            # 状态定义基础
│   ├── schema/                 # 状态 Schema
│   └── reducers/               # Reducer 示例
│       ├── state_reducer_default.py
│       ├── state_reducer_add_messages.py
│       ├── state_reducer_custom.py
│       ├── state_reducer_operator_add.py
│       ├── state_reducer_operator_add2.py
│       ├── state_reducer_operator_add3.py
│       ├── state_reducer_operator_mul.py
│       └── StateReducersMyChatBot家庭作业.py
│
├── 04_node/                # 节点定义
│   ├── def_node.py             # 节点基础
│   ├── node_cache.py           # 节点缓存
│   └── node_exp_retry.py       # 异常重试
│
├── 05_edge/                # 边与路由
│   ├── edge_normal.py          # 普通边
│   ├── edge_condition.py       # 条件边
│   ├── edge_condition_v2.py    # 条件边 V2
│   ├── edge_entry_point.py     # 入口点
│   └── edge_condition_entry_point.py
│
├── 06_special_api/         # 特殊 API
│   ├── command_demo.py         # Command API
│   ├── send_demo.py            # Send API
│   └── runtime_context_demo.py # 运行时上下文
│
├── 07_senior/              # 高级特性
│   ├── state_persistence/      # 状态持久化
│   │   ├── sqlite_persistence.py
│   │   ├── memory_persistence.py
│   │   └── agent_persistence.py
│   ├── streaming/              # 流式输出
│   │   ├── stream_graph_state.py
│   │   ├── stream_llm_tokens.py
│   │   ├── stream_custom_data.py
│   │   ├── stream_custom_data_simple.py
│   │   └── stream_multiple_modes.py
│   ├── subgraph/               # 子图
│   │   ├── sub_graph_hello.py
│   │   ├── sub_graph_simple.py
│   │   └── sub_graph_pro.py
│   └── time_travel/            # 时间旅行
│       └── time_travel.py
│
├── 08_multi_agent/         # 多智能体系统
│   ├── langgraph_agent.py
│   ├── langgraph_handoff.py
│   ├── supervisor_v0.3.py
│   └── supervisor_v1.0.py
│
├── pyproject.toml          # 项目配置
├── uv.lock                 # UV 锁定文件
└── README.md               # 本文件
```

## 🚀 快速开始

### 环境要求

- Python >= 3.12
- UV 包管理器（推荐）或 pip

### 安装依赖

使用 UV（推荐）：

```bash
uv sync
```

或使用 pip：

```bash
pip install -r requirements.txt
```

### 运行示例

每个目录中的 Python 文件都可以独立运行：

```bash
# 运行 Hello World 示例
python 01_helloworld/langgraph_hello.py

# 运行状态持久化示例
python 07_senior/state_persistence/sqlite_persistence.py

# 运行多智能体示例
python 08_multi_agent/supervisor_v1.0.py
```

## 📚 学习路径

### 第一阶段：基础入门
1. **01_helloworld/** - 理解 LangGraph 基本概念
   - 状态（State）定义
   - 节点（Node）创建
   - 边（Edge）连接
   - 图编译与执行

### 第二阶段：核心概念
2. **02_graph/** - 完整图结构构建
3. **03_state/** - 深入理解状态管理
   - TypedDict 状态定义
   - Reducer 函数（合并策略）
   - 内置 Reducer（operator.add, add_messages）
   - 自定义 Reducer
4. **04_node/** - 节点高级配置
   - 异步节点
   - 重试机制
   - 结果缓存
5. **05_edge/** - 条件路由
   - 普通边与条件边
   - 入口点配置
   - 条件分支逻辑

### 第三阶段：高级 API
6. **06_special_api/** - 特殊功能
   - Command API 动态控制
   - Send API 并行执行
   - 运行时上下文管理

### 第四阶段：高级特性
7. **07_senior/** - 生产级特性
   - **状态持久化**：SQLite、内存、自定义存储
   - **流式输出**：实时获取执行状态和 Token
   - **子图**：模块化图结构
   - **时间旅行**：状态回溯与重放

### 第五阶段：多智能体
8. **08_multi_agent/** - 多智能体系统
   - Agent 定义与交互
   - Handoff 模式
   - Supervisor 监督者模式

## 🔑 核心概念

### 1. State（状态）

状态是 LangGraph 中流经各个节点的数据结构，使用 TypedDict 定义：

```python
from typing import TypedDict

class MyState(TypedDict):
    messages: list[str]
    count: int
```

### 2. Node（节点）

节点是图中的处理单元，接收状态并返回更新：

```python
def my_node(state: MyState) -> dict:
    return {"count": state["count"] + 1}
```

### 3. Edge（边）

边定义节点之间的连接关系：

```python
# 普通边
graph.add_edge("node_a", "node_b")

# 条件边
def router(state: MyState) -> str:
    return "node_a" if state["count"] > 0 else "node_b"

graph.add_conditional_edges("start", router)
```

### 4. Reducer（归约器）

Reducer 定义状态字段的合并策略：

```python
from typing import Annotated
from operator import add

class MyState(TypedDict):
    # 列表追加
    messages: Annotated[list[str], add]
    # 覆盖更新
    count: int
```

## 💾 状态持久化

LangGraph 支持多种状态持久化方式：

### SQLite 持久化

```python
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3

conn = sqlite3.connect("state.db", check_same_thread=False)
checkpointer = SqliteSaver(conn)
app = graph.compile(checkpointer=checkpointer)
```

### 内存持久化

```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)
```

## 🌊 流式输出

支持多种流式模式：

```python
# 流式图状态更新
for event in app.stream(inputs, config, stream_mode="updates"):
    print(event)

# 流式 LLM Token
for token in app.stream(inputs, config, stream_mode="messages"):
    print(token)
```

## 🤖 多智能体系统

使用 Supervisor 模式管理多个 Agent：

```python
from langgraph_supervisor import create_supervisor

workflow = create_supervisor(
    agents=[agent1, agent2],
    model=model,
)
app = workflow.compile()
```

## 📦 主要依赖

- **langgraph**: 核心框架
- **langchain**: LLM 应用框架
- **langchain-openai**: OpenAI 集成
- **langgraph-checkpoint-sqlite**: SQLite 持久化
- **langgraph-supervisor**: 多智能体监督者
- **grandalf**: 图可视化
- **loguru**: 日志记录

## 🔧 开发工具

本项目使用 UV 作为包管理器，配置清华 PyPI 镜像加速下载：

```toml
[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true
```

## 📖 参考资料

- [LangGraph 官方文档](https://langchain-ai.github.io/langgraph/)
- [LangChain 文档](https://python.langchain.com/)
- [LangGraph Supervisor](https://github.com/langchain-ai/langgraph-supervisor)


**Happy Coding with LangGraph! 🚀**
