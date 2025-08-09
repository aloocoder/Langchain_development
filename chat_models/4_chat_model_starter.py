from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from google.cloud import firestore
from langchain_google_firestore import FirestoreChatMessageHistory
from dotenv import load_dotenv
load_dotenv() 

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    # temperature=0,
    # max_tokens=1024,
    # timeout=None,
    # max_retries=2,
)

PROJECT_ID = "langchain-7c41a"
SESSION_ID = "user_session_12345679"
COLLECTION_NAME = "chat_history"

print("Initializing Firestore client...")
client = firestore.Client(project = PROJECT_ID)

print("Initializing FIrestore chat Message History..")
chat_history = FirestoreChatMessageHistory(
    session_id = SESSION_ID,
    collection = COLLECTION_NAME,
    client = client
)

print("Chat History Initialized.")
print("Current Chat History:", chat_history.messages)

# system_message = SystemMessage(content = "You are a helpful AI Assitant")
# chat_history.append(system_message)


print("Start chatting with the AI. Type 'exit' to quit.")

while True:
    query = input("YOU: ")
    if query.lower() == "exit":
        break
    chat_history.add_user_message(query)

    result = llm.invoke(chat_history.messages)
    response = result.content
    chat_history.add_ai_message(response)

    print(f"AI: {response}")


# print("----Message History----")
# print(chat_history)
