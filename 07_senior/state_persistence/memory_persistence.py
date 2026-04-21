"""
MemoryPersistence.py
langgraph-checkpoint: 检查点保存器（BaseCheckpointSaver）
的基础接口以及序列化/反序列化接口（SerializerProtocol）
包含用于实验的内存中检查点实现（InMemorySaver）
LangGraph 已内置 langgraph-checkpoint.

LangGraph 1.0 持久化存储演示 - 内存中检查点实现
特点：
    - 数据暂存于内存，程序关闭后数据丢失
    - 无需配置数据库或其他外部存储
    - 适用于本地测试和临时验证工作流逻辑
"""

from typing import Annotated, TypedDict
import operator
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph


# 定义状态
class PersistenceDemoState(TypedDict):
    messages: Annotated[list, operator.add]
    step_count: Annotated[int, operator.add]

# 节点函数
def step_one(state: PersistenceDemoState) -> dict:
    print("执行step_one节点")
    return {"messages": ["step_one"], "step_count": 1}

def step_two(state: PersistenceDemoState) -> dict:
    print("执行step_two节点")
    return {"messages": ["step_two"], "step_count": 2}

def step_three(state: PersistenceDemoState) -> dict:
    print("执行step_three节点")
    return {"messages": ["step_three"], "step_count": 3}


# 构建图
def create_graph():

    graph = StateGraph(PersistenceDemoState)
    graph.add_node("step_one", step_one)
    graph.add_node("step_two", step_two)
    graph.add_node("step_three", step_three)

    graph.add_edge(START, "step_one")
    graph.add_edge("step_one", "step_two")
    graph.add_edge("step_two", "step_three")
    graph.add_edge("step_three", END)

    return graph

def main():
    print("=== 内存中检查点实现演示 ===")

    graph = create_graph()
    app = graph.compile(checkpointer=InMemorySaver())

    # 配置线程ID 用于存储状态 
    config = {"configurable": {"thread_id": "demo_thread"}}

    print("首次执行工作流")

    result = app.invoke({
        "messages": ["开始执行"],
        "step_count": 0,
    }, config)

    print(f"首次执行结果: {result}")

    print("2. 检查存储的状态：")
    saved_state = app.get_state(config)
    print(f"保存的状态: {saved_state}")

    print(f"下一个节点: {saved_state.next}\n")

    # 获取指定线程的完整执行历史（正序： 从最早到最晚，第一步在栈底）
    history = app.get_state_history(config)
    print("3. 检查完整执行历史（正序）：")
    for state in history:
        print(f"当前状态: {state.values}")

    print("*" * 30)

    print("3. 恢复执行工作流：")
    result2 = app.invoke(None, config)

    print(f"恢复执行结果: {result2}")

    print("==== 演示结束 ====")

if __name__ == "__main__":
    main()
