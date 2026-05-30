from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

llm = ChatOllama(model="deepseek-r1:14b")

messages = [
    SystemMessage(content="당신은 친절한 AI 어시스턴트입니다.")
]

print("챗봇을 시작합니다. 종료하려면 'exit' 또는 'quit'을 입력하세요.\n")

while True:
    user_input = input("User: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("챗봇을 종료합니다.")
        break

    if not user_input:
        continue

    messages.append(HumanMessage(content=user_input))
    response = llm.invoke(messages)
    messages.append(AIMessage(content=response.content))

    print(f"AI: {response.content}\n")