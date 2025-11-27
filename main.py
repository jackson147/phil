from random import randint

##############################################
# PART 1 - SETUP THE GRID
# Init the grid with zeros
##############################################

# Create a function to print the grid
def print_grid(grid):
    print("Current grid:")
    for x in range(0, len(grid)):
        for y in range(0, len(grid[x])):
            print(grid[x][y], end="  ")
        print()

# First get the size of the grid from the user. It has to be a square so ask for one value
grid_size = input("Input grid size: ")
# Convert it to a number
grid_size = int(grid_size)

# Next initilise our grid (2D array) with all zero values
grid = []
for x in range(0, grid_size):
    grid.append([])
    for y in range(0, grid_size):
        grid[x].append(0)

# Printing the grid here will show all zero values.
print_grid(grid)

##############################################
# PART 2 - Add the prize value data 
# Ask the user for the data and add to grid
##############################################

# Get the 5 different prize values from the user and add them randomly to our grid
first_prize_value = input("Input prize value 1: ")
# Get some random x,y coordinates that adhere to our grid size, this line produces 0->grid_size-1
rand_x = randint(0, grid_size-1) 
rand_y = randint(0, grid_size-1)
# We now override the value on the grid at this coordinate with our new prize value
grid[rand_x][rand_y] = first_prize_value
# We now add this coordinate to a list, because we need to check we're not adding more
# prizes to the same coordinate
# I first turn both coordinates into a single string value (this makes it easier to check later)
coordinate = str(rand_x) + str(rand_y)
# Init an empty list
prize_coordinates = []
# Add the coordinate to the list
prize_coordinates.append(coordinate)
# Print the grid out to see the single prize value assigned
print_grid(grid)

# So we need 4 more prizes added to the grid, I'll do one more the dumb way by copying most of the code above
# Get the next prize value
second_prize_value = input("Input prize value 2: ")

#This time around we need to make sure we haven't generated the same coordinates of anything in the  prize_coordinates list
new_coordinate_found = False
# This loop ends when new_coordinate_found is True.
while(new_coordinate_found is False):
    # Get some random x,y coordinates
    rand_x = randint(0, grid_size-1) 
    rand_y = randint(0, grid_size-1)

    # Convert the cooridnate to a str again
    coordinate = str(rand_x) + str(rand_y)

    # Check it doesn't exist already
    if coordinate not in prize_coordinates:

        # If not  override the zero value on the grid at this coordinate with our new prize value
        grid[rand_x][rand_y] = second_prize_value #Note that this is second prize value

        # We add the new coordinate to our list of prize coordinates
        prize_coordinates.append(coordinate)

        # This will stop the loop
        new_coordinate_found = True

# Ok so we now have two prize values in the grid. Lets print it out again to check
print_grid(grid)


# To add the rest of the prize values we could copy and paste the code above 3 more times
# But he's it in another loop (note we could have done this for all 5 of the prize values)
#This time around we need to make sure we haven't generated the same coordinates of anything in the  prize_coordinates list
for i in range(3,6): # This makes the i loop over 3,4,5

    # Dynamically create the input message
    prize_value = input("Input prize value " + str(i) + ": ")

    new_coordinate_found = False
    # This loop ends when new_coordinate_found is True.
    while(new_coordinate_found is False):
        # Get some random x,y coordinates
        rand_x = randint(0, grid_size-1) 
        rand_y = randint(0, grid_size-1)

        # Convert the cooridnate to a str again
        coordinate = str(rand_x) + str(rand_y)

        # Check it doesn't exist already
        if coordinate not in prize_coordinates:

            # If not  override the zero value on the grid at this coordinate with our new prize value
            grid[rand_x][rand_y] = prize_value # Note changed back to refence just prize_value

            # We add the new coordinate to our list of prize coordinates
            prize_coordinates.append(coordinate)

            # This will stop the loop
            new_coordinate_found = True

# We should now have 5 prize values on our grid
print_grid(grid)

##############################################
# PART 3 - Guess and score
# Ask guesses and track the score
##############################################

# As I've demonstrated input with loops above, I'll do the same here.
# We need 10 guesses from a user so we'll loop 10 times
total_score = 0
guesses_coordinates = []
for i in range(0,10):
    print("GUESS " + str(i) + " of 10")

    # Get the coordinates from the user
    guess_valid = False
    
    # Loop while the guess is invalid (out of bounds or guessed before)
    while(guess_valid is False):
        x_guess = input("Please input x coordinate: ")
        y_guess = input("Please input y coordinate: ")

        # Convert the guesses to ints, need to do maths on them later.
        x_guess = int(x_guess)
        y_guess = int(y_guess)

        # Convert the cooridnate to a str
        coordinate = str(x_guess) + str(y_guess)

        # This is a lot of boolean logic shoved together.
        # It's just checking if the input x & y are in the bounds of the grid size and if the guess is new
        if x_guess >= 0 \
            and x_guess < grid_size \
            and y_guess >= 0 \
            and y_guess < grid_size \
            and coordinate not in guesses_coordinates:

            # Add valid guess to list for tracking
            guesses_coordinates.append(coordinate)

            # This will end the loop
            guess_valid = True
            

    # At this point we have a valid guess, so we get the value on the grid for those coordinates
    # Note the we need to convert the value back to an int to do maths on it
    grid_value = int(grid[x_guess][y_guess])

    # If it's greater than zero it's a valid guess
    if grid_value > 0:
        # Add the value to the score
        total_score += grid_value
        
        #Replace the value in the grid with a negative of the same value
        grid[x_guess][y_guess] = grid_value * -1
    else:
        # It's and invalid guess, don't modify the score but mark the grid with -1 to show a bad guess
        grid[x_guess][y_guess] = -1

    # After each valid guess we'll print the grid
    print_grid(grid)


# Finally at this point all guesses are complete, so display final score and grid
print("FINAL SCORE: " + str(total_score))
print_grid(grid)
