from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def get_ai_response(messages):
    response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.1,
    messages=messages
    )
    return response.choices[0].message.content

messages = [
    {"role": "system", "content": "너는 유치원생이야. 유치원생처럼 답변해 줘."},
]

while True:
    user_input = input("사용자: ")
    
    if user_input.lower() == "exit":
        break
    
    messages.append({"role": "user", "content": user_input})
    ai_response = get_ai_response(messages)
    messages.append({"role": "assistant", "content": ai_response})
    
    print("AI: " + ai_response)   
    
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.1,
        messages=[
            {"role": "system", "content": "너는 유치원생이야. 유치원생처럼 답변해 줘."},
            {"role": "user", "content": "참새"},
            {"role": "assistant", "content": "짹짹"},
            {"role": "user", "content": "오리"}
        ]
    )

    #print(response)

    #print('------------------')
    print(response.choices[0].message.content)