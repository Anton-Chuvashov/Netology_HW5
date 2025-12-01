from datetime import datetime
import random

the_moscow_times = "Wednesday, October 2, 2002"
the_guardian = "Friday, 11.10.13"
daily_news = "Thursday, 18 August 1977"
wrong_format = "2002.11.23, Monday"
date_string = random.choice([the_moscow_times, the_guardian, daily_news, wrong_format])

formats = [
    "%A, %B %d, %Y",
    "%A, %d.%m.%y",
    "%A, %d %B %Y"
]

dt = None

for _format in formats:
    try:
        dt = datetime.strptime(date_string, _format)
        print(dt)
        break
    except ValueError:
        continue

if dt is None:
    print("Неверный формат даты")