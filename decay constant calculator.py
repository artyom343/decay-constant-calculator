while True:
    half_life_of_the_substance = input("Enter the half life of the substance: ")
    
    try:
        decay_constant = 0.693 / float(half_life_of_the_substance)
        print("The decay constant is: " + str(decay_constant))
        break  # Exit the loop if input is valid
while True:
    except ValueError:
        print("Invalid input. Please enter a valid number for the half life.")
        break