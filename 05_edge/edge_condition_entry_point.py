"""
LangGraph条件边演示

条件边是根据节点的状态动态地决定是否执行下一个节点的边。
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END



# 定义简单的状态
class SimpleState(TypedDict):
    user_input: str
    response: str
    node_visited: str


# 设置路由函数
def route(state: SimpleState) -> str:
    """根据用户输入路由到不同节点"""

    if "hello" in state["user_input"].lower():
        return "node_a"
    else:
        return "node_b"

# 定义节点
def node_a(state: SimpleState) -> SimpleState:
    """节点A - 处理包含'hello'的输入"""
    return {"response": "你也好！", "node_visited": "node_a"}


def node_b(state: SimpleState) -> SimpleState:
    """节点B - 处理不包含'hello'的输入"""
    return {"response": "再见", "node_visited": "node_b"}

# 定义图
builder = StateGraph(SimpleState)

# 添加节点
builder.add_node("node_a", node_a)
builder.add_node("node_b", node_b)

# 设置条件边
builder.add_conditional_edges(
    START,  # 从开始节点
    route,  # 使用路由函数
    ["node_a", "node_b"]  # 可能的目标节点
)

# 添加普通边
builder.add_edge("node_a", END)
builder.add_edge("node_b", END)

# 编译图，指定内存缓存
app = builder.compile()

resp = app.invoke({"user_input": "hello"})
print(resp)

print(app.get_graph().print_ascii())