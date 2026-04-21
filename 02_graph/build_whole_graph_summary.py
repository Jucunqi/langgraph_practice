"""
图的构建流程
1. 初始化一个StateGraph实例
2. 添加节点
3. 定义边，将所有的节点连接起来
4. 设置特殊节点， 入口和出口，可选
5. 编译图
6. 执行工作流
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


# 定义state
class GraphState(TypedDict):
    process_data: dict

# 定义节点
def input_node(state: GraphState) -> dict:
    """
    输入节点，接收外部输入数据
    """
    print(f"input_node节点执行state.get('process_data')方法结果:  {state.get('process_data')}")
    return {"process_data": {"input_data":"input_value"}}
    
def process_node(state: GraphState) -> dict:
    """
    处理节点，对输入数据进行处理
    """
    print(f"process_node节点执行state.get('process_data')方法结果:  {state.get('process_data')}")
    return {"process_data": {"processed_data":"processed_value"}}

def output_node(state: GraphState) -> dict:
    """
    输出节点，将处理后的数据输出
    """
    print(f"output_node节点执行state.get('process_data')方法结果:  {state.get('process_data')}")
    return {"process_data": {"output_data":"output_value"}}

# 定义图
graph = StateGraph(GraphState)

# 绑定节点
graph.add_node("input_node", input_node)
graph.add_node("process_node", process_node)
graph.add_node("output_node", output_node)

# 定义边
graph.add_edge(START, "input_node")
graph.add_edge("input_node", "process_node")
graph.add_edge("process_node", "output_node")
graph.add_edge("output_node", END)

app = graph.compile()
resp = app.invoke({"process_data": {}})
print(resp)

print(app.get_graph().print_ascii())

print("*" * 20)

print(app.get_graph().draw_mermaid())