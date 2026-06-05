
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from prompt_toolkit import PromptSession
from prompt_toolkit.styles import Style
from datetime import datetime
import pyfiglet

console = Console()

session = PromptSession(
    style=Style.from_dict({
        "prompt": "#06B6D4 bold"
    })
)


def show_banner():
    banner = pyfiglet.figlet_format(
        "Mission Control",
        font="ansi_shadow"
    )

    console.print(Text(banner, style="bold #06B6D4"))

    console.print(
        Panel.fit(
        (
            "Sistema operacional online.\n\n"
            "Você pode:\n"
            "• perguntar sobre a missão\n"
            "• pedir análise de riscos\n"
            "• verificar falhas operacionais\n"
            "• consultar status da telemetria\n\n"
            "Exemplos:\n"
            "• Como está a missão?\n"
            "• Existe algum risco operacional?\n"
            "• Analise os dados atuais\n"
            "• Há necessidade de intervenção?\n\n"
            "Digite /help para comandos."
        ),
        title="IA Operacional",
        border_style="green"
    )
)


def show_response(text):
    now = datetime.now().strftime("%H:%M")

    console.print(
        Panel(
            text,
            title="◆ Mission Control",
            subtitle=now,
            border_style="#06B6D4"
        )
    )


def run_cli(engine):

    show_banner()

    while True:

        try:
            user_input = session.prompt("❯ ").strip()

        except (KeyboardInterrupt, EOFError):
            break

        if not user_input:
            continue

        if user_input == "/exit":
            break

        if user_input == "/help":
            console.print(
                "Comandos: /help /status /clear /exit"
            )
            continue

        if user_input == "/status":
            show_response(engine.status_snapshot())
            continue

        if user_input == "/clear":
            console.clear()
            show_banner()
            continue

        resposta = engine.analyze(user_input)

        show_response(resposta)
