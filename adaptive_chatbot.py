from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

# Load env
load_dotenv()

# Model
model = ChatOpenRouter(
    model="qwen/qwen3.6-plus:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.4,
    max_tokens=150
)

# Prompt Template
prompt = PromptTemplate.from_template(
    "You are a {role}. Explain {topic} for {audience}. "
    "Keep it clear, concise, and do not repeat."
)

print("🔥 Adaptive AI Chatbot Started (type 'exit' to quit)\n")

while True:
    role = input("Enter role (teacher / architect / etc): ")
    if role.lower() == "exit":
        break

    audience = input("Enter audience (kid / developer / beginner): ")
    topic = input("Enter topic: ")

    # Format prompt
    final_prompt = prompt.format(
        role=role,
        topic=topic,
        audience=audience
    )

    # Call model
    response = model.invoke(final_prompt)

    print("\n🤖 AI Response:")
    print(response.content)
    print("-" * 50)

#     (.venv) PS C:\Users\HP\Documents\GitHub\1st-LLM-Application> python adaptive_chatbot.py
# C:\Users\HP\Documents\GitHub\1st-LLM-Application\.venv\Lib\site-packages\langchain_core\_api\deprecation.py:25: UserWarning: Core Pydantic V1 functionality isn't compatible with Python 3.14 or greater.
#   from pydantic.v1.fields import FieldInfo as FieldInfoV1
# 🔥 Adaptive AI Chatbot Started (type 'exit' to quit)

# Enter role (teacher / architect / etc): teacher
# Enter audience (kid / developer / beginner): kid
# Enter topic: What is electriciy? and explain current and voltage ?

# 🤖 AI Response:
# **Electricity** is a type of energy carried by tiny, invisible particles called electrons. When these particles travel through a wire, they deliver power to lights, toys, and screens.

# **Current** measures how many electrons move past a spot each second. Picture a garden hose: opening the tap wider lets more water flow out, just like a higher current sends more electrons through a circuit.

# **Voltage** is the electrical pressure that gets those electrons moving. Imagine a water tower: the taller the tower, the stronger the force pushing water down the pipes. Higher voltage creates a stronger push to move electrons forward.


# 2nd response:

# (.venv) PS C:\Users\HP\Documents\GitHub\1st-LLM-Application> python adaptive_chatbot.py
# C:\Users\HP\Documents\GitHub\1st-LLM-Application\.venv\Lib\site-packages\langchain_core\_api\deprecation.py:25: UserWarning: Core Pydantic V1 functionality isn't compatible with Python 3.14 or greater.
#   from pydantic.v1.fields import FieldInfo as FieldInfoV1
# 🔥 Adaptive AI Chatbot Started (type 'exit' to quit)

# Enter role (teacher / architect / etc): architect
# Enter audience (kid / developer / beginner): developer
# Enter topic: Explain the Pydantic in Python with some examples?

# 🤖 AI Response:
# **Pydantic: Runtime Data Contracts for Python**

# Pydantic enforces data structure and type contracts at runtime using Python type hints. It validates, coerces, and serializes data at system boundaries, keeping business logic clean and predictable.

# ---

# ### Core Mechanics
# - **Validation:** Checks raw input against annotated types.
# - **Coercion:** Safely converts compatible types (e.g., `"42"` → `42`).
# - **Serialization:** Exports models to `dict`/JSON with controlled output.
# - **Error Reporting:** Returns structured, field-level validation failures.

# ---

# ### Examples (Pydantic v2)

# **1. Basic Model & Usage**
# ```python
