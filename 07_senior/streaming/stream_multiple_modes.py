"""
LangGraph 多模式流演示
"""

from typing import Annotated, List, TypedDict

from langgraph.graph import END, START, StateGraph


# 定义状态
class MyState(TypedDict):
    question: str
    answer: str
    confidence: float  # 置信度
    steps: list  # 执行步骤


# 定义节点
def think(state: MyState):
    """
    思考节点，根据问题生成回答
    """
    question = state["question"]
    steps = [f"分析问题: {question}", "检索相关知识", "生成回答"]
    return {"steps": steps}


def respond(state: MyState):
    """
    响应节点，根据思考结果生成回答
    """
    question = state["question"]
    if "天气" in question:
        answer = "天气晴朗"
        confidence = 0.9
    elif "时间" in question:
        answer = "当前时间是12:00"
        confidence = 0.8
    else:
        answer = "这是一个关于未知主题的神秘笑话。"
        confidence = 0.5
    return {"answer": answer, "confidence": confidence}


def reflect(state: MyState):
    """
    反思节点，根据回答和置信度生成反思
    """
    answer = state["answer"]
    confidence = state["confidence"]
    steps = state.get("steps", [])

    steps.append(f"验证答案: {answer}")
    steps.append(f"验证置信度: {confidence}")

    if confidence > 0.8:
        reflection = f"回答: {answer} 置信度: {confidence} 反思: 回答置信度较高"
    elif confidence > 0.5:
        reflection = f"回答: {answer} 置信度: {confidence} 反思: 回答置信度中等"
    else:
        reflection = f"回答: {answer} 置信度: {confidence} 反思: 回答置信度较低"

    steps.append(f"结论: {reflection}")
    return {"steps": steps}


def main():
    """
    主函数，演示多模式流
    """
    # 构建图
    builder = StateGraph(MyState)

    # 添加节点
    builder.add_node("think", think)
    builder.add_node("respond", respond)
    builder.add_node("reflect", reflect)

    # 添加边
    builder.add_edge(START, "think")
    builder.add_edge("think", "respond")
    builder.add_edge("respond", "reflect")
    builder.add_edge("reflect", END)

    # 编译图
    graph = builder.compile()
    print(graph.get_graph().print_ascii())

    # 执行图
    initial_state = {"question": "天气如何？"}
    print("初始状态:", initial_state)
    print("\n开始执行图...")

    print("1. 使用 values 模式")
    for chunk in graph.stream(initial_state, stream_mode="values"):
        print(chunk)

    print("\n2. 使用 updates 模式")
    for chunk in graph.stream(initial_state, stream_mode="updates"):
        print(chunk)

    print("\n3. 同时使用values，updates模式")
    for mode, chunk in graph.stream(initial_state, stream_mode=["values", "updates"]):
        print(f"  [{mode}]: {chunk}")
    print("\n=== 演示完成 ===")


if __name__ == "__main__":
    main()
