from openai  import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.responses.create(
   model='gpt-6-sol',
   input="Como dar Helo world em java e c#",
)

print(response.output_text)