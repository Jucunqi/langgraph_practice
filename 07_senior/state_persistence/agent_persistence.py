"""
LangGraph 状态持久化 - 智能体状态持久化
"""

from langchain.chat_models import init_chat_model
from os import getenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.output_parsers import StrOutputParser
from langsmith.utils import P

parser = StrOutputParser()

llm = init_chat_model(
    model="qwen3.6-plus",
    model_provider="openai",
    api_key=getenv("AliQwen_API"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model_kwargs={"reasoning_effort": "none"},
)

config = {"configurable": {"thread_id": "user-001"}}

message1 = HumanMessage(content="你好,我是章三")
message2 = HumanMessage(content="我是谁?")
agent = create_agent(llm, checkpointer=InMemorySaver())

resp = agent.invoke({"messages": [message1]}, config) 
print(f"第一次调用结果: {resp}")
resp["messages"][-1] = parser.parse(resp["messages"][-1])

resp = parser.parse(["messages"][-1])
print(f"第一次调用结果: {resp}")



resp = agent.invoke({"messages": [message2]}, config)
print(f"第二次调用结果: {resp}")
