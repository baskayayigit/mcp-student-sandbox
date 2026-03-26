from pathlib import Path
from typing import Iterable, List

TAX_RATE = 1.15
LOG_FILE = Path("log.txt")


def calculate_total(amount: float, tax_rate: float = TAX_RATE) -> float:
    return amount * tax_rate


def format_total(total: float) -> str:
    return f"Total: {total:.2f}"


def write_log(totals: Iterable[float], log_file: Path = LOG_FILE) -> None:
    with log_file.open("a", encoding="utf-8") as file:
        file.write(f"{list(totals)}\n")


def process_data(data: Iterable[float]) -> List[float]:
    totals = [calculate_total(item) for item in data]

    for total in totals:
        print(format_total(total))

    write_log(totals)
    return totals
