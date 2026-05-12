import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")  
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

openai_llm=ChatOpenAI(model="gpt-4o-mini")
groq_llm=ChatGroq(model="llama-3.3-70b-versatile")
search_tool=TavilySearchResults(max_results=2)

system_prompt = "act as a AI chatbot wo is smart and helpful"


from langgraph.prebuilt import create_react_agent
agent = create_react_agent(
    groq_llm,
    tools=[search_tool],
    prompt=system_prompt,
    name="Groq-OpenAI Agent"
)

query = "What is the capital of France and what is the current news about it?"
state={"message": query}
response = agent.invoke(state)
print(response)