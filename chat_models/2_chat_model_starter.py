from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    # temperature=0,
    # max_tokens=1024,
    # timeout=None,
    # max_retries=2,
)

messages = [
    SystemMessage("You are an expert in Social Media content strategy"),
    HumanMessage("Give a short tip tp create engaging posts on reddit")
]

result = llm.invoke(messages)

print(result.content)