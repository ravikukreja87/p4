from time import sleep

name="Rohan"

tempreture=int(input("Enter today's tempreture: "))

if tempreture<10 and tempreture>0:
    print(f"{name} wear big and fluffy jackets")

if tempreture<20 and tempreture>10:
    print(f"{name} wear jackets")


if tempreture<30 and tempreture>20:
    print(f"{name} wear normal clothes")

if tempreture<0:
    print("Invalid")