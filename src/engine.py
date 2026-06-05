import os
from pathlib import Path

from dotenv import load_dotenv
from ollama import Client

from src.telemetria import coletar
from src.alertas import avaliar

load_dotenv()

client = Client(
    host="https://ollama.com",
    headers={
        "Authorization": "Bearer " + os.environ.get("OLLAMA_API_KEY", "")
    }
)


def llm(prompt, system=None, max_tokens=800, temperature=0.3):
    messages = []

    if system:
        messages.append({"role": "system", "content": system})

    messages.append({"role": "user", "content": prompt})

    try:
        resposta = client.chat(
            model="gpt-oss:120b",
            messages=messages,
            options={
                "num_predict": max_tokens,
                "temperature": temperature
            },
            stream=False
        )

        return resposta["message"]["content"].strip()

    except Exception as e:
        return f"Erro ao consultar IA: {e}"


def load_system_prompt():
    path = Path("prompts/system_prompt.md")

    if path.exists():
        return path.read_text(encoding="utf-8")

    return "Você é um assistente."


class MissionEngine:

    def __init__(self):
        self.system_prompt = load_system_prompt()

    def is_ready(self):
        return True

    def status_snapshot(self):
        dados = coletar()
        alertas = avaliar(dados)

        status = "NOMINAL" if not alertas else (
            "CRITICO" if any("críti" in a.lower() for a in alertas) else "ATENCAO"
        )

        linhas = [
            f"STATUS GERAL : {status}",
            "",
            f"Latencia         : {dados['latencia_ms']} ms",
            f"Throughput       : {dados['throughput_mbps']} Mbps",
            f"Temperatura      : {dados['temperatura_transponder']} C",
            f"Saude da antena  : {dados['saude_antena']}%",
            f"Beam steering    : {dados['beam_steering']}",
        ]

        if alertas:
            linhas += ["", "ALERTAS ATIVOS:"]
            for a in alertas:
                linhas.append(f"  ! {a}")

        return "\n".join(linhas)

    def analyze(self, pergunta_usuario):
        dados = coletar()
        alertas = avaliar(dados)

        # Determina status geral via lógica Python
        if not alertas:
            status_geral = "NOMINAL"
        elif any("críti" in a.lower() or "comprometida" in a.lower() for a in alertas):
            status_geral = "CRITICO"
        else:
            status_geral = "ATENCAO"

        # Formata telemetria de forma legível para o prompt
        telemetria_fmt = (
            f"  Latencia         : {dados['latencia_ms']} ms\n"
            f"  Throughput       : {dados['throughput_mbps']} Mbps\n"
            f"  Temperatura      : {dados['temperatura_transponder']} C\n"
            f"  Saude da antena  : {dados['saude_antena']}%\n"
            f"  Beam steering    : {dados['beam_steering']}"
        )

        alertas_fmt = (
            "\n".join(f"  - {a}" for a in alertas)
            if alertas else "  Nenhum alerta ativo."
        )

        prompt = (
            f"PERGUNTA DO OPERADOR:\n{pergunta_usuario}\n\n"
            f"STATUS GERAL (calculado pelo sistema): {status_geral}\n\n"
            f"TELEMETRIA ATUAL:\n{telemetria_fmt}\n\n"
            f"ALERTAS DETECTADOS:\n{alertas_fmt}\n\n"
            f"Responda seguindo a estrutura definida no seu papel."
        )

        return llm(prompt, system=self.system_prompt)
