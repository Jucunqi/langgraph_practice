"""
使用messages流模式，从图中的任何部分（包括节点、工具、子图或任务）逐token输出
messages模式的流式输出是一个元组(message_chunk, metadata)，其中：
        message_chunk：来自大语言模型（LLM）的令牌或消息片段。
        metadata：一个包含图节点和大语言模型调用详情的字典元数据。
"""

from typing import TypedDict
from langchain.chat_models import init_chat_model
from os import getenv

from langgraph.graph import END, START, StateGraph

# 定义state
class MyState(TypedDict):
    question: str
    answer: str

def node(state: MyState) -> MyState:
    """
    节点函数，根据问题生成回答
    """

    print("开始调用node节点")
    llm = init_chat_model(
        model="qwen3.6-plus",
        model_provider="openai",
        api_key=getenv("AliQwen_API"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        model_kwargs={"reasoning_effort": "none"}
    )

    response = llm.invoke([
        ("human", state["question"])
    ])
    print("llm invoke 结束",end="\n\n")
    return {"answer": response}

def main():
    """
    主函数，执行图的调用
    """
    graph = (
        StateGraph(MyState)
        .add_node("node", node)
        .add_edge(START, "node")
        .add_edge("node", END)
        .compile()
    )

    inputs = {"question": "帮我生成一个200字的小学生作文，主题为我的一天"}

    # 执行图
    for chunk,metadata in graph.stream(inputs, stream_mode="messages"):
        print(chunk.content, end="")


if __name__ == "__main__":
    main()
