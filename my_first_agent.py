from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

# Set up the FREE local AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.7
)

print("🤖 Testing FREE Multi-Agent System...")
print("=" * 50)

# Agent 1: Researcher
print("\n📚 Agent 1 (Researcher) is thinking...")
research_prompt = [
    SystemMessage(content="You are a research agent. Provide brief, factual information."),
    HumanMessage(content="What are the main benefits of AI in healthcare? Keep it to 2-3 sentences.")
]
research_response = llm.invoke(research_prompt)
print(f"Research: {research_response.content}")

# Agent 2: Summarizer  
print("\n✍️ Agent 2 (Summarizer) is thinking...")
summary_prompt = [
    SystemMessage(content="You are a summarizer. Make things concise and clear."),
    HumanMessage(content=f"Summarize this in one sentence: {research_response.content}")
]
summary_response = llm.invoke(summary_prompt)
print(f"Summary: {summary_response.content}")

print("\n" + "=" * 50)
print("✅ Multi-agent system completed!")