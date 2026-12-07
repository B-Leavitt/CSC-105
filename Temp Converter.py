#Name: Brandon Leavitt
#Assignment: Temp Converter
#Reflection:

#This assignment was honestly very quick and easy for me and I didn't really have a big takeaway from it. I have some
#prior experience using if/elseif/else statements in HTML that translated over to Python as they function essentially
#the same.

#If/else only checks for a single condition, and then defaults to the 'else' state if that condition is not met. Adding
#elif will allow you to check for other conditions and introduce other states before defaulting to the catch-all 'else'
#state. If/else is useful for brevity's sake when only two conditions are possible, while if/elif/else should be used
#when more than two conditions are possible.

#As for what I learned on this assignment, I genuinely don't think I learned 3 brand new things. I did find out about
#the sys.exit function when I was researching how to terminate a script without instantly closing it in command prompt,
#but as it's a function we haven't covered yet I don't think I'm allowed to use it. Besides that, as I said earlier I
#already have experience using if/elseif/else statements in HTML and at least for this purpose they're functionally
#identical.

#I also learned that Python requires all if/elif/else statements to contain some kind of code to execute. In HTML
#you can leave a blank entry after these statements to essentially skip them, however Python requires use of the
#'pass' function to do this.

#I couldn't come up with a third thing I learned, so instead I spent an hour adding the ability to convert to Kelvin.
#I hope that counts for something?

#Here we set a boolean that will later be referenced to either terminate the script if the first input is invalid
#or allow it to continue if it is valid.
bcontinueScriptBL = False
#We ask the user to input their temperature and the scale they want to convert from.
print("Brandon Leavitt's Temp Converter:")
ftemp_InputBL = float(input("Enter a temperature: "))
stemp_ScaleBL = input("Is the temp F for Fahrenheit, C for Celsius, or K for Kelvin? ")
#If the input we received is not F, C, or K, close the script immediately. Otherwise, prompt for which scale to
#convert to. If a valid input is received, a variable is set to 1, which allows the script to continue.
if stemp_ScaleBL == "F" or stemp_ScaleBL == "f" or stemp_ScaleBL == "C" or stemp_ScaleBL == "c" or stemp_ScaleBL == "K" or stemp_ScaleBL == "k":
    bcontinueScriptBL = True
    starget_ScaleBL = input("Enter F to convert to Fahrenheit, C to convert to Celsius, or K to convert to Kelvin: ")
else:
   print("You must enter a F, C, or K")

#I'm somewhat familiar with if/elseif/else statements from working with HTML, so this part was fairly easy. There has
#to be a way to check strings without respecting capitalization but I don't think we've covered it yet, so used 'or'
#statements to check for either form of the respective letters. This is probably not the best way to do it.

#If we received a valid input from the first prompt, the rest of the script can execute. Otherwise we skip everything
#and the script ends.
if bcontinueScriptBL == True:
    if stemp_ScaleBL == "F" or stemp_ScaleBL == "f":
        if starget_ScaleBL == "F" or starget_ScaleBL == "f":
            print("The temperature you entered is already in Fahrenheit, silly.")
        elif starget_ScaleBL == "C" or starget_ScaleBL == "c":
            if ftemp_InputBL > 212:
                print("Temp can not be > 212")
            else:
                fconverted_Temp = round(((5.0 / 9) * (ftemp_InputBL - 32)), 1)
                print("The Celsius equivalent is: " + str(fconverted_Temp))
        elif starget_ScaleBL == "K" or starget_ScaleBL == "k":
            if ftemp_InputBL > 212:
                print("Temp can not be > 212")
            else:
                #To get the temperature in Kelvin, first we convert to Celsius, and then we add 273.15.
                fconverted_Temp = round((((5.0 / 9) * (ftemp_InputBL - 32)) + 273.15), 1)
                print("The Kelvin equivalent is: " + str(fconverted_Temp))
        else:
            print("You must enter a F, C, or K")
    elif stemp_ScaleBL == "C" or stemp_ScaleBL == "c":
        if starget_ScaleBL == "C" or starget_ScaleBL == "c":
            print("The temperature you entered is already in Celsius, silly.")
        elif starget_ScaleBL == "F" or starget_ScaleBL == "f":
            if ftemp_InputBL > 100:
                print("Temp can not be > 100")
            else:
                fconverted_Temp = round(((9.0 / 5.0) * (ftemp_InputBL + 32)), 1)
                print("The Fahrenheit equivalent is: " + str(fconverted_Temp))
        elif starget_ScaleBL == "K" or starget_ScaleBL == "k":
            #We don't need to convert the temperature to Celsius if it's already in Celsius; we can just add 273.15.
            fconverted_Temp = round((ftemp_InputBL + 273.15), 1)
            print("The Kelvin equivalent is: " + str(fconverted_Temp))
        else:
            print("You must enter a F, C, or K")
    elif stemp_ScaleBL == "K" or stemp_ScaleBL == "k":
        if starget_ScaleBL == "K" or starget_ScaleBL == "k":
            print("The temperature you entered is already in Kelvin, silly.")
        elif starget_ScaleBL == "F" or starget_ScaleBL == "f":
            if ftemp_InputBL < -459.67:
                #The Kelvin scale doesn't go below 0, so values lower than this would produce an impossible result.
                print("Temp can not be < 459.67")
            elif ftemp_InputBL > 373.15:
                #373.15K = 212F/100C, which is the maximum value we're allowing for the other conversions.
                print("Temp can not be > 373.15")
            #To convert Kelvin to Fahrenheit we reverse-engineer the formula to convert it the other way around; we
            #subtract 273.15 to get the temperature in Celsius, and then convert it to Fahrenheit.
            fconverted_Temp = round(((9.0 / 5.0) * (ftemp_InputBL - 273.15) + 32), 1)
            print("The Fahrenheit equivalent is: " + str(fconverted_Temp))
        elif starget_ScaleBL == "C" or starget_ScaleBL == "c":
            if ftemp_InputBL < -273.15:
                # The Kelvin scale doesn't go below 0, so values lower than this would produce an impossible result.
                print("Temp can not be < -273.15")
            elif ftemp_InputBL > 373.15:
                # 373.15K = 212F/100C, which is the maximum value we're allowing for the other conversions.
                print("Temp can not be > 373.15")
            else:
            #To convert Kelvin to Celsius we simply subtract 273.15.
                fconverted_Temp = round((ftemp_InputBL - 273.15), 1)
                print("The Celsius equivalent is: " + str(fconverted_Temp))
        else:
            print("You must enter a F, C, or K")
    else:
        print("You must enter a F, C, or K")
else:
    #Do nothing, script ends.
    pass


