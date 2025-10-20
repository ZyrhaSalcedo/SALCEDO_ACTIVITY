myList = ["Earth", "Fire", "Wind", "Water"]

#access
print(myList)
print(myList[0])

#change/update
print(f"Before: {myList[1]}")
myList[1] = "Ghost"
print(f"after: {myList[1]}")

#add - appending
myList.append("Psychic")
print(f"After appending: {myList}")