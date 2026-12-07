#Name: Brandon Leavitt
#Assignment: Paint Estimator
#Reflection:

#I liked this assignment because it was a great way to learn more about functions and file writing, and how a program
#might actually be structured in Python. It was challenging but also a lot of fun to learn how file writing works and
#how functions interact with each othere.

#That was probably also the part I struggled the most with. I had to do some tinkering and additional research to
#figure out what parameters needed to be passed to what functions, how to get a function to write to a file if it's
#called by a different function, what 'negative floor division' is and how I can use it to round numbers up, etc.

#Functions are basically independent pieces of code that are called on and used by other pieces of code. Breaking
#code up into chunks like this has several benefits. For one, a single function can be used many places throughout
#a chain of code without needing to copy/paste the entire function each time; you can simply call it the way we call
#getFloatInput multiple times in this assignment. For another, it makes debugging code much easier since you can usually
#narrow down which function isn't working correctly and fix it instead of having to comb through your entire script.

#This function takes a prompt when called, gets input using that prompt, checks the input to make sure it's a valid
#positve numeric value, and returns it if it is, which closes the 'while' loop. If the input isn't valid, an error is
#raised instead and the prompt repeats.
def getFloatInput(text):
   while True:
        try:
            floatInput = float(input(text))
            if floatInput <= 0:
                raise ValueError
            else:
                return floatInput
        except ValueError:
            print("Please enter a positive numeric value.")

#Note: The assignment says to not use any global variables, only these variables we get from the user's input. That
#doesn't seem to make any sense, and I don't see any way to make this code work without either these variables being
#global or re-prompting the user to enter them for each function. If this isn't correct, could you maybe clarify it
#for me?

#Here we prompt the user for the state the job is located in. We casefold it in order to simplify it for the following
#if/elif/else statements.
sjobLocationBL = input("Which state is the job located in? ").casefold()
if sjobLocationBL == "mass" or sjobLocationBL == "massachusetts" or sjobLocationBL == "ma":
    sjobLocationBL = "MA"
elif sjobLocationBL == "new hampshire" or sjobLocationBL == "newhampshire" or sjobLocationBL == "nh":
    sjobLocationBL = "NH"
elif sjobLocationBL == "vermont" or sjobLocationBL == "vt":
    sjobLocationBL = "VT"
elif sjobLocationBL == "connecticut" or sjobLocationBL == "ct":
    sjobLocationBL = "CT"
elif sjobLocationBL == "maine" or sjobLocationBL == "me":
    sjobLocationBL = "ME"
    # Since when does Maine have an 8.5% sales tax rate?
elif sjobLocationBL == "rhode island" or sjobLocationBL == "rhodeisland" or sjobLocationBL == "ri":
    sjobLocationBL = "RI"
else:
    sjobLocationBL = "Unknown"

#Prompt for the customer's name.
scustomerNameBL = input("Please enter the customer's name: ")
#Use the getFloatInput function to get the required information for the calculations.
fwallSquareFeetBL = getFloatInput("How many square feet is the wall? ")
fpaintPriceBL = getFloatInput("How much does the paint cost per gallon? ")
fpaintCoverageBL = getFloatInput("How many square feet does one gallon cover? ")
flaborHoursBL = getFloatInput("How many labor hours are needed per gallon of paint? ")
flaborCostBL = getFloatInput("How much do you charge per hour for painting? ")

#In this function we divide the square footage of the wall by the coverage of a single gallon of paint, using negative
#floor division to round up to the nearest whole gallon.
def getGallonsOfPaint(fwallSquareFeetBL, fpaintCoverageBL):
    itotalGallonsBL = int((-(-fwallSquareFeetBL // fpaintCoverageBL)))
    return(itotalGallonsBL)
#In this function we simply multiply the labor hours per gallon by the total amount of gallons required to get
#the total number of labor hours required.
def getLaborHours(flaborHoursBL):
    itotalGallonsBL = getGallonsOfPaint(fwallSquareFeetBL, fpaintCoverageBL)
    ftotalLaborHoursBL = (itotalGallonsBL * flaborHoursBL)
    return(ftotalLaborHoursBL)
#In this function, we calculate the labor cost. The assignment says to give this function should receive labor hours
#per gallon and labor cost per hour. It does NOT say that those are the only variables it should receive, or that it
#necessarily has to do anything with those variables. So we use the total labor hour cost we already calculated and
#disregard the labor hours per gallon variable. We could instead use the total gallons variable to repeat the
#calculation performed by the total labor hours variable, but that doesn't seem any more efficient.
def getLaborCost(flaborCostBL, flaborHoursBL):
    ftotalLaborHoursBL = getLaborHours(flaborHoursBL)
    flaborCostBL = (ftotalLaborHoursBL * flaborCostBL)
    return(flaborCostBL)
#This function calculates the total cost of the paint, sans sales tax.
def getPaintCost(fpaintPriceBL):
    itotalGallonsBL = getGallonsOfPaint(fwallSquareFeetBL, fpaintCoverageBL)
    fpaintCostBL = (itotalGallonsBL * fpaintPriceBL)
    return fpaintCostBL
#We use a switcher to get the sales tax, based on the one used as an example in the reading material.
def getSalesTax(sjobLocationBL):
    switcher = {
        "MA": 0.0625,
        "NH": 0.0,
        "VT": 0.06,
        "CT": 0.06,
        "ME": 0.085,
        "RI": 0.07
    }
    return switcher.get(sjobLocationBL, 0.0)

#This function shows the tax and total cost. The only parameters it needs to receive are the location to calculate
#sales tax and the file to write to. The other parameters are handled by the previous functions this function calls.
#It doesn't need to return anything.
def showCostEstimate(sjobLocationBL, file):
    fsalesTaxBL = round(((getLaborCost(flaborCostBL, flaborHoursBL)) + (getPaintCost(fpaintPriceBL))) * (getSalesTax(sjobLocationBL)), 2)
    file.write(f"{sjobLocationBL} Sales Tax: ${fsalesTaxBL}\n")
    print("Sales Tax: $", fsalesTaxBL)
    ftotalCostBL = round(((getLaborCost(flaborCostBL, flaborHoursBL)) + (getPaintCost(fpaintPriceBL))) + fsalesTaxBL, 2)
    file.write(f"Total cost: ${ftotalCostBL}\n")
    print("Total cost: $", ftotalCostBL)

#Main logic of the script that displays and prints the relevant information, except that which is handled by the
#showCostEstimate function. It also writes said information to the file, then closes and creates the file.
def main():
    with open(f"{scustomerNameBL}_PaintJobOutput.txt", "w") as file:
        file.write(f"Paint job estimate for customer: {scustomerNameBL}\n")
        file.write(f"Gallons of paint required: {getGallonsOfPaint(fwallSquareFeetBL, fpaintCoverageBL)}\n")
        print(f"Gallons of paint required: {getGallonsOfPaint(fwallSquareFeetBL, fpaintCoverageBL)}")
        file.write(f"Labor hours required: {getLaborHours(flaborHoursBL)}\n")
        print(f"Labor hours required: {getLaborHours(flaborHoursBL)}")
        file.write(f"Total cost of paint: ${getPaintCost(fpaintPriceBL)}\n")
        print(f"Total cost of paint: ${getPaintCost(fpaintPriceBL)}")
        file.write(f"Total cost of labor: ${getLaborCost(flaborCostBL, flaborHoursBL)}\n")
        print(f"Total cost of labor: ${getLaborCost(flaborCostBL, flaborHoursBL)}")
        showCostEstimate(sjobLocationBL, file)
        file.close()
        print(f"File created: {file.name}")
#Call main().
main()