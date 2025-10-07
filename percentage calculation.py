maths = int(input("Enter your marks in math"))
english = int(input("Enter your marks for English"))
science = int(input("Enter your marks for science"))
social = int(input("Enter your marks for social"))
addition = maths + english +science + social
percentage = (addition/400)*100
print("Your total percentage is ..." , percentage, "%")
