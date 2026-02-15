from pinecone import Pinecone
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_pinecone import PineconeVectorStore
from app.config import OPENAI_API_KEY, PINECONE_API_KEY


def ask_question(question: str):
    pc = Pinecone(api_key=PINECONE_API_KEY)
    index = pc.Index("rag-index")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=OPENAI_API_KEY
    )

    vectorstore = PineconeVectorStore(
        index=index,
        embedding=embeddings
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 100})

    docs = retriever.invoke(question)

    context = "\n\n".join([d.page_content for d in docs])

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        api_key=OPENAI_API_KEY,
        temperature=0
    )

    prompt = f"""
Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)
    return response.content
