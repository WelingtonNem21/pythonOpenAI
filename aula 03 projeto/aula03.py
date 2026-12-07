from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

cliente = OpenAI()

response = cliente.responses.create(
    model='gpt-6.2-sol',
    input=[{"role":"user", "content":"quero que aparece mesagem ola mundo print python"}]
)

print(response.output_text)