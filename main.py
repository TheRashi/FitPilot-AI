print("Welcome to AI Gym Assistant")

def calculate_bmi(weight,height):
    height_in_meters=height/100
    bmi_weight=weight/(height_in_meters**2)
    return round(bmi_weight,2)

def bmi_category(bmi):
    if bmi<18.5:
        return "Underweight"
    elif bmi<25:
        return "Normal Weight"
    elif bmi<30:
        return  "Overweight"
    else:
        return "Obese"
    
    
def get_recommendation(goal, bmi_category):
    goal=goal.lower()
    if goal == "lose weight":
        if bmi_category == "Underweight":
            return "You should focus on gaining weight in a healthy way."
        elif bmi_category == "Normal Weight":
            return "You should focus on maintaining your current weight."
        elif bmi_category == "Overweight":
            return "You should focus on losing weight through diet and exercise."
        else:
            return "You should focus on losing weight through diet and exercise."
    elif goal == "build muscle":
        if bmi_category == "Underweight":
            return "You should focus on gaining weight in a healthy way."
        elif bmi_category == "Normal Weight":
            return "You should focus on building muscle through resistance training."
        elif bmi_category == "Overweight":
            return "You should focus on building muscle while also losing weight."
        else:
            return "You should focus on building muscle while also losing weight."
    elif goal == "get fitter":
        return "You should focus on improving your cardiovascular fitness through aerobic exercise."
    else:
        return "Please enter a valid fitness goal."

def create_profile():
    name=input("Please enter your name:")
    age=int(input("Please enter your age:"))
    height=float(input("Please enter your height in cm:"))
    weight=float(input("Please enter your weight in kg:"))
    goal=input("Please enter your fitness goal (e.g., lose weight, build muscle, improve endurance):")

    user={
        "Name": name,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "Goal": goal
    }

    return user

def save_user(user):
    with open ("users.txt","a") as file:
        file.write(str(user) +"\n")


def view_users():
    with open("users.txt","r") as files:
        return files.readlines()

user = create_profile()
bmi_calculator = calculate_bmi(user["Weight"],user["Height"])
user["BMI"] = bmi_calculator
bmi_category_result = bmi_category(bmi_calculator)
user["BMI_Category"]= bmi_category_result
get_recommendation_result = get_recommendation(user["Goal"], bmi_category_result)
user["Recommendation"]= get_recommendation_result

save_user(user)
all_users=view_users()



print(user)
print(f"Your BMI is: {bmi_calculator}")
print(f"Your BMI category is: {bmi_category_result}")
print(f"Based on your goal and bmi category ,here is your recommendation : {get_recommendation_result}")
print("Your profile has been saved successfully")
print("Here are all the saved profiles:")
for u in all_users:
    print (u)