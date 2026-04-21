"""
LangGraph Reducer函数演示 - operator.add Reducer（字符串追加）
"""

import operator
from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

# 3. operator.add Reducer（字符串追加）
class StringAddState(TypedDict):
    #data: Annotated[List[int], None]  #默认覆盖
    data: Annotated[str, operator.add] # （字符串追加）


def producer_1(state: StringAddState) -> dict:
    return {"data": "hello"}


def producer_2(state: StringAddState) -> dict:  
    return {"data": "world"}


def run_demo():
    builder = StateGraph(StringAddState)
    # 注册节点
    builder.add_node("producer1", producer_1)
    builder.add_node("producer2", producer_2)
    # 顺序执行边
    builder.add_edge(START, "producer1")
    builder.add_edge("producer1", "producer2")
    builder.add_edge("producer2", END)

    graph = builder.compile()
    result = graph.invoke({"data": ""})
    print(f"初始状态: {{'data': ''}}")      
    print(f"执行结果: {result}\n")


if __name__ == "__main__":
    run_demo()