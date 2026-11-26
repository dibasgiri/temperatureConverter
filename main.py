#temperature converter 

temperature = float(input("enter the temperatue: "))
unit = input("Celsius or fahrenheit (C or F): ").lower()

if unit == "c" or unit == "celsius":
    converted = (9/5 * temperature) + 32
    unit = "°F"
    print(f"{temperature}°C is {round(converted,2)}{unit} ")
elif unit == "f" or unit == "fahrenheit":
    converted = 5/9 * (temperature - 32)
    unit = "°C"
    print(f"{temperature}°F is {round(converted,2)}{unit} ")
else:
    print(f"{unit} is invalid")