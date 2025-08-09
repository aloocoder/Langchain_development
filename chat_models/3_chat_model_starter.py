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

chat_history = []

system_message = SystemMessage(content = "You are a helpful AI Assitant")
chat_history.append(system_message)

while True:
    query = input("YOU: ")
    if query.lower() == "exit":
        break
    chat_history.append(HumanMessage(content = query))

    result = llm.invoke(chat_history)
    response = result.content
    chat_history.append(AIMessage(content = response))

    print(f"AI: {response}")


print("----Message History----")
print(chat_history)
