def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")
print_greeting()

def check_letter():
    s = input("Enter a letter: ").strip()
    if len(s) == 1 and s.isalpha():
        c = s.lower()
        if c in "aeiou":
            print(f"The letter {s} is a vowel.")
        else:
            print(f"The letter {s} is a consonant.")
    else:
        print("Invalid input.")
check_letter()

def check_voting_eligibility():
    x = input("Please enter your age: ").strip()
    try:
        age = int(x)
        if age < 0:
            print("Invalid age.")
        elif age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")
    except:
        print("Invalid age.")
check_voting_eligibility()

def calculate_dog_years():
    x = input("Input a dog's age: ").strip()
    try:
        a = int(x)
        if a < 0:
            print("Invalid age.")
            return
        if a <= 2:
            y = a * 10
        else:
            y = 20 + (a - 2) * 7
        print(f"The dog's age in dog years is {y}.")
    except:
        print("Invalid age.")
calculate_dog_years()

def weather_advice():
    c = input("Is it cold? (yes/no): ").strip().lower()
    r = input("Is it raining? (yes/no): ").strip().lower()
    is_cold = c in ("y", "yes")
    is_rain = r in ("y", "yes")
    if is_cold and is_rain:
        print("Wear a waterproof coat.")
    elif is_cold and not is_rain:
        print("Wear a warm coat.")
    elif not is_cold and is_rain:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")
weather_advice()

def determine_season():
    m = input("Enter the month of the year (Jan - Dec): ").strip().title()[:3]
    d = input("Enter the day of the month: ").strip()
    months = {"Jan":1,"Feb":2,"Mar":3,"Apr":4,"May":5,"Jun":6,"Jul":7,"Aug":8,"Sep":9,"Oct":10,"Nov":11,"Dec":12}
    if m not in months:
        print("Invalid input.")
        return
    try:
        day = int(d)
    except:
        print("Invalid input.")
        return
    mon = months[m]
    if (mon == 12 and day >= 21) or (mon in (1,2)) or (mon == 3 and day <= 19):
        s = "Winter"
    elif (mon == 3 and day >= 20) or (mon in (4,5)) or (mon == 6 and day <= 20):
        s = "Spring"
    elif (mon == 6 and day >= 21) or (mon in (7,8)) or (mon == 9 and day <= 21):
        s = "Summer"
    elif (mon == 9 and day >= 22) or (mon in (10,11)) or (mon == 12 and day <= 20):
        s = "Fall"
    else:
        print("Invalid input.")
        return
    print(f"{m} {day} is in {s}.")
determine_season()

def guess_number():
    target = 42
    for i in range(5):
        g = input("Guess a number (1-100): ").strip()
        try:
            n = int(g)
        except:
            n = None
        if n == target:
            print("Congratulations, you guessed correctly!")
            return
        if n is None or n < target:
            if not (n == target):
                print("Guess is too low.")
        elif n > target:
            if not (n == target):
                print("Guess is too high.")
        if i == 3 and n != target:
            print("Last chance!")
    print("Sorry, you failed to guess the number in five attempts.")
guess_number()
