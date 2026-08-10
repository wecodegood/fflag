import openai


from dotenv import load_dotenv
import os 

load_dotenv('CREDS.env')

url = os.getenv('API_URL')
api = os.getenv('API_KEY')

msgList = [
    {"role": "system", "content": "You are a helpful AI."}
]

client = openai.OpenAI(
    base_url=url,
    api_key=api
)


def chat(prompt):
    msgList.append(
        {"role": "user", "content": prompt}
    )

    response = client.chat.completions.create(
        model="default",
        messages=msgList
    )
    
    rep = response.choices[0].message.content
    msgList.append(
        {"role": "assistant", "content": rep}
    )
    return rep



print(
    chat("hello i am bob")
)


print(
    chat("what is my name? i just told it to you")
)
    
    