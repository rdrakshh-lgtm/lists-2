'''num = int(input("Enter a number: "))

match num % 2:
    case 0:
        print(f"{num} is Even")
    case 1:
        print(f"{num} is Odd")'''


'''role = input("Enter user role (admin, editor, viewer): ").lower()

match role:
    case "admin":
        print("Access granted to all resources.")
    case "editor":
        print("You can edit content.")
    case "viewer":
        print("You can view content.")
    case _:
        print("Invalid role!")'''

'''sides = int(input("Enter the number of sides: "))

match sides:
    case 3:
        print("This is a Triangle.")
    case 4:
        print("This is a Quadrilateral.")
    case 5:
        print("This is a Pentagon.")
    case 6:
        print("This is a Hexagon.")
    case _:
        print("Unknown shape.")
'''

'''light = input("Enter traffic light color (red, yellow, green): ").lower()

match light:
    case "red":
        print("Stop!")
    case "yellow":
        print("Get ready!")
    case "green":
        print("Go!")
    case _:
        print("Invalid color!")'''

'''status_code = int(input("Enter an HTTP status code: "))

match status_code:
    case 200:
        print("OK: The request was successful.")
    case 404:
        print("Not Found: The resource could not be found.")
    case 500:
        print("Internal Server Error.")
    case 403:
        print("Forbidden: Access denied.")
    case _:
        print("Unknown status code.")'''

'''currency = input("Enter currency symbol ($, €, ₹, ¥): ")

match currency:
    case "$":
        print("Currency: US Dollar")
    case "€":
        print("Currency: Euro")
    case "₹":
        print("Currency: Indian Rupee")
    case "¥":
        print("Currency: Japanese Yen")
    case _:
        print("Unknown currency symbol.")'''
'''
char = input("Enter a character: ").lower()

match char:
    case 'a' | 'e' | 'i' | 'o' | 'u':
        print(f"{char} is a vowel.")
    case _:
        print(f"{char} is a consonant.")'''


direction = input("Enter a direction (north, south, east, west): ").lower()

match direction:
    case "north":
        print("You are heading towards the North.")
    case "south":
        print("You are heading towards the South.")
    case "east":
        print("You are heading towards the East.")
    case "west":
        print("You are heading towards the West.")
    case _:
        print("Unknown direction.")





