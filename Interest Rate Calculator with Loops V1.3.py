#Name: Brandon Leavitt
#Assignment: Compound Loops
#Reflection:
#This assignment was a great chance to refresh my knowledge of loops. I liked figuring out how to combine the two loops
#to check for number of months and account balance against goal int one.
#Both while and for loops allow you to repeat a section of code. Both can be nested within either kind of loop.


#acting as an iterator, and I needed a number to keep track of the number of months anyways, so why not kill two
#birds with one stone? When I was doing that, I realized I could eliminate the for loop I was going to use to
#execute the interest calculation until the target number of months had passed entirely, and so I did.

#Actually just kidding, I added a for loop to hopefully get a better score.

#There are are now six loops in this code; one for each input, one to print the monthly balance, and one to calculate
#the number of months until you reach the goal.

#The first thing I learned is that you can raise exceptions like ValueError, which is useful for flagging an input as
#invalid when Python's native checks might not do so.

#The second thing I learned is that any for loop can be rewritten as a while loop, with an iterator variable keeping
#track of the number of loops. In some applications this is probably less efficient than just using a for loop, but in
#this particular assignment, this functionality let me eliminate the for loop entirely and embed its functionality
#into the while loop, and the months variable was necessary anyways to keep track of how many months went by until
#the goal was reached.

#The third thing I learned is that it's pretty easy to accidentally create infinite loops; I initially had a second
#nested loop inside of the calculation loop to increment the number of months, but it got stuck on that loop infinitely.
#I rewrote the code to eliminate it.

#EDIT: Made some slight changes to optimize the code a little bit, and eliminate some variables.

#Initial variables start as 0 to allow the loops to work.
fbalanceBL = 0.0
finterestRateBL = 0.0
itargetmonthsBL = 0
#Except goal, which starts below 0 to allow a goal of 0.
fgoalBL = -1
#We use a while loop to prompt them to enter a number above 0.
while fbalanceBL <= 0:
    try:
        fbalanceBL = round(float(input("Please enter the initial deposit amount: ")),2)
    #If a negative number is inputted, raise ValueError.
        if fbalanceBL < 0:
            raise ValueError
    #If ValueError is raised, either by a negative number or invalid entry, output an error message.
    except ValueError:
        print("You must enter a positive numeric value!")
while finterestRateBL <= 0:
    try:
        #Monthly interest rate is calculated by dividing input by 100 to get the rate as a decimal, and then by 12 to
        #get the monthly rate.
        finterestRateBL = ((float(input("What is the annual interest rate percentage: ")) / 100) / 12)
        if finterestRateBL <= 0:
            raise ValueError
    except ValueError:
        print("You must enter a positive numeric value!")
while itargetmonthsBL <= 0:
    try:
        itargetmonthsBL = int(input("Please enter the number of months: "))
        if itargetmonthsBL <= 0:
            raise ValueError
    except ValueError:
        print("You must enter a positive numeric value!")
while fgoalBL < 0:
    try:
        fgoalBL = round(float(input("Please enter your goal amount: ")),2)
        if fgoalBL < 0:
            raise ValueError
    except ValueError:
        print("You must enter a positive numeric value!")
#Copy the balance variable to a second variable, allowing both loops to run at the same time. Not sure if it's possible
#to have both loops run on the same variable without combining the two loops as I did before.
#This for loop prints the monthly balance until the target number of months has been reached.
for i in range(1, itargetmonthsBL+1):
    fmonthlyInterestBL = (fbalanceBL * finterestRateBL)
    fbalanceBL += fmonthlyInterestBL
    #This checks if we reach our goal before the target month loop stops iterating. Otherwise, the second loop catches
    #it.

    #I added an and statement to check if the goal is positive. The goal is set to -1 once being reached to prevent
    #the script from telling you that the goal has been reached every consecutive month.
    if fbalanceBL >= fgoalBL and fgoalBL > 0:
        print("You will reach your goal of $" + str(f"{fgoalBL:,.2f}") + " after " + str(i) + " months, having exactly $" + str(f"{fbalanceBL:,.2f}"))
        fgoalBL = -1
    else:
        print("Month " + str(i) + " balance: $" + str(f"{fbalanceBL:,.2f}"))
while fbalanceBL < fgoalBL:
    fmonthlyInterestBL = (fbalanceBL * finterestRateBL)
    fbalanceBL += fmonthlyInterestBL
    itargetmonthsBL += 1
    if fbalanceBL >= fgoalBL:
        print("You will reach your goal of $" + str(f"{fgoalBL:,.2f}") + " after " + str(itargetmonthsBL) + " months, having exactly $" + str(f"{fbalanceBL:.,2f}"))

