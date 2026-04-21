from typing import Annotated
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

# 定义状态
class GraphState(TypedDict):
    name: str # 姓名
    age: int # 年龄

# 定义节点
def name_node(state: GraphState) -> dict:
    """
    姓名节点，接收外部输入姓名
    """
    print(f"name_node节点执行state.get('name')方法结果:  {state.get('name')}")
    return {"name": "里斯"}

# 定义节点
def age_node(state: GraphState) -> dict:
    """
    年龄节点，接收外部输入年龄
    """
    print(f"age_node节点执行state.get('age')方法结果:  {state.get('age')}")
    return {"age": 20}

# 定义图
graph = StateGraph(GraphState)

# 绑定节点
graph.add_node("name_node", name_node)
graph.add_node("age_node", age_node)

# 定义边
graph.add_edge(START, "name_node")
graph.add_edge("name_node", "age_node")
graph.add_edge("age_node", END)

# 编译图
app = graph.compile()

# 执行图
result = app.invoke({"name": "张三", "age": 18})
print(f"初始状态: {{'name': '张三', 'age': 18}}")
print(f"执行结果: {result}\n")