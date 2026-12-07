from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path


load_dotenv()

# caminho = Path(__file__).parent / 'audio.mp3'
# caminho01 = Path(__file__).parent

cliente = OpenAI()

def caminho(name):
    return Path(__file__).parent / name


with open(caminho('audio.mp3'), 'rb') as arquivo:
    transcricao = cliente.audio.transcriptions.create(
        file=arquivo,
        model='whisper-1',
        language='pt', response_format="srt"
    )

print(transcricao)


with open(caminho('legendas.srt'), "w", encoding="utf-8") as arquivo_legendas:
    arquivo_legendas.write(transcricao)