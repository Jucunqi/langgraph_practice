"""
LangGraph Reducer函数演示 - 自定义Reducer（数值相乘）
"""
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

def custom_mul_reducer(state: int, delta: int) -> int:
    """
    自定义Reducer函数 - 数值相乘
    """
    if state == 0:
        state = 1
    state *= delta
    print(f"custom_mul_reducer函数执行后state.get('data')方法结果:  {state}")
    return state
class NumberMulState(TypedDict):
    #data: Annotated[List[int], None]  #默认覆盖
    data: Annotated[int, custom_mul_reducer] # （数值相乘）

# 自定义Reducer（数值相乘）
def producer_1(state: NumberMulState) -> dict:
    return {"data": 5}

# 自定义Reducer（数值相乘）
def producer_2(state: NumberMulState) -> dict:
    return {"data": 2}

# 创建图
graph = StateGraph(NumberMulState)
# 注册节点
graph.add_node("producer1", producer_1)
graph.add_node("producer2", producer_2)
# 顺序执行边
graph.add_edge(START, "producer1")
graph.add_edge("producer1", "producer2")
graph.add_edge("producer2", END)

# 编译图
app = graph.compile()

# 执行图
result = app.invoke({"data": 0})
print(f"初始状态: {{'data': 0}}")
print(f"执行结果: {result}\n")
