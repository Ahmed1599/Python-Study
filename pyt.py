import sys

Name_Surname = input("Enter your name and surname :")
Birth_Year = int(input("Enter your birth year :"))
Height = float(input("enter your height in float (ex = 1.78) :"))


age = 2026 - Birth_Year

height_byte = sys.getsizeof(Height)

print("-----STUDENT CARD-----","\nName :", Name_Surname,"\nAge :", age,"|","Height :", Height,"\nHeight Byte :", height_byte)

