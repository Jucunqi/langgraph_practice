"""
LangGraph 状态持久化 - SQLite 存储
"""

import operator
from typing import Annotated, TypedDict
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from langgraph.graph import END, START, StateGraph
import os

# 定义state
class MyState(TypedDict):

    messages: Annotated[list[str], operator.add]
    step: Annotated[int, None]

# 定义节点
def node1(state: MyState) -> dict:
    return {"messages": ["你好"], "step": 1}

def node2(state: MyState) -> dict:
    return {"messages": ["我是LangGraph"], "step": 2}

def node3(state: MyState) -> dict:
    return {"messages": ["你是谁"], "step": 3}

def create_graph():
    # 构建图
    graph = StateGraph(MyState)

    # 注册节点
    graph.add_node("node1", node1)
    graph.add_node("node2", node2)
    graph.add_node("node3", node3)

    # 注册边
    graph.add_edge(START, "node1")
    graph.add_edge("node1", "node2")
    graph.add_edge("node2", "node3")
    graph.add_edge("node3", END)
    
    return graph




def sqlite_test():

    # 建立SQLite数据库连接
    db_path = os.path.join(os.path.dirname(__file__), "langgraph_state.db")
    conn = sqlite3.connect(db_path,check_same_thread=False)
    # sqliteDB = SqliteSaver(conn)
    # 创建状态表
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS states (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        state TEXT NOT NULL
    )
    """)
    conn.commit()
    print("SQLite数据库连接成功")

def main():

    try:
        graph = create_graph()
        # 获取当前路径下的数据库文件路径
        db_path = os.path.join(os.path.dirname(__file__), "langgraph_state.db")
        conn = sqlite3.connect(db_path,check_same_thread=False)
        sqliteDB = SqliteSaver(conn)
        app = graph.compile(checkpointer=sqliteDB)
        # 定义初始状态
        initial_state = {"messages": [], "step": 0}

        # 同一个用户id下，每次执行都会插入一次新数据，上课时记得修改用户编号或者直接删除D:\\44\\sqlite_data.db
        config = {"configurable": {"thread_id": "user-001"}}

        initial_state = app.get_state(config)
        print(f"Initial state: {initial_state}")

        # 执行图
        result = app.invoke({"messages":[]}, config)
        print(f"Result: {result}")

        print()
        print("====================查看执行后的状态====================")
        # 查看执行后的状态
        final_state = app.get_state(config)
        print()
        print(f"Final state: {final_state}")

        # conn.commit()
        conn.close()
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    print("=== LangGraph 状态持久化 - SQLite 存储 ===")
    main()
