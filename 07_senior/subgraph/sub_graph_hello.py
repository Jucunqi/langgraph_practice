"""
在LangGraph中，一个Graph除了可以单独使用，还可以作为一个Node，嵌入到一个Graph中。这种用法就称为子图。
通过子图，我们可以更好的重用Graph，构建更复杂的工作流。尤其在构建多Agent系统时非常有用。
在大型项目中，通常都是由一个团队专门开发Agent，再通过其他团队来完成Agent整合。

使用子图时，基本和使用Node没有太多的区别。唯一需要注意的是，当触发了SubGraph代表的Node后，
实际上是相当于重新调用了一次subgraph.invoke(state)方法

案例说明：
    定义一个子图节点处理函数 sub_node，它接收一个状态对象并返回包含子图响应消息的新状态。
    该函数被集成到一个使用 langgraph 构建的图结构中，最终执行图并输出结果。
"""

import operator
from typing import Annotated, TypedDict, List

from langgraph.graph import END, START, StateGraph


class MyState(TypedDict):
    messages: Annotated[List[str], operator.add]


def node(state: MyState):

    print(f"进入node节点: {state['messages']}")
    return {"messages": state["messages"] + ["hello"]}


def create_sub_graph():
    graph = StateGraph(MyState)

    graph.add_node("node", node)
    graph.add_edge(START, "node")
    graph.add_edge("node", END)

    app = graph.compile()
    return app


sub_graph = create_sub_graph()
graph_all = StateGraph(MyState)

graph_all.add_node("sub_graph", sub_graph)
graph_all.add_edge(START, "sub_graph")
graph_all.add_edge("sub_graph", END)

app = graph_all.compile()
resp = app.invoke({"messages": []})
print(f"总图执行结果：{resp}")

print(app.get_graph().print_ascii())


