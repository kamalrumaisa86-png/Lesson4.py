print("Enter the marks you obtained in these four subjects: ")
math = int(input("math: "))
science = int(input("science: "))
english = int(input("english: "))
bangla = int(input("bangla: "))

sum = math+science+english+bangla

print("The sum of the four subjects is", sum)

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)



