"""
我们先在不接入大模型的情况下构建一个加减法图工作流，
我们这里自定义两个简单函数：一个是加法函数接收当前State并将其中的x值加1，
另一个是减法函数接收当前State并将其中的x值减2，
然后添加名为addition和subtraction的节点，并关联到两个函数上，最后构建出节点之间的边。
"""

from typing import TypedDict

from langgraph.graph import StateGraph, START, END


# 定义state
class NumberState(TypedDict):
    number: int


# 定义节点
def addition(state: NumberState):
    return {"number": state["number"] + 2}


def subtraction(state: NumberState):
    return {"number": state["number"] - 5}


# 定义图
graph = StateGraph(NumberState)

# 绑定节点
graph.add_node("addition", addition)
graph.add_node("subtraction", subtraction)

# 定义边
graph.add_edge(START, "addition")
graph.add_edge("addition", "subtraction")
graph.add_edge("subtraction", END)

app = graph.compile()
resp = app.invoke({"number": 6})
print(resp)

print(app.get_graph().print_ascii())

print("*" * 20)

print(app.get_graph().draw_mermaid())
