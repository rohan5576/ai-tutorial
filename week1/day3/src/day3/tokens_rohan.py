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
prompt1= "Hi"
prompt2= "Explain time to travel to drass, india"
prompt3= "Write a 100 word easy on machine learning"



prompts=[prompt1,prompt2,prompt3]

for prompt in prompts:
   message = {
    "role" : role,
    "content": prompt
}
messages =[message]

#Temerature by default is 0

response =client.chat.completions.create(model=model ,messages=messages, temperature =2,max_tokens =50)
print(response.choices[0].message.content)
usage = response.usage
print(f"Prompt: {prompt}-->your tokens: {usage.prompt_tokens} completion_tokens:{usage.completion_tokens} total tokens:{usage.total_tokens}")
#SYSTEM
