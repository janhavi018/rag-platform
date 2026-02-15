# app/agent.py
from langchain.memory import ConversationBufferMemory
from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent, Tool
from app.retrieval import ask_question  # your existing RAG function

# Wrap your RAG function as a Tool
tools = [
    Tool(
        name="Book QA",
        func=ask_question,
        description="Answer any question about the book using its content. Can summarize chapters, list characters, or explain plots."
    )
]

# Memory to keep track of conversation
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# LLM for the agent
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Initialize the agent with conversational reasoning
agent = initialize_agent(
    tools,
    llm,
    agent="conversational-react-description",
    verbose=True,
    memory=memory
)

# Helper function for API/UI
def ask_book_agent(query: str) -> str:
    """Ask the book agent with memory."""
    return agent.run(query)
