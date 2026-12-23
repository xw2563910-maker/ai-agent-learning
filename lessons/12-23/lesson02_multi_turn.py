from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url=os.getenv('DEEPSEEK_API_URL'),
)

messagens = [{"role" : "system", "content" : "You are a helpful assistant"}]

while True:
    user_input = input("User: ")
    if user_input == "exit":
        break
    else:
        messagens.append({"role" : "user", "content" : user_input})
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=messagens,
            stream=False,
            reasoning_effort="high",
            extra_body={"thinking": {"type": "enabled"}},
        )
        reply = response.choices[0].message.content
        messagens.append({"role" : "assistant", "content" : reply})
        print(reply)
        print(response.usage)
