from typing import TypedDict
from langgraph.config import get_stream_writer
from langgraph.graph import END, START, StateGraph

# 定义状态
class MyState(TypedDict):
    question: str
    answer: str
    progress: list

def node_with_custom_streaming(state: MyState) -> MyState:
    """
    节点函数，根据问题生成回答
    """
    writer  = get_stream_writer()
    # 发送自定义数据（例如，进度更新）
    writer({"custom": "开始生成回答"})
    writer({"progress": "步骤1 正在生成回答", "step": "1"})

    question = state["question"]
    writer({"custom": f"收到问题: {question}"})
    # 模拟回答生成过程
    writer({"progress": "步骤2 正在生成回答", "step": "2"})
    writer({"custom": "回答生成完成"})

    return {"answer": "处理完成，回答生成完成", "progress": state["progress"] + ["处理完成"]}

def main():
    """
    主函数，演示自定义流数据
    """
    # 创建图
    graph = (
        StateGraph(MyState)
        .add_node("node", node_with_custom_streaming)
        .add_edge(START, "node")
        .add_edge("node", END)
        .compile()
    )

    # 执行图
    initial_state = {"question": "你好，你怎么样", "answer": "", "progress": []}
    print("初始状态:", initial_state)
    print("\n开始执行图...")

    for chunk in graph.stream(initial_state, stream_mode=["updates", "custom"]):
        print(chunk)

    print("\n=== 演示完成 ===")

if __name__ == "__main__":
    main()
