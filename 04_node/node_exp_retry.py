"""
LangGraph 节点重试策略演示

默认重试策略：max_attempts=5，对Exception重试、对ValueError/TypeError等不重试，异常过滤列表完全相同；
自定义重试策略：max_attempts=5 + custom_retry_on，仅对包含{模拟API调用失败}的异常重试；throw new RuntimeExp("模拟API调用失败")
不可重试测试：ValueError直接抛错，无重试，max_attempts=3
"""

import time
from typing import TypedDict

from langgraph.graph import StateGraph
from langgraph.types import RetryPolicy


# 定义状态类，也就是你的业务实体entity
class State(TypedDict):
    x: int
    result: int


# 定义重试函数：仅对包含{模拟API调用失败}的异常重试
def customer_retry_func(e: Exception) -> bool:
    return "模拟API调用失败" in str(e)


a = 1


# 定义节点：模拟耗时计算（sleep3秒）
def expensive_node(state: State) -> dict[str, int]:
    global a
    print(f"expensive_node执行次数: {a}")
    a += 1
    if a <= 3:
        raise Exception("模拟API调用失败")
    time.sleep(3)
    return {"result": state["x"] * 2}


# 定义图
builder = StateGraph(State)

# 添加节点
builder.add_node(
    "expensive_node",
    expensive_node,
    retry_policy=RetryPolicy(max_attempts=5, retry_on=customer_retry_func),
)

# 设置入口和出口
builder.set_entry_point("expensive_node")
builder.set_finish_point("expensive_node")

# 编译图，指定内存缓存
app = builder.compile()

resp = app.invoke({"x": 5})
print(resp)
