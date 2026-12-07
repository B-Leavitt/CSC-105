#Name: Brandon Leavitt
#Assignment: Real Estate with Lists
#Reflection

#I liked this assignment because it was a great way to expand my understanding of Python loops, which I honestly
#spent more time working on than the list functions. List functionality seems simple to me, but loop logic, especially
#nested loops, feels less intuitive.

#Figuring out the best way to get the nested loop to function was probably the thing I struggled with most. I ended up
#learning about the break function and using that to break the nested loop without breaking the outer loop until the
#user wants to. Prior to that, I couldn't figure out a way to repeat the nested loop prompting for valid input without
#also repeating the outer loop prompting for sales value each time.

#A list is a chain of values that are stored in a single variable, differentiated by commas. This makes it much easier
#to feed this list to a function, as you don't need to give it each variable individually.

#I could have used lists in a number of places in previous assignments. One example would be the very first assignment,
#the planetary weight calculator. I could have used a list to save the gravity variables of the different planets,
#and referenced that single list using indices instead of 9 different variables.


#Recycling the same getFloatInput function from the paint job assignment (which I may or may not have turned in when
#you get this; I am working on both at the same time and this assignment honestly seems easier). Receives a prompt,
#gets an input based on that prompt, attempts to convert it to a float, raises ValueError if input is less than
#or equal to 0, or if Python natively raises ValueError due to a non-numeric value. Once a valid input is received,
#it is returned as a float, which breaks the 'while True' loop.
def getFloatInput(text):
   while True:
        try:
            ffloatInputBL = float(input(text))
            if ffloatInputBL <= 0:
                raise ValueError
            else:
                return ffloatInputBL
        except ValueError:
            print("Please enter a positive numeric value.")
#This function takes a list as its parameter, sorts it, divides it in half to find the middle, and then either gives
#the value of the position indicated by that variable if the list is of odd length, or averages that value with the
#value before it if the list is even.
def getMedian(list):
    list.sort()
    imiddleBL = len(list) // 2
    if len(list) % 2 == 0:
        return (list[imiddleBL - 1] + list[imiddleBL]) / 2
    else:
        return list[imiddleBL]
#Define main(), which contains most of the script.
def main():
    # We define a list for the function to write sales vales into.
    lsalesList = []
    # This boolean is used for the sales value input loop.
    benteringInputBL = True
    while benteringInputBL is True:
        #We use the getFloatInput function we made earlier to get valid float inputs to append to the sales list.
        lsalesList.append(getFloatInput("Enter the sales value: "))
        #This nested loop prompts the user if they'd like to enter another value. If yes, the inner loop breaks but the
        #outer loop does not. If no, both loops break. If the input is invalid, they are prompted again. Input is
        #casefolded so capitalization is disregarded.
        while True:
                scontinueLoopBL = input("Would you like to enter another value? Y/N: ").casefold()
                if scontinueLoopBL == "y":
                    break
                elif scontinueLoopBL == "n":
                    benteringInputBL = False
                    break
                else:
                    print("Please enter Y or N.")
    #List is sorted lowest to highest using the 'sorted' function.
    lsalesList = sorted(lsalesList)
    #We use a 'for' loop to print each sale entry, using the index number of each item in the list plus one, so that
    #the printed list starts at 1 instead of 0.
    for num in lsalesList:
        print("Sale #" + str((lsalesList.index(num) + 1)) + ": " + f"${num:,.2f}")
    #We find the lowest sale value by looking at the value in position 0, or the beginning of the sorted list.
    slowestsaleBL = f"${lsalesList[0]:,.2f}"
    print("Your lowest sale value was: " + slowestsaleBL)
    #We find the highest value by doing the same thing, but for position -1, which is the end of the sorted list.
    shighestsale = f"${lsalesList[-1]:,.2f}"
    print("Your highest sale value was: " + shighestsale)
    #This for loop adds the sales list together to get the total. I think sum() would also do this but I don't remember
    #it being mentioned in the lessons so far so I won't use it.
    ftotalSalesBL = 0
    for num in lsalesList:
        ftotalSalesBL += num
    print("Your total sales value was: " + f"${ftotalSalesBL:,.2f}")
    #Divide the total sales by the length of the sales list to get the average sale value, then print it.
    faverageSaleValueBL = (ftotalSalesBL / len(lsalesList))
    print("Your average sale value was: " + f"${faverageSaleValueBL:,.2f}")
    #Use the getMedian function we made earlier to find the median value, then format and print it.
    fmedianSaleValueBL = getMedian(lsalesList)
    print("Your median sale value was: " + f"${fmedianSaleValueBL:,.2f}")
    #Find the commission by multiplying the total by 0.03.
    fcommissionBL = (ftotalSalesBL * 0.03)
    print("Your commission (3%) is: " + f"${fcommissionBL:,.2f}")
#Call main(), which runs the script.
main()


