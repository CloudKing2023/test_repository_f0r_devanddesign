light = "yellow"

#one "equal to" symbol means assignment
#Double "equal to" symbol is for comparison

# allow colors: red, yellow, green

# TODO: Modify colors into a list
# TODO: Use while loop

# Syntax of an if clause:
    
# if condition:
#    code that runs of the condition is true

if light == "red" or light == "yellow" or light == "green":

    if light == "green" or light == "blinking": #if clause(if block)

        print("Go")
    elif light == "yellow":
        print("Slow down")
    # elif light =="red": # elif clause
    
    else:
        print("Stop")
        
else:
    print("Valid colors are red,green, and yellow ONLY!")

print("")
print("---------------------------------------------")
print("")

temperature = 15
humidity = 15



if temperature > 30 or humidity < 20:
    print("Warning: unusual weather condition detected!")
else:
    print("Weather condition are normal")
    