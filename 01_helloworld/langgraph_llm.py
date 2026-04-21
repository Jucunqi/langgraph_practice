
from os import getenv
from typing import Annotated, TypedDict
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

# 定义State
class MyState(TypedDict):
    """
    定义State，包含参数消息集合
    """
    messages: Annotated[list[str], add_messages]

# 初始化大模型
llm = init_chat_model(
    model="qwen3.6-plus",
    model_provider="openai",
    api_key=getenv("AliQwen_API"),  
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model_kwargs={"reasoning_effort": "none"}
)

parser = StrOutputParser()
# 定义节点
def add_message(state: MyState) -> dict:
    """
    调用大模型，把消息添加到消息集合中
    """
    # 调用大模型
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

# 构建图
graph = StateGraph(MyState)

# 4. 添加节点到图中
graph.add_node("add_message", add_message)

# 5. 构建边
graph.add_edge(START,"add_message")
graph.add_edge("add_message",END)

# 6. 编译图
app = graph.compile()

# 7. 运行图
result = app.invoke({"messages": "请用一句话解释什么是 LangGraph。"})
print(result)

# 8. 打印图片边和节点信息
print(app.get_graph().print_ascii())
print("="*50)

# 9. 打印mermaid格式
print(app.get_graph().draw_mermaid())