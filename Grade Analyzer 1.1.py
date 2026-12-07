#Name: Brandon Leavitt
#Assignment: Grade Analyzer
#Reflection:

#I enjoyed this assignment. It was a little bit challenging to think of a way to use the same equation to calculate
#the average test score regardless of whether or not the user wants to drop the lowest test, but I finally arrived
#at using a separate variable for the denominator and subtracting the lowest test score from the total test scores
#before dividing them by the denominator variable. I'm not sure this is the most efficient way to do this, but it
#works.

#I was also having some trouble figuring out how to find the lowest test score without using loops until I remembered
#I've done this already in HTML; I had to make a dice minigame for a project I was working on with some friends where
#4 'dice' would be rolled (random numbers generated between 1-6) and the lowest would be dropped, so I used the same
#method I used there to find the lowest test score here. Also probably not the most efficient, but it works.

#The first thing I learned was that you can use somewhat unorthodox solutions to solve problems in Python. The method
#I used where the lowest test score overwrites a variable that is set to 0 by default seems kind of hackish, but i
#does work.

#The second thing I learned is that python does allow consecutive if statements as long as they're indented properly.
#I'm used to having to close if statements with </if> but python operates on indentation instead of closing tags.

#The third thing I learned is about the exit function, which is a clean way to end scripts if an invalid state
#is found.

#Here we ask the user for all of their input
snameBL = input("What is your name? ")
itestScore1BL = int(input("Please give me the first test score: "))
itestScore2BL = int(input("Please give me the second test score: "))
itestScore3BL = int(input("Please give me the third test score: "))
itestScore4BL = int(input("Please give me the fourth test score: "))
sdropLowestInputBL = input("Do you wish to drop the lowest score? Y/N: ")
#This variable is used to subtract the  lowest test score from the overall score. If they choose not to drop the lowest
#test score, this variable remains a 0 and doesn't affect the equation.
ilowestScoreBL = 0

#Check if inputs are valid, exit if they are not.
if itestScore1BL < 0 or itestScore2BL < 0 or itestScore3BL < 0 or itestScore4BL < 0:
    exit("Test scores must be greater than 0.")
elif sdropLowestInputBL == "Y" or sdropLowestInputBL == "y":
    bdropLowestBL = True
    #The denominator we use to calculate the grade average changes depending on whether they want to drop the lowest
    #score. This allows us to calculate the score using the same equation regardless of their choice.
    idenominatorBL = 3
elif sdropLowestInputBL == "N" or sdropLowestInputBL == "n":
    bdropLowestBL = False
    idenominatorBL = 4
else:
    exit("Please enter a Y or a N")

#If they want to drop the lowest score, we use a series of if statements to determine the lowest score. We
#start with the first score. If the second score is lower than the first score, it becomes the new lowest score.
#If the 3rd is lower, it becomes the new lowest score, and so on. I think there's more efficient ways to do this
#but I know we're not allowed to use loops and that's how I would usually do this.
if bdropLowestBL == True:
    ilowestScoreBL = itestScore1BL
if itestScore2BL < ilowestScoreBL:
    ilowestScoreBL = itestScore2BL
if itestScore3BL < ilowestScoreBL:
    ilowestScoreBL = itestScore3BL
if itestScore4BL < ilowestScoreBL:
    ilowestScoreBL = itestScore4BL


#Now we calculate their average score. If we're dropping the lowest test, that test's score is subtracted from the
#overall score and it is divided by 3 instead of 4. Otherwise, the lowest score variable is a 0 and subtracting
#it doesn't change the outcome of the equation.
ffinalScoreBL = (itestScore1BL + itestScore2BL + itestScore3BL + itestScore4BL - ilowestScoreBL) / (idenominatorBL)

#Now we use if/elif/else statements to check their letter grade:

if ffinalScoreBL >= 97.0:
    sletterGradeBL = "A+"
elif ffinalScoreBL >= 94.0:
    sletterGradeBL = "A"
elif ffinalScoreBL >= 90.0:
    sletterGradeBL = "A-"
elif ffinalScoreBL >= 87.0:
    sletterGradeBL = "B+"
elif ffinalScoreBL >= 84.0:
    sletterGradeBL = "B"
elif ffinalScoreBL >= 80.0:
    sletterGradeBL = "B-"
elif ffinalScoreBL >= 77.0:
    sletterGradeBL = "C+"
elif ffinalScoreBL >= 74.0:
    sletterGradeBL = "C"
elif ffinalScoreBL >= 70.0:
    sletterGradeBL = "C-"
elif ffinalScoreBL >= 67.0:
    sletterGradeBL = "D+"
elif ffinalScoreBL >= 64.0:
    sletterGradeBL = "D"
elif ffinalScoreBL >= 60.0:
    sletterGradeBL = "D-"
else:
    sletterGradeBL = "F"

#We print their name, average test score (rounded to 1 decimal place), and letter grade.

print("Hello, " + snameBL +"! Your average test score is: " + str(round((ffinalScoreBL), 1)) + ".")
print("Your letter grade is a(n): " +  sletterGradeBL)