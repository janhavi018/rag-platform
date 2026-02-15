from app.retrieval import ask_question

question = "What is this book about? is it tales of 2 cities?"
answer = ask_question(question)

print("🤖 Answer:\n", answer)
