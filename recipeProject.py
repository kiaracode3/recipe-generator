from termcolor import colored  
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")


def main(recipe):
        
    # Header
    result = ""
    result += "\n" + "=" * 30
    result += "\n" + " " * 12 + "RECIPE"
    result += "\n" + "=" * 30

    # Title
    result += f"\n\nTitle: {recipe['title']}\n"

    # Ingredients
    result += "Ingredients:\n"
    for item in recipe['ingredients']:
        result += f" • {item}\n"

    # Instructions
    result += "\nInstructions:\n"
    result += recipe["instructions"] + "\n"

    result += "=" * 30
    result += "\n    Enjoy your recipe! :)"
    result += "\n" + "=" * 30

    return result


def fileSaveFunc (userOutput):
    loop = 0
    while loop <= 3:
        userFileSave = input("Would you like to save this recipe to a file? Type 1 for yes and 2 for no: ")
        if userFileSave == '1':
            loop = loop + 4
            print("Saving your recipe to a file called recipeOutput.txt")

            with open('recipeOutput.txt', 'w') as f:
                f.write(userOutput)

            print(colored("You should now be able to access the file recipeOutput.txt. Happy Cooking!",'green'))
        elif userFileSave == '2':
            loop = loop + 4
            print(colored("Ok we won't save the file, happy cooking! ",'green'))
            
        else:
            loop = loop + 1
            print(colored("Please input a correct value. The number 1 for yes or 2 for no.", 'red'))
            if loop == 3:
                print(colored("Too many failed attempts. Restart the program with correct input", 'white', 'on_red'))
                break 
            else:
                continue
loop2 = 0
attempts = 0 

import requests
while True:
    
    query = input(colored("What is an ingredient you want in your recipe?: ", 'cyan')) #gets input

    api_url = f'https://api.api-ninjas.com/v2/recipe?ingredients={query}' #uses input for url that gets sent to API

    response = requests.get(api_url, headers={'X-Api-Key': API_KEY}) #API request

    if response.status_code == requests.codes.ok: #checks if request was successful
        recipes = response.json() #turns response into python
        
        if len(recipes) == 0: 
            #checks if any recipes returned
            print(colored("No recipes were found for that ingredient, try another!",'red'))
            attempts = attempts + 1
            if attempts == 3:
                print(colored("Too many failed attempts. Run the program again with correct input",'white','on_red'))
                break
            else:
                continue
             
        else:
            #API returns one recipe
            recipe = recipes[0] 
            output = main(recipe)
            print(output)
            # Asks if user wants to save the recipe
            fileSaveFunc(output)

            #asks if user wants to find another recipe
            again = input(colored("Would you like to search for another recipe with a new ingredient? (1 = yes and 2 = no): ", 'cyan'))
            if again == '1':
                print("Okay, lets find you a new recipe!")
                continue
            elif again == '2':
                print(colored("Okay, Enjoy your meal!", 'green'))
                break
            else:
                loop2 = loop2 + 1
                print(colored("Please input a correct value. The number 1 for yes or 2 for no.",'red'))
                if loop2 == 3:
                    print(colored("Too many failed attempts. Restart the program with correct input",'white','on_red'))
                    break
                else:
                    continue
    #prints error message if something went wrong with API                
    else:
        print("Error:", response.status_code, response.text)
        break


