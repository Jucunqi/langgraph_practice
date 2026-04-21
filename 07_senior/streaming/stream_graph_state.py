"""
流图模式，并在图执行时流式输出其状态。updatevalues
updates在图的每一步后，将更新流向状态。
values在图的每一步后，流出状态的---> 全部值。
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


# 定义状态
class MyState(TypedDict):
    topic: str
    joke: str

# 定义节点
def refine_topic(state: MyState) -> dict:
    return {"topic": state["topic"] + "and cats"}

def generate_joke(state: MyState) -> dict:
    return {"joke": f"a joke about {state['topic']}"}

def main():
    graph = (
        StateGraph(MyState)
        .add_node("refine_topic", refine_topic)
        .add_node("generate_joke", generate_joke)
        .add_edge(START, "refine_topic")
        .add_edge("refine_topic", "generate_joke")
        .add_edge("generate_joke", END)
        .compile()
    )

    # updates在图的每一步后，将更新流向状态。
    updates = graph.stream({"topic": "funny things"}, stream_mode="updates")
    for update in updates:
        print(update)

    print("*" * 30)

    # values在图的每一步后，流出状态的---> 全部值。
    values = graph.stream({"topic": "funny things"}, stream_mode="values")
    for value in values:
        print(value)

if __name__ == "__main__":
    main()
