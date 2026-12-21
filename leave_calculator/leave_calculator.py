import datetime
import math

def ask_for_date(prompt: str) -> datetime.date:
    while True:
        date_text = input(prompt)
        try:
            check_date = datetime.datetime.strptime(date_text, "%Y-%m-%d").date()
        except ValueError:
            print("Please enter a valid date in YYYY-MM-DD format.")
            continue

        if check_date.isoformat() == date_text:
            return check_date

        print("Please enter a valid date in YYYY-MM-DD format.")


def calculate_accrued_leave(
    check_date: datetime.date,
    start_date: datetime.date,
    carried_over_days: float = 0,
) -> float:
    if check_date < start_date:
        raise ValueError("The date to check is before the start date.")

    accrual_start = datetime.date(check_date.year, 1, 1)
    if start_date.year == check_date.year and start_date > accrual_start:
        accrual_start = start_date

    elapsed_days = (check_date - accrual_start).days + 1
    days_in_year = datetime.date(check_date.year, 12, 31).timetuple().tm_yday
    half_days = (25 * elapsed_days * 4 + days_in_year) // (days_in_year * 2)
    accrued_leave = half_days / 2
    return accrued_leave + min(carried_over_days, 3)


def main() -> None:
    check_date = ask_for_date("Date to check (YYYY-MM-DD): ")
    start_date = ask_for_date("Start date (YYYY-MM-DD): ")
    carry_over_text = input("Unused days carried over: ")
    leave_taken_text = input("Days of leave taken this year: ")

    try:
        carried_over_days = float(carry_over_text)
    except ValueError:
        print("Please enter a valid number of unused days.")
        return

    try:
        leave_taken = float(leave_taken_text)
    except ValueError:
        print("Please enter a valid number of days taken.")
        return

    if check_date < start_date:
        print("The date to check is before the start date.")
        return

    accrued_leave = calculate_accrued_leave(check_date, start_date, carried_over_days)
    final_balance = accrued_leave - leave_taken
    print(f"Final leave balance: {final_balance:g} days")


if __name__ == "__main__":
    main()
