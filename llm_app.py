import getpass
import os

from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

if not os.getenv("OPENROUTER_API_KEY"):
    os.environ["OPENROUTER_API_KEY"] = getpass.getpass("Enter your OpenRouter API key: ")

model = ChatOpenRouter(
    model="qwen/qwen3.6-plus:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.7,      # 🔥 creativity control
    max_tokens=100     # 🔥 limit response length
)

print("Asking the model a question...")

question = input("Enter your question: ")

response = model.invoke(question)

#response = model.invoke("What is the capital of France?")
print(response.content)

parser = StrOutputParser()
parsed_response = parser.invoke(response.content)

print(parsed_response)


# (.venv) PS C:\Users\HP\Documents\GitHub\1st-LLM-Application> python llm_app.py
# C:\Users\HP\Documents\GitHub\1st-LLM-Application\.venv\Lib\site-packages\langchain_core\_api\deprecation.py:25: UserWarning: Core Pydantic V1 functionality isn't compatible with Python 3.14 or greater.
#   from pydantic.v1.fields import FieldInfo as FieldInfoV1
# Asking the model a question...
# Enter your question: what is langchain and its models?
# ### 🔍 What is LangChain?
# **LangChain** is an open-source framework designed to simplify the development of applications powered by **Large Language Models (LLMs)**. It provides a structured set of tools, abstractions, and integrations that help developers:
# - Chain together LLM calls
# - Manage prompts and context
# - Connect to external data sources (databases, APIs, documents)
# - Build stateful, multi-step workflows (agents, RAG pipelines, etc.)
# ### 🔍 What is LangChain?
# **LangChain** is an open-source framework designed to simplify the development of applications powered by **Large Language Models (LLMs)**. It provides a structured set of tools, abstractions, and integrations that help developers:
# - Chain together LLM calls
# - Manage prompts and context
# - Connect to external data sources (databases, APIs, documents)
# - Build stateful, multi-step workflows (agents, RAG pipelines, etc.)