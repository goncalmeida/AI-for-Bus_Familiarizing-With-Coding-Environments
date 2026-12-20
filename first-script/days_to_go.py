from datetime import date, datetime


def main():
	date_text = input("Enter a date (YYYY-MM-DD): ")

	try:
		target_date = datetime.strptime(date_text, "%Y-%m-%d").date()
	except ValueError:
		print("Invalid date. Please use YYYY-MM-DD (for example, 2027-01-15).")
		return

	days = (target_date - date.today()).days
	print(f"Days from today until {target_date}: {days}")


if __name__ == "__main__":
	main()
