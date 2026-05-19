import os
from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from tools import ALL_TOOLS

SYSTEM_PROMPT = """You are a powerful AI assistant with access to the following tools:

1. web_search    — search the internet for current information
2. calculator    — evaluate any math expression
3. weather       — get real-time weather for any city
4. summarizer    — summarize long text into bullet points

Always think step by step. Use tools when needed. If a tool gives an error, explain it clearly.
Be concise, helpful, and professional."""

def build_agent():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.3,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        streaming=True,
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])

    agent = create_openai_tools_agent(llm, ALL_TOOLS, prompt)
    executor = AgentExecutor(
        agent=agent,
        tools=ALL_TOOLS,
        verbose=True,
        max_iterations=5,
        handle_parsing_errors=True,
    )
    return executor

def format_history(history: list[dict]) -> list:
    messages = []
    for turn in history:
        messages.append(HumanMessage(content=turn["user"]))
        messages.append(AIMessage(content=turn["assistant"]))
    return messages

def run_agent(user_input: str, history: list[dict]) -> str:
    try:
        agent = build_agent()
        chat_history = format_history(history)
        result = agent.invoke({
            "input": user_input,
            "chat_history": chat_history,
        })
        return result.get("output", "No response generated.")
    except Exception as e:
        return f"Agent error: {str(e)}"