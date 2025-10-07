amount = int(input("Please enter the amount you have"))
note_100 = amount//100
note_50 = (amount%100)//50
note_10 = ((amount%100)%50)//10
note_5 = (((amount%100)%50)%10)//5
print ("note of 100 rupees is\n", note_100, "note of 50 rupees is\n ",note_50, "note of 10 rupees is\n" ,note_10, "note of 5 rupees\n " ,note_5 ,  )