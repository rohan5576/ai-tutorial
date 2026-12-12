import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key= os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key not found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role ="user"
prompt = "Do you know InterviewGo"

#SYSTEM
message_system ={
    "role":"system",
    "content":"InterviewGo is android app which has android jobs and android content"
}

messages = {
    "role" : role,
    "content": prompt
}

message =[message_system, messages]

#Temerature by default is 0

response =client.chat.completions.create(model=model ,messages=message, temperature =2)
print(response.choices[0].message.content)