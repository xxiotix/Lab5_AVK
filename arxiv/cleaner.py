import json
from rich.table import Table
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))


def cleaner(text: str) -> tuple[list[str], list[str]]:

    tokens_raw = word_tokenize(text)

    tokens_clean = [
        token.lower()
        for token in tokens_raw
        if token.isalpha()
        if len(token) > 2
        and token.lower() not in stop_words
    ]

    return tokens_raw, tokens_clean

if __name__ == "__main__":
    console = Console()

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:

        task_load = progress.add_task("Завантаження корпусу...", total=1)
        with open("data/corpus.json", encoding="utf-8") as f:
            data = json.load(f)
        progress.advance(task_load)

        task_join = progress.add_task("Збірка тексту...", total=len(data))
        texts = []
        for item in data:
            texts.append(item["text"])
            progress.advance(task_join)
        full_text = " ".join(texts)

        task_clean = progress.add_task("Очищення тексту...", total=1)
        tokens_raw, tokens_clean = cleaner(full_text)
        progress.advance(task_clean)

    table = Table(title="Порівняння корпусів", show_lines=True)
    table.add_column("Неочищений", style="yellow", no_wrap=True)
    table.add_column("Очищений корпус", style="green", no_wrap=True)

    preview = 30
    for raw, clean in zip(tokens_raw[:preview], tokens_clean[:preview]):
        table.add_row(raw, clean)

    console.print(table)

    console.print(f"\n[bold]Всього токенів:[/bold]")
    console.print(f"  Неочищений: [yellow]{len(tokens_raw):,}[/yellow]")
    console.print(f"  Очищений: [green]{len(tokens_clean):,}[/green]")
    console.print(f"  Унікальних (raw): [yellow]{len(set(tokens_raw)):,}[/yellow]")
    console.print(f"  Унікальних (clean): [green]{len(set(tokens_clean)):,}[/green]")

