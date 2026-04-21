from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. 定义state（可选）
class HelloState(TypedDict):
    """
    定义HelloState状态，包含名字和打招呼字段
    """
    name: str
    greeting: str

# 2. 定义节点node
def greet(state: HelloState) -> dict:
    """
    打招呼节点，根据名字生成打招呼信息
    """
    return {"greeting": f"Hello, {state['name']}!"}

def add_emoji(state: HelloState) -> dict:
    """
    添加emoji节点，在打招呼信息中添加emoji
    """
    return {"greeting": f"{state['greeting']} 😊"}


# 3. 构建图
graph = StateGraph(HelloState)

# 4. 添加节点到图中
graph.add_node("greet", greet)
graph.add_node("add_emoji", add_emoji)

# 5. 构建边
graph.add_edge(START,"greet")
graph.add_edge("greet","add_emoji")
graph.add_edge("add_emoji",END)

# 6. 编译图
app = graph.compile()

# 7. 运行图
result = app.invoke({"name": "LangGraph"})
print(result)

# 打印图片边和节点信息
print(app.get_graph().print_ascii())
print("="*50)

# 打印mermaid格式
print(app.get_graph().draw_mermaid())