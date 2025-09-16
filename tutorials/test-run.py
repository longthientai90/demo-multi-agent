def get_date_ranges(input_date):
    """
    Calculates and returns the JST weekly range of the previous week and the month range up to the current week,
    based on the given input date (YYYY-MM-DD).  Calculations are performed assuming a JST timezone offset of +9 hours.

    Args:
        input_date (str): A date string in YYYY-MM-DD format.

    Returns:
        tuple: A tuple containing two strings:
               - The JST weekly range of the previous week in the format "YYYY-MM-DD → YYYY-MM-DD".
               - The month range from the beginning of the month up to the current week in the format "YYYY-MM-DD → YYYY-MM-DD".
    """
    from datetime import datetime, timedelta

    # 1. Convert input string to datetime object
    now_utc = datetime.strptime(input_date, "%Y-%m-%d")

    # 2. Account for JST (UTC+9)
    jst_offset = timedelta(hours=9)
    now_jst = now_utc + jst_offset

    # 3. Get day of the week (0 = Monday, 6 = Sunday)
    day_of_week = now_jst.weekday()

    # 4. Calculate start (Monday) and end (Sunday) of the *current* week
    current_monday = now_jst - timedelta(days=day_of_week)
    current_sunday = current_monday + timedelta(days=6)

    # 5. Calculate start (Monday) and end (Sunday) of the *previous* week
    previous_sunday = current_monday - timedelta(days=1)
    previous_monday = previous_sunday - timedelta(days=6)

    # 6. Format to YYYY-MM-DD
    start_week = previous_monday.strftime("%Y-%m-%d")
    end_week = previous_sunday.strftime("%Y-%m-%d")

    # 7. Get the first day of the current month
    start_month = now_jst.replace(day=1).strftime("%Y-%m-%d")

    #8. Determine the "end" date for the month range. This remains the *current* Sunday (end of the current week)
    end = current_sunday.strftime("%Y-%m-%d")

    return f"JST Weekly Range: {start_week} → {end_week}", f"Month Range: {start_month} → {end}"


# Example usage:
if __name__ == "__main__":
    # Test cases
    date1 = "2025-09-08"
    weekly_range1, month_range1 = get_date_ranges(date1)
    print(f"Date: {date1}")
    print(weekly_range1)
    print(month_range1)

    date2 = "2025-09-15"
    weekly_range2, month_range2 = get_date_ranges(date2)
    print(f"\nDate: {date2}")
    print(weekly_range2)
    print(month_range2)