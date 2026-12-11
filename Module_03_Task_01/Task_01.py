from datetime import datetime

def get_days_from_today(date_str):

    format_of_date = [
        "%Y %m %d", "%y %m %d", "%Y %M %d", "%y %m %d",
        "%d %m %Y", "%d %m %y", "%d %M %Y", "%d %m %y",
        "%m %d %Y", "%m %d %y", "%m %d %Y", "%m %d %y",

        "%Y-%m-%d", "%y-%m-%d", "%Y-%M-%d", "%y-%m-%d",
        "%d-%m-%Y", "%d-%m-%y", "%d-%M-%Y", "%d-%m-%y",
        "%m-%d-%Y", "%m-%d-%y", "%m-%d-%M", "%m-%d-%y",

        "%Y/%m/%d", "%y/%m/%d", "%Y/%M %d", "%y/%m/%d",
        "%d/%m/%Y", "%d/%m/%y", "%d/%M %Y", "%d/%m/%y",
        "%m/%d/%Y", "%m/%d/%y", "%m/%d %M", "%M/%d/%y",
    ]

    for format in format_of_date:
        try:
            entry_date = datetime.strptime(date_str, format).date()
            today = datetime.today().date()
            delta = today - entry_date
            return delta.days
        except ValueError:
            continue
    print("Error: Date mast be in ISO formats")
    return None

result = get_days_from_today("09-10-2025")
print(f"The the difference between the dates is {result} days")
