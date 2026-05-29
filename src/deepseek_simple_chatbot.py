from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

llm = ChatOllama(model="deepseek-r1:14b")

messages = [
    SystemMessage(content="당신은 친절한 AI 어시스턴트입니다. 한국어로 답변하세요.")
]

print("챗봇을 시작합니다. 종료하려면 'exit' 또는 'quit'을 입력하세요.\n")

# 멀티턴 대화
while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("챗봇을 종료합니다.")
        break

    if not user_input:
        continue

    # 사용자 메시지 추가
    messages.append(HumanMessage(content=user_input))

    # LLM 호출
    response = llm.invoke(messages)

    # 응답 히스토리에 추가
    messages.append(AIMessage(content=response.content))

    print(f"AI: {response.content}\n")