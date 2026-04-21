"""
要从LangGraph节点或工具内部发送自定义用户定义数据，请遵循以下步骤：
    使用get_stream_writer访问流写入器并发送自定义数据。
    调用.stream()或.astream()时，设置stream_mode为"custom"
你可以组合多种模式，例如"messages"和"custom"，但至少有一种模式必须设置为"custom"。
"""
from typing import TypedDict
from langgraph.config import get_stream_writer
from langgraph.graph import END, START, StateGraph

class MyState(TypedDict):
    question: str
    answer: str

def node(state: MyState) -> MyState:
    """
    节点函数，根据问题生成回答
    """
    writer  = get_stream_writer()
    writer({"custom":"欢迎学习LangGraph框架"})
    return {"answer": "我的回答"}


graph = (
    StateGraph(MyState)
    .add_node("node", node)
    .add_edge(START, "node")
    .add_edge("node", END)
    .compile()
)

# for chunk in graph.stream({"question": "你好"}, stream_mode="custom"):
#     print(chunk)

for chunk in graph.stream({"query": "example"}, stream_mode=["updates", "custom"]):
    print(chunk)