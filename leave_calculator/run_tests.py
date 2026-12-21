import datetime
from pathlib import Path

from leave_calculator import calculate_accrued_leave


TEST_CASES = Path(__file__).with_name("test_cases.md")


def format_actual(value: float | str) -> str:
    if isinstance(value, str):
        return value
    return f"{value:g}"


def parse_expected(value: str) -> float | str:
    try:
        return float(value)
    except ValueError:
        return value


def is_pass(expected: float | str, actual: float | str) -> bool:
    if isinstance(expected, str) or isinstance(actual, str):
        return expected == actual
    return abs(expected - actual) < 1e-9


def read_test_cases() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    for line in TEST_CASES.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue

        columns = [column.strip() for column in line.strip("|").split("|")]
        if len(columns) < 6:
            continue
        if columns[0] == "#" or set(columns[0]) <= {"-", ":"}:
            continue

        rows.append(
            {
                "row": columns[0],
                "start_date": columns[1],
                "check_date": columns[2],
                "carried_over": columns[3],
                "taken": columns[4],
                "expected": columns[5],
            }
        )

    return rows


def run_test(row: dict[str, str]) -> tuple[bool, float | str]:
    start_date = datetime.date.fromisoformat(row["start_date"])
    check_date = datetime.date.fromisoformat(row["check_date"])
    carried_over = float(row["carried_over"])
    taken = float(row["taken"])

    try:
        accrued_leave = calculate_accrued_leave(
            check_date,
            start_date,
            carried_over,
        )
    except ValueError:
        actual = "Date is before start date"
        expected = parse_expected(row["expected"])
        return is_pass(expected, actual), actual

    actual = accrued_leave - taken
    expected = parse_expected(row["expected"])
    return is_pass(expected, actual), actual


def main() -> None:
    for row in read_test_cases():
        passed, actual = run_test(row)
        status = "PASS" if passed else "FAIL"
        print(f"Row {row['row']}: {status} (actual: {format_actual(actual)})")


if __name__ == "__main__":
    main()
