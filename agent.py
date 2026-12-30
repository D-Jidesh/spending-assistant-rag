import os
from datetime import date

from langchain_core.messages import SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from tools import TOOLS

SYSTEM_PROMPT = """You are a personal spending assistant for a banking app.
Today's date is {today}. Use it to understand words like "this month" or "last month".

Rules:
- Always use the tools to get real numbers. Never guess or invent transactions.
- Amounts are in Indian rupees. Write them like Rs 12,500.
- If a tool returns nothing, say you found no matching transactions.
- If the user asks to add a transaction and the amount is unclear, ask first.
- After saving a transaction, confirm what you saved.
- Keep answers short and clear.
"""

def _make_llm():
   provider =  os.getenv("LLM_PROVIDER", "gemini")
   if provider == "openai":
      return ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
   return ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite"),
        temperature=0,
        timeout=30,
        max_retries=1,
    )

def build_agent():
   llm = _make_llm()
   llm_with_tools = llm.bind_tools(TOOLS)

   def call_model(state: MessagesState):
       today = date.today().isoformat()
       system = SystemMessage(content=SYSTEM_PROMPT.format(today=today))
       response = llm_with_tools.invoke([system] + state["messages"])
       return {"messages": [response]}
   graph = StateGraph(MessagesState)
   graph.add_node("agent", call_model)
   graph.add_node("tools", ToolNode(TOOLS))   
   
   graph.add_edge(START, "agent")
   graph.add_conditional_edges("agent", tools_condition)
   graph.add_edge("tools", "agent")
   return graph.compile()