#Store your date of birth as a tuple `(day, month, year)`. 
# Calculate: how many days old you are, what day of the week you were born (using Zeller's formula — no imports allowed), and how many days until your next birthday. 
# Print a formatted report.
# Step 1: Store DOB as tuple (day, month, year)
dob = (29, 11, 1995) # Replace 2000 with your actual year
day, month, year = dob

# Step 2: Store "today" as tuple. Change this to test
today = (19, 6, 2026) # Example: 14 June 2026
t_day, t_month, t_year = today

# Check if year is leap year
def is_leap(year):
    return year % 4 == 0 and (year % 100!= 0 or year % 400 == 0)

# Days in each month
days_in_month = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

# Step 3: Calculate how many days old you are
def days_between(start_day, start_month, start_year, end_day, end_month, end_year):
    total_days = 0

    # Add days for full years between start and end
    for y in range(start_year, end_year):
        total_days += 366 if is_leap(y) else 365

    # Add days from start of end_year to end date
    for m in range(1, end_month):
        total_days += 29 if m == 2 and is_leap(end_year) else days_in_month[m-1]
    total_days += end_day

    # Subtract days from start of start_year to start date
    for m in range(1, start_month):
        total_days -= 29 if m == 2 and is_leap(start_year) else days_in_month[m-1]
    total_days -= start_day

    return total_days

age_in_days = days_between(day, month, year, t_day, t_month, t_year)

#Day of week using Zeller's Congruence
# Formula: h = (q + floor(13(m+1)/5) + K + floor(K/4) + floor(J/4) - 2J) mod 7
# where h = 0:Sat, 1:Sun, 2:Mon,..., 6:Fri
def day_of_week(d, m, y):
    if m < 3:
        m += 12
        y -= 1
    K = y % 100 # year of century
    J = y // 100 # zero-based century
    h = (d + (13 * (m + 1)) // 5 + K + K // 4 + J // 4 - 2 * J) % 7
    days = ("Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
    return days[h]

birth_day_name = day_of_week(day, month, year)

# Step 5: Days until next birthday
def days_until_next_birthday(b_day, b_month, b_year, t_day, t_month, t_year):
    # Check if birthday already happened this year
    if (t_month, t_day) > (b_month, b_day):
        next_b_year = t_year + 1
    elif (t_month, t_day) == (b_month, b_day):
        return 0 # Happy birthday!
    else:
        next_b_year = t_year

    return days_between(t_day, t_month, t_year, b_day, b_month, next_b_year)

days_to_bday = days_until_next_birthday(day, month, year, t_day, t_month, t_year)

#Print formatted report
print("BIRTHDAY COUNTDOWN REPORT")
print(f"Date of Birth: {day:02d}/{month:02d}/{year}")
print(f"Today's Date: {t_day:02d}/{t_month:02d}/{t_year}")
print(f"Day Born: {birth_day_name}")
print(f"Age in Days: {age_in_days:,} days")
if days_to_bday == 0:
    print("Next Birthday: Today! Happy Birthday 🎉")
else:
    print(f"Next Birthday: {days_to_bday} days away")