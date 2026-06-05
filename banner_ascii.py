
import pyfiglet
from rich.console import Console
from rich.text import Text

console = Console()

banner = pyfiglet.figlet_format(
    "Mission Control AI",
    font="ansi_shadow"
)

console.print(Text(banner, style="bold #06B6D4"))
