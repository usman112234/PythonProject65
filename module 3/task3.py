gender = input("Enter your biological gender (male/female): ")
hemoglobin = float(input("Enter your hemoglobin level (g/L): "))

if gender == "female":
    if hemoglobin < 117:
        status = "Low"
    elif 117 <= hemoglobin <= 155:
        status = "Normal"
    else:
        status = "High"
elif gender == "male":
    if hemoglobin < 134:
        status = "Low"
    elif 134 <= hemoglobin <= 167:
        status = "Normal"
    else:
        status = "High"
else:
    status = None

if status:
    print(f"Your hemoglobin level is {status}.")
else:
    print("Invalid gender.")