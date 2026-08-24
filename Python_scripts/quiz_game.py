# Nico Figueroa - IMT511A - Quiz Game - What will be the lifecycle of your star?
# This quiz game is based on the lifecycles of stars in space and is intended as an educational game

# The ask_for_name function prompts the user to enter their name and a name for their favorite star
# and returns them both in a single variable structured as a dictionary literal

def ask_for_name():

	name = input("\033[1mWhat is your name?: \033[0m") # Player's name
	star_name = input("\n\033[1mWhat is the name of your star?: \033[0m") # Star's name
	if star_name == '':
		name = "Anonymous"
		star_name = "Your star"

	return {"name": name.upper(), "star name": star_name.upper()} # the function returns a combined string with both names in a dictionary literal structure

# The function ask_multiple_choice_question receives as arguments a question with options entered as a string
# and a number of the options available in the question, then prompts the user with the question selected
# and returns the answer chosen for the question

def ask_multiple_choice_question(question_prompt, options_in_prompt):
	
	option_choice = None # provide a starting value to the loop
	
	while option_choice is None: # check loop starts
		
		print("\n" + question_prompt) # provides the question as an argument included
		option_choice = input("Type the number of your option: ") # prompts the user to enter a value that is converted to a number
		
		if not option_choice.isnumeric() or int(option_choice) == 0 or int(option_choice) > options_in_prompt: # if option is invalid, keep the loop going
			print("\nInvalid option, please try again")
			option_choice = None

	return int(option_choice) # exit loop and return the option selected as an integer number

# The ask_level_of_answer_detail function generates a free response question that prompts the user with
# options describing different levels of detail for their answer and requests an input from the user
# to type an option chosen. Based on the option, the function will return a number which represents the choice.

def ask_level_of_answer_detail(): 
	
	detail = 0 # give the loop a starting value
	while detail == 0: # start check loop
		
		print("\nHow detailed would you like your answer to be?\n\nKindergarden\nStandard\nEnthusiast\nAstrophysicist\n")
		response_chosen = input("Type your response: ").lower() # provide output in lower case to address multiple case entry combinations
		
		if response_chosen != '' or response_chosen.isalpha(): # to validate, reject Enter or non alphabetic characters
			
			if response_chosen.startswith("k"): # Checks for inputs starting like Kindergarden
				detail = 1
			elif response_chosen.startswith("s"): # Checks for inputs starting like Standard
				detail = 2
			elif response_chosen.startswith("e"): # Checks for inputs starting like Enthusiast
				detail = 3
			elif response_chosen.startswith("a"): # Checks for inputs starting like Astrophysicist
				detail = 4
			else: 
				print("\nInvalid input, please try again")

	return detail # return the number assigned to this variable based on the input chosen
		
# The function ask_core_mass_question is a branching question that determines the mass of the star's core depending
# on the initial mass star as a parameter

def ask_core_mass_question(star_mass):
	
	core_mass = 0 # Default for unsupported or non-applicable core masses

	if star_mass == 1: # Core mass not applicable, the star is too small
		core_mass = 0 

	elif star_mass == 2: # Core mass is relevant only if the system is binary
		
		planetary_system = ask_multiple_choice_question("Does your star have a companion (binary system)?:\n1.Yes\n2.No", 2)

		if planetary_system == 1: # this is the branching question, depending on the first answer
			core_mass = ask_multiple_choice_question("What is the mass of your star's core:\n1.<1.4 Sun Masses\n2.>1.4 Sun Masses", 2)
		else:
			core_mass = 0

	elif star_mass == 3: # Core mass applies every time
	
		core_mass = ask_multiple_choice_question("What is the mass of your star's core:\n1.<40 Sun Masses\n2.>40 Sun Masses", 2)

	return int(core_mass) # return a number based on the branch reached

# The report_results function receives previously retrieved parameters of score, name, detail_level and core_mass
# and returns a printed message that depends on the proper combination of these elements
# the lifecycle of stars supporting the explanations can be found here: https://nineplanets.org/star/

def report_results(score, name):
	
	names_intro = "\033[34m\nHere's your answer " + name["name"]+ ": \033[0m" + name["star name"] # Standard intro for all result messages
	
	if score == 100: # The kindergarden level, no details only a simple answer
		print(names_intro + " will shine, grow and fade in many amazing ways!")
	elif score in {201, 301, 401}: # This answer is the same for all levels beyond Kindergarden.
		print(names_intro + " will be a brown dwarf forever!")
	elif score == 216:
		print(names_intro + " is like our sun. It will be a red giant, then a nebula, a white dwarf and last a black dwarf.")	
	elif score == 217:
		print(names_intro + " is like our sun but with a companion. It will be a red giant, then a nova, a white dwarf and last a black dwarf.")	
	elif score == 218:
		print(names_intro + " is like our sun but with a companion. It will be a red giant, then a supernova, a white dwarf and last a black dwarf.")	
	elif score == 282:
		print(names_intro + " is a massive star. It will be a red supergiant, then a Type 2 supernova, and last a neutron star.")	
	elif score == 284:
		print(names_intro + " is a massive star. It will be a red supergiant, then a Type 2 supernova, and finally a black hole.")	
	elif score == 316:
		print(names_intro + " is a low mass star. It will grow to be a red giant, then a planetary nebula, a white dwarf and lastly a black dwarf.")	
	elif score == 317:
		print(names_intro + " is a low mass binary white dwarf system. It will grow to be a red giant, then a nova, a white dwarf and lastly a black dwarf.")	
	elif score == 318:
		print(names_intro + " is a low mass binary white dwarf system. It will grow to be a red giant, then a Type 1a supernova, a white dwarf and lastly a black dwarf.")	
	elif score == 382:
		print(names_intro + " is a massive star. It will grow to be a red supergiant, then will collapse into a Type 2 supernova, a neutron star and lastly a pulsar.")	
	elif score == 410:
		print(names_intro + " is a super massive star. It will grow to be a red supergiant, then will collapse into a Type 2 supernova, and finally an x-ray emitting black hole.")	
	elif score == 416:
		print(names_intro + " is a Class G low mass star. It will expand to be a red giant, then expel its outer rings to form a planetary nebula, will diminish into a white dwarf and lastly fade into a black dwarf.")	
	elif score == 417:
		print(names_intro + " is a Class G low mass binary white dwarf system. It will expand to be a red giant, collapse into a nova, diminish into a white dwarf and lastly fade into a black dwarf.")	
	elif score == 418:
		print(names_intro + " is a Class G low mass binary white dwarf system. It will expand to be a red giant, collapse into a Type 1a supernova, diminish into a white dwarf and lastly fade into a black dwarf.")	
	elif score == 482:
		print(names_intro + " is a massive Class B star. It will expand to be a red supergiant, then will collapse into a Type 2 supernova, a neutron star and lastly a pulsar.")	
	elif score == 510:
		print(names_intro + " is a massive Class O star. It will expand to be a red supergiant, then will collapse into a Type 2 supernova, and finally an x-ray emitting singularity.")	
	else:
		print(names_intro + " cannot exist. Re-confirm your choices.")	

# The take_quiz function enables the execution of this quiz game by calling out all previously defined functions
# in the proper sequence for the game to operate. It ends by providing the user with the expected answer describing 
# the expected lifecycle of their named star.

def take_quiz():

	continue_quiz = None # provide a starting value to the game continuation loop
	while continue_quiz == None: # start loop that allows repeat play
		
		# Game introduction section
		print("\033[1m\033[34m\nWHAT WILL BE THE LIFECYCLE OF YOUR STAR??\n\n		LET'S FIND OUT!\n\033[0m") #This is the introduction section
		names = ask_for_name()
		print("\033[1m\033[34m\n\n	Welcome \033[0m" + names["name"] + "\033[1m\033[34m !!\n\033[0m")
		print("\033[1m\033[34m\nLet's find out what will happen to \033[0m" + names["star name"] + "\033[34m\033[1m during its lifetime!\033[0m")
		
		# questions section
		mass_answer = ask_multiple_choice_question("Select the mass range of your star:\n1.<0.08 Sun Masses\n2.<=8 Sun Masses\n3.>8 Sun Masses", 3)
		class_answer = ask_multiple_choice_question("Select your star class:\n1.Class M (3200 Kelvin - Red)\n2.Class G (5700 Kelvin - Yellow)\n3.Class B (20000 Kelvin - Light Blue)\n4.Class O (40000 Kelvin - Blue)", 4)
		core_mass = ask_core_mass_question(mass_answer)
		detail_level = ask_level_of_answer_detail()
				
		# star score calculation section
		star_score = (mass_answer ** 3) * class_answer # Gives a unique score to mass and class combinations

			# Valid scores for stars:
			# 1 - Brown dwarf (mass 1, class 1)	
			# 16 - Low Mass Star (mass 2, class 2)	
			# 81 - Massive Star type 1 (mass 3, class 3)
			# 108 - Massive Star type 2 (mass 3, class 4)
			# Any other score is a star combination that does not exist, and the user will be prompted with that answer

		# This section factors in the total score also the detail level selected and the mass of the star's core and provides the final combined score
		if detail_level == 1 and star_score in {1, 16, 81, 108}:
			total_score = 100 # There is a single answer for Kindergarden level, regardless of most variables, except if the star is invalid
		elif detail_level == 2:
			total_score = star_score + 200 + core_mass # Expected values 201
		elif detail_level == 3:
			total_score = star_score + 300 + core_mass
		elif detail_level == 4:
			total_score = star_score + 400 + core_mass
		else:
			total_score = 600 # a new range to discard all other scores

		# results reporting section
		report_results(total_score, names)

		# check loop allows to repeat play as desired		
		print("\033[1m\nWould you like to play again?\033[0m")
		again_choice = input("\nType Yes to continue, anything else to finish: ").lower()
		if again_choice.startswith("y") and again_choice != '':
			continue_quiz = None
		else:
			continue_quiz = "End"

if __name__ == '__main__': # Check that program is ran as script and not module

	take_quiz() # Run quiz game
