# starting message so the user knows what this is
print("Welcome to my Study Time Tracker!")

# get the number of hours the person studied today
hours_input = input("How many hours did you study today? ")

# attempt to turn the input into a usable number
try:
    hours = float(hours_input)

    # quick check to avoid negative numbers since that doesn't make sense
    if hours < 0:
        print("Study hours can't be negative. Try again.")
        exit()

# if user types something that isn't a number, handle it without crashing
except ValueError:
    print("Please enter a valid number for hours.")
    exit()

# calculate an estimate of total weekly hours based on today's number
weekly_hours = hours * 7

# a basic weekly goal to compare with (doesn't really matter, just for context)
goal = 14

# percentage of goal reached based on the estimate
progress = (weekly_hours / goal) * 100

# print out results in a way that's easy to read
print()
print(f"Based on today's {hours} hours, you're on track to study about {weekly_hours:.1f} hours this week.")
print(f"That comes out to about {progress:.1f}% of a {goal}-hour weekly goal.")
print("Keep it going.")
