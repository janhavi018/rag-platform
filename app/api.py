# app/api.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.agent import ask_book_agent  # Use the agent instead of raw RAG

app = FastAPI()

# Serve static CSS/JS
app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "answer": ""})


@app.post("/ask", response_class=HTMLResponse)
def ask(request: Request, question: str = Form(...)):
    answer = ask_book_agent(question)
    return templates.TemplateResponse(
        "index.html", {"request": request, "answer": answer, "question": question}
    )
