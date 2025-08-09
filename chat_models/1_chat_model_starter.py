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

result = llm.invoke("What is the capital of India")

print(result.content)