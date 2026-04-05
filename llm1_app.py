from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
import getpass

load_dotenv()

if not os.getenv("OPENROUTER_API_KEY"):
    os.environ["OPENROUTER_API_KEY"] = getpass.getpass("Enter your OpenRouter API key: ")

model = ChatOpenRouter(
    model="qwen/qwen3.6-plus:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.3,
    max_tokens=100
)

prompt = PromptTemplate.from_template(
    "Give a short and clear answer. Do not repeat.\n\nQuestion: {question}"
)

print("Asking the model a question...")

question = input("Enter your question: ")

formatted_prompt = prompt.format(question=question)

response = model.invoke(formatted_prompt)

print(response.content)

# (.venv) PS C:\Users\HP\Documents\GitHub\1st-LLM-Application> python llm1_app.py
# C:\Users\HP\Documents\GitHub\1st-LLM-Application\.venv\Lib\site-packages\langchain_core\_api\deprecation.py:25: UserWarning: Core Pydantic V1 functionality isn't compatible with Python 3.14 or greater.
#   from pydantic.v1.fields import FieldInfo as FieldInfoV1
# Asking the model a question...
# Enter your question: what is langchain ? and what is langchain models ?
# **LangChain** is an open-source framework that simplifies building applications powered by large language models (LLMs) by providing tools to chain prompts, connect to external data/APIs, and manage complex workflows.

# **LangChain models** are not proprietary AI models; they are standardized wrapper classes that let you seamlessly integrate, swap, and interact with third-party LLMs (e.g., OpenAI, Anthropic, open-source models) using a consistent API within the framework.
# (.venv) PS C:\Users\HP\Documents\GitHub\1st-LLM-Application> 