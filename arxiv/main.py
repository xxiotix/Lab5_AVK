import json
import os

from laws.zipf import zipf_first_law, zipf_check
from laws.heaps import heaps_law, heaps_check
from cleaner import cleaner
from plots import plot_zipf, plot_heaps
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn

console = Console()
os.makedirs("plots", exist_ok=True)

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

    task_laws = progress.add_task("Підрахунок законів...", total=4)
    zipf_results_raw   = zipf_first_law(tokens_raw);   progress.advance(task_laws)
    zipf_results_clean = zipf_first_law(tokens_clean); progress.advance(task_laws)
    heaps_results_raw   = heaps_law(tokens_raw);        progress.advance(task_laws)
    heaps_results_clean = heaps_law(tokens_clean);      progress.advance(task_laws)

    task_check = progress.add_task("Регресія...", total=4)
    zipf_stats_raw    = zipf_check(zipf_results_raw);    progress.advance(task_check)
    zipf_stats_clean  = zipf_check(zipf_results_clean);  progress.advance(task_check)
    heaps_stats_raw   = heaps_check(heaps_results_raw);  progress.advance(task_check)
    heaps_stats_clean = heaps_check(heaps_results_clean); progress.advance(task_check)

# Закон Ципфа
console.print("\n[bold cyan] ЗАКОН ЦИПФА [/bold cyan]")

console.print("\n[bold yellow]Неочищений - топ 10:[/bold yellow]")
for row in zipf_results_raw[:10]:
    console.print(f"  r={row['rank']:>3}  {row['word']:<20} f={row['frequency']:>6}  f·r={row['f_r']:>8}")
console.print(f"  [dim]slope = {zipf_stats_raw['slope']}  (ідеал ≈ -1.0)[/dim]")

console.print("\n[bold green]Очищений - топ 10:[/bold green]")
for row in zipf_results_clean[:10]:
    console.print(f"  r={row['rank']:>3}  {row['word']:<20} f={row['frequency']:>6}  f·r={row['f_r']:>8}")
console.print(f"  [dim]slope = {zipf_stats_clean['slope']}  (ідеал ≈ -1.0)[/dim]")

console.print(f"\n[bold]Порівняння slope:[/bold]")
console.print(f"  Неочищений: [yellow]{zipf_stats_raw['slope']}[/yellow]")
console.print(f"  Очищений:   [green]{zipf_stats_clean['slope']}[/green]")

# Закон Хіпса
console.print("\n[bold cyan] ЗАКОН ХІПСА [/bold cyan]")

console.print("\n[bold yellow]Неочищений - контрольні точки:[/bold yellow]")
for row in heaps_results_raw[::5]:
    console.print(f"  n={row['n']:>8,}  v={row['v']:>6,}")
console.print(f"  [dim]β = {heaps_stats_raw['beta']}  K = {heaps_stats_raw['K']}[/dim]")

console.print("\n[bold green]Очищений - контрольні точки:[/bold green]")
for row in heaps_results_clean[::5]:
    console.print(f"  n={row['n']:>8,}  v={row['v']:>6,}")
console.print(f"  [dim]β = {heaps_stats_clean['beta']}  K = {heaps_stats_clean['K']}[/dim]")

console.print(f"\n[bold]Порівняння β:[/bold]")
console.print(f"  Неочищений: [yellow]β={heaps_stats_raw['beta']}  K={heaps_stats_raw['K']}[/yellow]  (норма β: 0.4–0.6)")
console.print(f"  Очищений:   [green]β={heaps_stats_clean['beta']}  K={heaps_stats_clean['K']}[/green]  (норма β: 0.4–0.6)")

# ГрафікиF
console.print("\n[bold]Побудова графіків...[/bold]")
plot_zipf(zipf_results_raw,   zipf_stats_raw['slope'],   title="Закон Ципфа -неочищений")
plot_zipf(zipf_results_clean, zipf_stats_clean['slope'], title="Закон Ципфа - очищений")
plot_heaps(heaps_results_raw,   heaps_stats_raw['beta'],   heaps_stats_raw['K'],   title="Закон Хіпса - неочищений")
plot_heaps(heaps_results_clean, heaps_stats_clean['beta'], heaps_stats_clean['K'], title="Закон Хіпса - очищений")

console.print("[bold green]Завершено. Графіки збережені в папку plots/[/bold green]")