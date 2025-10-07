numbers = [10, 20, 30, 40]

# adding 15 between 10 and 20 #
numbers.insert(1,15)
print(numbers)

# removing the last number #
numbers.pop()
print(numbers)

# count how many red there are #
colors = ["green", "red", "blue", "red", "yellow","red"]
print(colors.count("red"))

# find the index of "yellow" #
print(colors.index("yellow"))

# sort the list in ascending order #
scores = [90, 70, 80, 60]
scores.sort()
print(scores)

# sort the list in descending order #
scores.reverse()
print(scores)

# copy lists #
animals = ["dog","cat","bird"]
pets = animals.copy()

# add fish to pets only #
pets.append("fish")
print(animals)
print(pets)

# print the width and height separeately #
dimentions = (1920, 1080)
print("Width:",dimentions[0])
print("Height:",dimentions[1])

# convert between list & tuple #
colors = ("red","green","blue")
# convert it into a list #
color_list = list(colors)
print(color_list)

# adding yellow #
color_list.append("yellow")
print(color_list)

# convert list into tuple again #
colors = tuple(color_list)
print(colors)


# Grocery program #
groceries = []

# asking user for three items and add them to the list #
user_input = input("Enter grocery items you want to buy (seperate them by commas):\n").strip()
groceries = user_input.split(",")

# asking user what they have already bought #
while True:
  stuff_bought = input("So far, what have you bought? (please type done when you are done):").strip()
  
  if stuff_bought.lower() == "done":
    break # stop when user put done
  
  if stuff_bought in groceries:
    groceries.remove(stuff_bought)
    print("Removed:", stuff_bought) # showing stuff that bought and been deleted
    print("Remaining groceries:", groceries) # showing remaining groceries
  
  else:
    print("That was not in the list")

# after the loop
print("All done! final groceries list:", groceries)
