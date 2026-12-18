import sounddevice as sd
import speech_recognition as sr
import pyttsx3, webbrowser, datetime, os
from urllib.parse import quote

CHAVE = ""  # cole aqui sua chave da IA (opcional)

cliente = None
if CHAVE:
    import anthropic
    cliente = anthropic.Anthropic(api_key=CHAVE)

voz = pyttsx3.init()
def falar(texto):
    print("Jarvis:", texto); voz.say(texto); voz.runAndWait()

r = sr.Recognizer()
RATE = 16000

def ouvir(seg=5):
    print("\n>>> FALE AGORA <<<")
    g = sd.rec(int(seg * RATE), samplerate=RATE, channels=1, dtype="int16")
    sd.wait()
    return sr.AudioData(g.tobytes(), RATE, 2)

def perguntar_ia(texto):
    resp = cliente.messages.create(
        model="claude-haiku-5-5", max_tokens=300,
        system="Você é o Jarvis, assistente por voz. Responda em português, em no máximo 2 frases curtas.",
        messages=[{"role": "user", "content": texto}])
    return resp.content[0].text

def executar(cmd):
    if "horas" in cmd:
        falar(datetime.datetime.now().strftime("São %H e %M"))
    elif "data" in cmd or "dia é hoje" in cmd:
        falar(datetime.datetime.now().strftime("Hoje é %d/%m/%Y"))
    elif cmd.startswith("toca"):
        busca = cmd.replace("toca", "", 1).strip()
        falar("Tocando " + busca)
        webbrowser.open("https://www.youtube.com/results?search_query=" + quote(busca))
    elif cmd.startswith("pesquisa"):
        busca = cmd.replace("pesquisa", "", 1).strip()
        falar("Pesquisando " + busca)
        webbrowser.open("https://www.google.com/search?q=" + quote(busca))
    elif cmd.startswith("anota"):
        with open("notas.txt", "a", encoding="utf-8") as f:
            f.write(cmd.replace("anota", "", 1).strip() + "\n")
        falar("Anotado")
    elif "youtube" in cmd:
        webbrowser.open("https://youtube.com")
    elif "chrome" in cmd:
        os.system("start chrome")
    elif "bloco de notas" in cmd:
        os.system("start notepad")
    elif "calculadora" in cmd:
        os.system("start calc")
    elif "código" in cmd or "vs code" in cmd:
        os.system("start code")
    elif "sair" in cmd or "tchau" in cmd:
        falar("Até logo"); return False
    elif cliente:
        try: falar(perguntar_ia(cmd))
        except Exception as e: print("ERRO IA:", e); falar("Não consegui falar com a IA")
    else:
        falar("Não entendi")
    return True

falar("Olá, diga Jarvis e o comando")
while True:
    try:
        cmd = r.recognize_google(ouvir(), language="pt-BR").lower()
    except sr.UnknownValueError:
        continue
    except Exception as e:
        print("ERRO:", e); continue
    print("Você disse:", cmd)
    if "jarvis" not in cmd:
        continue
    cmd = cmd.replace("jarvis", "").strip(" ,.")
    if not executar(cmd):
        break