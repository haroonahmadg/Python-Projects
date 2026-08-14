
def length_converter():
    Value=float(input("enter a value :"))
    unit=input("Enter any unit with value(m,km,cm):")

    print( "\nlength converter(m<->kg<->cm<->)")
    if unit=="kg":
        print(f"{Value} kilometres = {Value/1000} meters")
        print(f"{Value} kilometres = {Value/100000} centimeters")
    elif unit=="m":   
        print(f"{Value} metres = {Value*1000} kilometers")
        print(f"{Value} metres = {Value*100000} centimeters")
    elif unit=="cm":
        print(f"{Value} centimetres = {Value/100} meters")
        print(f"{Value} centimetres = {Value/10000} kilometers")
    else:
        print("Invallid Opreater")
def weight_converter():
    Value=float(input("enter a value :"))
    unit=input("Enter any unit with value(kg,g,lb):")
    print("\nweight converter (kg<->g<->lbs) ")
    if Value=="kg":
        print(f"{Value} Kilometer = {Value*1000} Gram")
        print(f"{Value} Kilometer = {Value*2.2046226218} lb ")
    elif Value=="g":
        print(f"{Value} Gram = {Value*0.001 }kiolmeter")
        print(f"{Value} Gram = {Value*0.0022046226 }lb")
    elif Value=="lb":
        print(f"{Value} pound = {Value*453.59237} Gram")
        print(f"{Value} pound = {Value*0.45359237} kilometer")
    else:
        print("Invallid Opreater")
def temp_converter():
    Value=float(input("enter a value :"))
    unit=input("Enter any unit with value(C<->F<->K):")
    if Value=="F":
        print(f"{Value}F = {(Value-32)*5/9}C")
        print(f"{Value}F = {(Value-32)*5/9+273.15}K")
    elif Value=="C":
        print(f"{Value}C = {Value*9/5}F")
        print(f"{Value}C = {Value+273.15}K")
    elif Value=="K":
        print(f"{Value} K = {Value-273.15}C")
        print(f"{Value} K = {(Value-273.15)*9/5+32} F")
    else:
        print("Invallid Opreater")
while True:
    print("1.Length Converter.")
    print("2.weight Converter.")
    print("3.Temperature Converter.")
    print("4.Exit.")
    choice=input("Input (1-4) option.")
    if choice=="1":
        length_converter()
    elif choice=="2":
        weight_converter()
    elif choice=="3":
        temp_converter()
    elif choice=="4":
        print("Exiting....Goodbye.")
        break
    else:
        print("Invalid Operater.")