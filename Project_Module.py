from IPython.display import HTML, display




def calculate_time_left(total_min, walk_min, drink_min, early_min):
    """
    This function will calculate the remaining time the user will have to obtain or make their drink. This is calculated by subtracting the delays & including the mandatory 5 minute water stop.
    The delays are:
        1. walk_min: The time it'll take to travel directly to the destination.
        2. drink_min: The time it'll take to either go to the drink's location, order, and get the drink OR the time it'll take to make the drink.
        3. early_min: The time the user purposefully want to include in the subtraction if they want to arrive to the destination early.
        4. water_time: The mandatory 5 minute break given to the user so they can fill up their water bottle with water.

    Parameters
    ----------
        total_min : int
            Total minutes available before needing to be at the destination.
        walk_min : int
            Minutes it takes to travel straight to the destination.
        drink_min : int
            Minutes it takes to get to the drink place and order/make the drink.
        early_min : int
            Minutes the user wants to arrive early to the destination.

    Returns
    -------
        int
            The remaining minutes (positive means enough time, negative means a deficiency in time).
    """

    water_time = 5
    
    total_needed = walk_min + drink_min + early_min + water_time
    # These below are subtracted so the program can determine if the user has enough time to obtain their drink depending if the integer returned is positive or negative.
    time_left = total_min - total_needed 
    return time_left




def suggested_adjustments(walk_min, early_min, deficiency, destination, drink):
    """
    This function analyzes the user's parameters (walk_min, drink_min, early_min, & water_time). What this function analyzes is the user's inputs and how they can be changed.

    This is done by prioritizing the parameters abled to be sacrificed in the order below:
        1. Shorten or completely remove the time of early arrival.
        2. Shorten the duration of time needed to travel to the destination.
        3. Combine the amount of time wanted to arrive early and a shortened duration of time needed to travel to the destination (e.g. arrive exactly on time & arrive faster).
        4. Determine that there is no pheasable suggestion (individual or combo) that will be possible to obtain the user's drink. 
    
    Parameters
    ----------
        walk_min : int
            Minutes it takes to travel directly to the destination.
        early_min : int
            Minutes the user purposefully wants to arrive early to their destination.
        deficiency : int
            The number of missing minutes causing the schedule conflict (positive value).
        destination : str
            The label of the user's final location today.
        drink : str
            The specific drink craving the user wants to obtain.

    Returns
    -------
        str
            A user-specifically customized string providing a suggestion based on which parameter can safely include the time deficiency within itself.
    """
    # Time of early arrival determined by user will be suggested to be sacrificed first.
    if early_min >= deficiency:
        new_early_min_plan = early_min - deficiency
        if new_early_min_plan == 0:
            return f"however if you decide to arrive at the time you need to be at {destination} instead of {early_min} minutes early, you'll have time for your drink: {drink}!"
        else:
            return f"however if you decide to be {new_early_min_plan} minutes early to your destination: '{destination}' instead of {early_min} minutes,\nthen you'll have enough time for your {drink}!"

    
    # Time of duration of travel determined by user will be suggested to be sacrificed second.
    elif walk_min >= deficiency:
        return f"however if you can shorten your duration of traveling to your destination: '{destination}' by {deficiency} minutes,\nthen you can obtain your {drink} through a quicker way to get your location!"

    
    # Time of the combo of early arrival & duration of travel to destination determined by user will be suggested to be sacrificed third.
    elif (early_min + walk_min) > deficiency:
        return f"but if you arrive right on time at {destination} & shorten the duration of your travel time by {deficiency - early_min} minutes,\nyou can obtain your {drink} but you'll have to risk lots of time!"

    
    # Sacrificing either and or both the early arrival & duration of travel to destination determined by user will still not allow enough time for them to obtain their drink.
    else:
        return f"and unfortunately shortening how early you'd like to arrive and how long it'll take you to arrive to your destination will allow you enough time to get your {drink}.\nTreat yourself tomorrow!"




def run_drink_calculator():
    """
    This function will run the main calulator and interactive portion of the notebook. It'll collect the user's typed/pasted input using text boxes then confirm the inputs given for numerical values are acceptable through try/except blocks. Once validated, the code will print the resulting calculations of the time the user has to obtain a drink. If invalidated, error text describing what the user did wrong will display.

    Parameters and returns have not been included in this documentation as there are none. :)
    
    Parameters
    ----------
    None

    Returns
    -------
    None
    """
    from IPython.display import HTML, display
    display(HTML("<span style='color: #FF7ABE;'>-ˋˏ ༻❁༺ ˎˊ-°❀⋆.ೃ࿔*:･🍵 Time For A Sweet Treat Drink Calculator🧋-ˋˏ ༻❁༺ ˎˊ-°❀⋆.ೃ࿔*:･</span>"))

    # This box will grab the user's main drink craving.
    drink = input("What drink are you mainly craving before the desitnation you need to be at?\n")
    
    # This box will grab the user's label for their destination.
    destination = input("What is the name of your destination (after obtaining your drink) today?\n")

    # Cool feature: a dictionary that'll hold data AND the "Dynamic Text Injection". PURPOSE: 
    inputs = {}
    prompts = {
        "total": f"Currently, how many total minutes do you have before you need to be at your destination: '{destination}'?",
        "early": f"How early (in minutes) do you want to arrive at your destination: '{destination}'?",
        "walk": f"How many minutes does it take to travel straight to your destination: '{destination}'?",
        "drink": f"How many minutes does it take to obtain or make the drink?"
    }

    # THIS IS: A validation loop of inputs. This is the loops that'll process each required question's input then point out any errors specifically in this section. 
    #The point of this is to allow the user to make mistakes without causing the entire program to be restarted.
    for key, prompt_text in prompts.items():
        while True:
            try:
                # This will visually make the interactive box with the questions above!
                user_input = input(f"{prompt_text}\n")
                inputs[key] = int(user_input)
                if inputs[key] < 0:
                    print("What you input wasn't recognized as a positive number or 0. Please enter a positive number or 0.\n")
                    continue
                break
            except ValueError:
                print("What you input is invalid! Please enter a whole number using digits (e.g. 10).\n")

    # This runs THE calculation. 
    time_left = calculate_time_left(inputs["total"], inputs["walk"], inputs["drink"], inputs["early"])
                
    print("=" * 50)
    print(f"This is your personally analyzed plan for obtaining your {drink} before heading to {destination}:")
    print("*(It's been automatically determined you will spend 5 minutes walking to a water refill location and refilling your water bottle)*\n")

    if time_left >= 0:
        print(f"Congrats! You'll have enough time to grab or make your craved drink! By the way, you'll have {time_left} spare minute(s) left over.")
    else:
        deficiency = abs(time_left)
        print(f"Apologies! You won't have enough time to grab or make your {drink} with the current parameters you've chosen.")

        # This will print the suggested parameters to change (if any) to make a difference that'll allow for you to grab your drink.
        suggestion = suggested_adjustments(inputs["walk"], inputs["early"], deficiency, destination, drink)
        print(f"You don't have enough time {suggestion}")