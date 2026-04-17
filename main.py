import os
from dotenv import load_dotenv
import streamlit as st

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from typing import TypedDict, Annotated, Sequence
from langgraph.graph.message import add_messages

# =========================
# 1. LOAD ENV
# =========================
load_dotenv()

# =========================
# 2. RAG SETUP
# =========================
loader = PyPDFDirectoryLoader("./resources")
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

embedding = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    collection_name="rag_db"
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# =========================
# 3. TOOL RAG
# =========================

@tool
def retriever_tool(query: str) -> str:
    """Recherche des informations dans les documents PDF via le RAG"""
    docs = retriever.invoke(query)
    return "\n".join([d.page_content for d in docs])

# =========================
# 4. LLM
# =========================
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
llm_with_tools = llm.bind_tools([retriever_tool])

# =========================
# 5. STATE
# =========================
class AgentState(TypedDict):
    messages: Annotated[Sequence, add_messages]

# =========================
# 6. SYSTEM PROMPT
# =========================
SYSTEM_PROMPT = """
Tu es un assistant RAG.
Réponds uniquement avec les informations du contexte.
Si tu ne sais pas, dis: "Je ne sais pas".
"""

# =========================
# 7. NODES
# =========================
def agent_node(state: AgentState):
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + list(state["messages"])
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

def should_continue(state: AgentState):
    last = state["messages"][-1]
    if hasattr(last, "tool_calls") and last.tool_calls:
        return "tools"
    return "end"

# =========================
# 8. GRAPH
# =========================
workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)
workflow.add_node("tools", ToolNode([retriever_tool]))

workflow.set_entry_point("agent")

workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        "end": END
    }
)

workflow.add_edge("tools", "agent")

graph = workflow.compile()

# =========================
# 9. STREAMLIT UI
# =========================
st.title("🤖 Agentic RAG Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Pose ta question...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))

    result = graph.invoke({
        "messages": st.session_state.messages
    })

    response = result["messages"][-1]
    st.session_state.messages.append(response)

# Display
for msg in st.session_state.messages:
    if hasattr(msg, "content"):
        st.write(msg.content)