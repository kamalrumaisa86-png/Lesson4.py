Amount = int(input("Please Enter Amount for withdrawl :"))

note1 = Amount//100
note2 = (Amount%100)//50
note3 = ((Amount%100)%50)//10

print("Notes of 100 taka", note1)
print("Notes of 50 taka", note2)
print("Notes of 10 taka", note3)