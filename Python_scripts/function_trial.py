# This script defines a function to ask the user for the desired level of detail in an answer.
# The user can choose from Kindergarden, Normal, Enthusiast, or Astrophysicist levels.

def ask_level_of_answer_detail(): 
	
	detail = 0
	while detail == 0:
		
		print("\nHow detailed would you like your answer to be?\n\nKindergarden\nNormal\nEnthusiast\nAstrophysicist\n")
		response_chosen = input("Type your response: ")
		print(response_chosen.lower())
		print(detail)
		
		if response_chosen.lower() in "kindergarden": # Checks for inputs resembling Kindergarden
			detail = 1
		elif response_chosen.lower() in "normal": # Checks for inputs resembling Normal
			detail = 2
		elif response_chosen.lower() in "enthusiast": # Checks for inputs resembling Enthusiast
			detail = 3
		elif response_chosen.lower() in "astrophysicist": # Checks for inputs resembling Astrophysicist
			detail = 4
		else: 
			print("\nInvalid input, please try again\n")

	print(detail)
	return detail

if __name__ == '__main__':

        ask_level_of_answer_detail()
