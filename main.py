from datetime import date, datetime


# 1. Get Date of Birth
def get_dob():
    while True:
        try:
            dob = input("Enter DOB (DD-MM-YYYY): ")
            dob = datetime.strptime(dob, "%d-%m-%Y").date()
            return dob

        except ValueError:
            print("Invalid date! Please enter DD-MM-YYYY.")


# 2. Total Years
def total_years(dob, today):
    years = today.year - dob.year

    if today.month < dob.month:
        years = years - 1

    elif today.month == dob.month and today.day < dob.day:
        years = years - 1

    return years


# 3. Total Months
def total_months(dob, today):
    months = (today.year - dob.year) * 12
    months = months + today.month - dob.month

    if today.day < dob.day:
        months = months - 1

    return months


# 4. Total Days
def total_days(dob, today):
    return (today - dob).days


# 5. Total Weeks
def total_weeks(days):
    return days // 7


# 6. Total Hours
def total_hours(days):
    return days * 24


# 7. Total Minutes
def total_minutes(hours):
    return hours * 60


# 8. Total Seconds
def total_seconds(minutes):
    return minutes * 60


# 9. Leap Years
def leap_year(dob, today):
    count = 0

    for year in range(dob.year, today.year + 1):

        if year % 400 == 0:
            count += 1

        elif year % 100 == 0:
            continue

        elif year % 4 == 0:
            count += 1

    return count


# 10. Main Function
def main():

    try:
        dob = get_dob()
        today = date.today()

        if dob > today:
            print("DOB cannot be in the future!")
            return

        days = total_days(dob, today)

        hours = total_hours(days)
        minutes = total_minutes(hours)
        seconds = total_seconds(minutes)

        print("\n========== AGE CALCULATOR ==========")

        print("Date of Birth :", dob)
        print("Current Date  :", today)

        print("------------------------------------")

        print("Total Years   :", total_years(dob, today))
        print("Total Months  :", total_months(dob, today))
        print("Total Weeks   :", total_weeks(days))
        print("Total Days    :", days)
        print("Total Hours   :", hours)
        print("Total Minutes :", minutes)
        print("Total Seconds :", seconds)
        print("Leap Years    :", leap_year(dob, today))

        print("====================================")

    except Exception as e:
        print("Something went wrong:", e)


main()
