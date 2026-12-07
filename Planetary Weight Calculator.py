#Name: Brandon Leavitt
#Assignment: Planetary Weights
#Reflections:
#The main thing I liked about this assignment was that it was a good opportunity to learn about formatting in Python.

#That was also the thing I struggled with, specifically getting the outputs to align. I don't recall this being
#covered in the reading material, but perhaps I overlooked it. I did find a page on Google explaining how Python
#formatting works, which is mainly what I used to eventually solve this issue.

#I formatted the output using the format function to insert spaces to either the right or left of the output,
#depending on where I wanted it to align. I've never used this formatting function before, so learning about it and
#getting it right took some time.

#Three things I learned were about the formatting alignment specifiers (<, >, and ^), that Python scripts close
#instantly when they finish executing, making it impossible to read the output, and that PyCharm's code autofill is
#actively and consciously evil and will try to sabotage me at every opportunity.

#Here is the Earth weight ratios for each planet as variables.
mercury_weight_ratio = 0.38
venus_weight_ratio = 0.91
moon_weight_ratio = 0.165
mars_weight_ratio = 0.38
jupiter_weight_ratio = 2.34
saturn_weight_ratio = 0.93
uranus_weight_ratio = 0.92
neptune_weight_ratio = 1.12
pluto_weight_ratio = 0.066

#Here we ask the user for their name and Earth weight.
subject_name_input = input("What is your name?")
subject_weight_input = input("What is your weight on Earth in pounds?")
#Here we convert their name into a string and their weight into a float.
subject_name = str(subject_name_input)
earth_weight = float(subject_weight_input)
#Here we greet the user by their name.
print("Hello, " + subject_name +"! You weigh " + str(earth_weight) +" pounds on Earth. Let's find out what you weigh on our Solar System's other planets...")
# Here we calculate their weights on other planets and the Moon, save them as new variables, and then display those variables.
# We will format those variables to 10 characters with 2 decimal places, then convert them to a string and add " pounds" for readability.
# We will then print them, using format commands to align them.
mercury_weight = earth_weight * mercury_weight_ratio
mercury_weight = f"{mercury_weight:10.2f}"
mercury_weight = str(mercury_weight) + str(" pounds.")
print(f"{"On Mercury, you weigh ":<35} {str(mercury_weight):>10}")
venus_weight = earth_weight * venus_weight_ratio
venus_weight = f"{venus_weight:10.2f}"
venus_weight = str(venus_weight) + str(" pounds.")
print(f"{"On Venus, you weigh ":<35} {str(venus_weight):>10}")
moon_weight = earth_weight * moon_weight_ratio
moon_weight = f"{moon_weight:10.2f}"
moon_weight = str(moon_weight) + str(" pounds.")
print(f"{"On the Moon, you weigh ":<35} {str(moon_weight):>10}")
mars_weight = earth_weight * mars_weight_ratio
mars_weight = f"{mars_weight:10.2f}"
mars_weight = str(mars_weight) + str(" pounds.")
print(f"{"On Mars, you weigh ":<35} {str(mars_weight):>10}")
jupiter_weight = earth_weight * jupiter_weight_ratio
jupiter_weight = f"{jupiter_weight:10.2f}"
jupiter_weight = str(jupiter_weight) + str(" pounds.")
print(f"{"On Jupiter, you weigh ":<35} {str(jupiter_weight):>10}")
saturn_weight = earth_weight * saturn_weight_ratio
saturn_weight = f"{saturn_weight:10.2f}"
saturn_weight = str(saturn_weight) + str(" pounds.")
print(f"{"On Saturn, you weigh ":<35} {str(saturn_weight):>10}")
uranus_weight = earth_weight * uranus_weight_ratio
uranus_weight = f"{uranus_weight:10.2f}"
uranus_weight = str(uranus_weight) + str(" pounds.")
print(f"{"On Uranus, you weigh ":<35} {str(uranus_weight):>10}")
neptune_weight = earth_weight * neptune_weight_ratio
neptune_weight = f"{neptune_weight:10.2f}"
neptune_weight = str(neptune_weight) + str(" pounds.")
print(f"{"On Neptune, you weigh ":<35} {str(neptune_weight):>10}")
pluto_weight = earth_weight * pluto_weight_ratio
pluto_weight = f"{pluto_weight:10.2f}"
pluto_weight = str(pluto_weight) + str(" pounds.")
print(f"{"On Pluto, you weigh ":<35} {str(pluto_weight):>10}")
#I added this because the window closes instantly upon script completion when running in command prompt.
#This requests an input at the end of the script, which in function requires the user to press
#Enter to allow the script to finish. Full discloser, I found out about this via Google, I do not
#remember it being discussed in any of the reading material.
input("Press the Enter key to end the script")
