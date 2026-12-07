from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path


load_dotenv()
caminho = Path(__file__).parent / 'audio.mp3'

cliente = OpenAI()



with open(caminho, "rb") as arquivo:
    transcricao = cliente.audio.transcriptions.create(
        file=arquivo,
        model='whisper-1',
        language='pt'
    )


print(transcricao)
# print(caminho)

