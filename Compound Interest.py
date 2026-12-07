#Name: Brandon Leavitt
#Assignment: Compound Interest
#Reflection
#I liked that this assignment shows how Python can be used for practical real-world applications.
#It was surprisingly simple and easy to make an application that I could conceivably use myself
#someday.

#I didn't really struggle as much with this assignment as I did with the previous one. It took a bit of
#tinkering to replicate the formula but I got it pretty quickly. After that, the only issue I had was
#that I overlooked the part of the instructions about formatting my variables and had to go back
#and reformat them all.

#The 3 things I learned were that Python saves input as a string even if they only contain numbers, so
#you need to float or int them to use them in a math equation, that the print function requires ints and
#floats to be converted to strings to merge them with other strings, and about the round function to round
#decimals instead of simply truncating them.

#Here we ask the user for the loan information we need for the calculator, converting all
#input to floats or ints. The first value needs to be a float if we want our starting principal
#to accept non-whole numbers. I don't think the data type matters for the second value between int
#and float; dividing it should convert it to a float either way. The 3rd variable needs to be an int
#in order to exactly match the sample output, and the last variable shouldn't matter.
fPVBL = float(input("Enter the starting principal: "))
fRBL = float(input("Enter the annual interest rate: ")) / 100
imBL = int(input("How many times per year is the interest compounded? "))
itBL = int(input("For how many years will the account earn interest? "))

#Here we calculate their future value using the provided formula, and then round it to 2 decimal
#places to exactly match the sample output. We then print that value, again attempting to match
#the sample output.
fFVBL = f"{round((fPVBL * (1 + (fRBL / imBL)) ** (imBL * itBL)), 2):,}"

print("At the end of " + str(imBL) + " years you will have $ " + str(fFVBL))
#I like to run my scripts with command prompt and this stops them from closing instantly upon
#finishing.
input("Press the enter key to close this window.")
