import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_pinecone import PineconeVectorStore

from src.helper import download_hugging_face_embeddings
from src.prompt import system_prompt

load_dotenv()

PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

if PINECONE_API_KEY:
    os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
if GROQ_API_KEY:
    os.environ["GROQ_API_KEY"] = GROQ_API_KEY

app = FastAPI(title="Medical Chatbot")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

embeddings = download_hugging_face_embeddings()

index_name = "medicalbot"

# Connect to your existing Pinecone index.
docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings,
)

retriever = docsearch.as_retriever(search_type="similarity", search_kwargs={"k": 3})

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.4, max_tokens=500)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
    ]
)

question_answer_chain = create_stuff_documents_chain(llm, prompt)
rag_chain = create_retrieval_chain(retriever, question_answer_chain)

# create_stuff_documents_chain –  At this stage, it does not retrieve any data. It only prepares the process for combining documents with the prompt and sending them to the LLM.

# create_retrieval_chain :– Here you connect two components:
# - retriever: Searches your Pinecone vector database and fetches relevant documents based on the user's question.
# - question_answer_chain: Takes those retrieved documents, combines them with the prompt and sends them to Groq LLM.


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="chat.html")


@app.post("/get", response_class=PlainTextResponse)
async def chat(msg: str = Form(...)):
    print(msg)
    response = rag_chain.invoke({"input": msg})
    print("Response : ", response["answer"])
    return str(response["answer"])


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8080, reload=True)



# print(response)
# {
#     "input": "What is Python?",

#     "context": [
#         Document(page_content="Python is a programming language."),
#         Document(page_content="Python supports OOP.")
#     ],

#     "answer": "Python is a programming language that supports object-oriented programming."
# }


# ********************
# LLM generates the answer
# Your **********create_stuff_documents_chain()*********** sends the prompt to Groq.

# Groq returns:
# "Python is a programming language that supports object-oriented programming."
# At this point, this is just the generated answer string.
# 2. ********create_retrieval_chain()********* collects the results
# When you execute:
# response = rag_chain.invoke({
#     "input": "What is Python?"
# })

# The retrieval chain internally has access to:

# Original input from the user.

# Documents returned by the retriever.

# Answer returned by the LLM.

# It combines these values into a dictionary.