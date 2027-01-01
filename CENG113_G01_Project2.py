# =============================================================================
# CENG113 - Introduction to Programming
# Project 02 - Battle Robot Combat Simulator
# Group: G01
#
# Group members:
#   Cinar   - Student ID: 340201007
#   Almina  - Student ID: 340201032
#   Yunus   - Student ID: 330201034
#   Eren    - Student ID: 340201037
#
# Description:
#   A turn-based combat simulator played in the console. The player controls
#   one robot (Team 1) and fights against two AI-controlled robots (Team 2) on
#   a 20 x 20 battlefield. Robots can move, fire one of their two weapons, or
#   skip their turn. Damage passes through energy shields, armor and hull.
#   The battle ends when the player's robot is eliminated, only one team is
#   left, or 30 rounds have been played.
# =============================================================================

import random


# =============================================================================
# ===== Constants =====
# Values taken directly from the assignment text. They are data, not logic.
# The weapon arsenal is NOT defined here: the assignment asks for it to be
# defined inside run_simulation().
# =============================================================================

BATTLEFIELD_WIDTH = 20      # X coordinates go from 0 to 19
BATTLEFIELD_HEIGHT = 20     # Y coordinates go from 0 to 19
MAX_ROUNDS = 30             # The battle can last at most 30 rounds

INITIAL_HEALTH = 1000       # MaxHealth and CurrentHealth at the start
INITIAL_ARMOR = 500         # MaxArmor and CurrentArmor at the start
INITIAL_SHIELD = 300        # MaxShield and CurrentShield at the start
INITIAL_SPEED = 2           # Maximum movement distance per turn

PLAYER_TEAM = 1             # Team identifier of the player's robot
AI_TEAM = 2                 # Team identifier of the AI robots



# =============================================================================
# ===== Battlefield and robot creation =====
# =============================================================================

# cinar
def create_battlefield(width, height):
    """Create and return an empty battlefield dictionary."""
    
    battlefield = {"Width": width, "Height": height, "Robots": [], "CurrentRound": 1}
    return battlefield


# cinar
def get_player_weapons(all_weapons):
    """Ask the user to choose 2 weapons and return a list containing exactly two weapon dictionaries"""

    # Show the player the weaponry. Constans can be changed for a better aesthetic
    print(f"{'WEAPON':<28} {'DAMAGE':^8} {'RANGE':^9} {'HIT PROBABILITY':^8}")
    print("=="*32)
    for w in range(len(all_weapons)):
        print(f"{w+1}. {all_weapons[w]['Name']:<25} {all_weapons[w]['Damage']:^8} {all_weapons[w]['Range']:^8} {all_weapons[w]['HitProbability']:^8}")
        print("--"*32)

    # Get player's weapon choices
    player_weapon_1 = input("Choose your first weapon (1-4): ")
    while True:
        try:
            if 0 < int(player_weapon_1) < 5:
                break
            else:
                raise ValueError
            
        except ValueError:
            player_weapon_1 = input("Enter a valid weapon choice (1-4): ")
    
    player_weapon_2 = input("Choose your second weapon (1-4): ")
    while True:
        try:
            if int(player_weapon_1) == int(player_weapon_2):
                raise ValueError
            elif 0 < int(player_weapon_2) < 5:
                break
            else:
                raise ValueError
            
        except ValueError:
            player_weapon_2 = input("Enter a different valid weapon choice (1-4): ")


    chosen_weapons = []
    chosen_weapons.append(all_weapons[int(player_weapon_1) - 1])
    chosen_weapons.append(all_weapons[int(player_weapon_2) - 1])
    return chosen_weapons # Returns a list containing two dictionaries



# almina
def create_robot(name, team, controller, x, y, weapons):
    """Create and return a robot dictionary with the starting statistics."""

    robot = {"Name": name,
             "Team": team,
             "Controller": controller,
             "MaxHealth": INITIAL_HEALTH,
             "CurrentHealth": 1000,
             "MaxArmor": INITIAL_ARMOR,
             "CurrentArmor": 500,
             "MaxShield": INITIAL_SHIELD,
             "CurrentShield": 300,
             "Speed": INITIAL_SPEED,
             "CurrentX": x,
             "CurrentY": y,
             "Weapons": weapons}
    return robot


# =============================================================================
# ===== Geometry helpers =====
# =============================================================================

# yunus
def calculate_distance(x1, y1, x2, y2):
    """Return the Euclidean distance between two positions."""
    # Difference between the two positions on each axis
    difference_x = x2 - x1
    difference_y = y2 - y1

    # Square root with ** 0.5 because the math module is not allowed
    distance = (difference_x ** 2 + difference_y ** 2) ** 0.5
    return distance


# yunus
def is_inside_battlefield(x, y, battlefield):
    """Return True if (x, y) lies inside the battlefield."""
    # Valid X values are 0 .. Width - 1
    if x < 0 or x >= battlefield["Width"]:
        return False

    # Valid Y values are 0 .. Height - 1
    if y < 0 or y >= battlefield["Height"]:
        return False

    return True


# eren
def get_robot_at(x, y, battlefield):
    """Return the active robot at (x, y), or None if the tile is empty."""
    # Check every robot; eliminated robots no longer occupy their tile
    for robot in battlefield["Robots"]:
        if is_eliminated(robot, battlefield):
            continue

        # First active robot standing on this coordinate is the answer
        if robot["CurrentX"] == x and robot["CurrentY"] == y:
            return robot

    # No active robot on this tile
    return None


# =============================================================================
# ===== Movement =====
# =============================================================================

# eren
def move_robot(robot, new_x, new_y, battlefield):
    """Try to move the robot; return True on success, otherwise False."""
    # The destination must lie inside the battlefield
    if not is_inside_battlefield(new_x, new_y, battlefield):
        return False

    # The robot cannot travel farther than its Speed in a single turn
    distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], new_x, new_y)
    if distance > robot["Speed"]:
        return False

    # The destination tile must be empty (distance 0, staying in place, is allowed)
    other_robot = get_robot_at(new_x, new_y, battlefield)
    if other_robot is not None and other_robot is not robot:
        return False

    # All checks passed: update the robot's position and report success
    robot["CurrentX"] = new_x
    robot["CurrentY"] = new_y
    return True


# =============================================================================
# ===== Combat and damage =====
# =============================================================================

# cinar
def take_damage(robot, damage):
    """Apply damage to the robot through shield, armor and hull."""
    
    # Applying damage to shield
    if robot["CurrentShield"] > damage:
        robot["CurrentShield"] -= damage
        
    elif robot["CurrentShield"] == damage:
        robot["CurrentShield"] = 0
        
    else: # shield < damage
        remaining_damage = damage - robot["CurrentShield"]
        robot["CurrentShield"] = 0
    
        max_armor = robot["MaxArmor"]
        current_armor = robot["CurrentArmor"]
        current_health = robot["CurrentHealth"]
        
        # Degrading Armor
        mitigation = 0.75 * current_armor / max_armor
        new_armor = current_armor - (remaining_damage / 2)
        if new_armor < 0:
            new_armor = 0

        # Applying damage to hull
        mitigated_damage = remaining_damage * (1-mitigation)
        new_health = current_health - mitigated_damage
        if new_health < 0:
            new_health = 0
    
        robot["CurrentArmor"] = new_armor
        robot["CurrentHealth"] = new_health


# almina
def fire_weapon(attacker, target_x, target_y, weapon_index, battlefield):
    """Fire a weapon at a coordinate; return HIT, MISS, EMPTY or INVALID."""
    weapons = attacker["Weapons"]

    #Checks if the weapon index is 0 or 1 cuz those r the only valid things and that the game isn't delulu with haha funny number joke
    if weapon_index < 0 or weapon_index >= len(weapons):
        return "INVALID"
    
    #Verify target coordinatessmefs i cant write kordinat
    if not is_inside_battlefield(target_x, target_y, battlefield):
        return "INVALID"
    weapon = weapons[weapon_index]

    #Check if the robot can shoot target or wahtevre
    if not calculate_distance(attacker["CurrentX"], attacker["CurrentY"], target_x, target_y) <= weapon["Range"]:
        return "INVALID"
    
    #Check if the attack hits LETS GO GALMBILINGGG
    if random.random() >= weapon["HitProbability"]:
        return "MISS"
    
    #Identify if active robots r there and if there are then shoot em
    target_robot = get_robot_at(target_x, target_y, battlefield)
    if target_robot is None:
        return "EMPTY"
    else:
        take_damage(target_robot, weapon["Damage"])
        return "HIT"


# =============================================================================
# ===== Robot status =====
# =============================================================================

# yunus
def is_eliminated(robot, battlefield):
    """Return True if the robot has zero health or is outside the battlefield."""
    # A robot with no health left is destroyed
    if robot["CurrentHealth"] <= 0:
        return True

    # A robot that left the battlefield is lost
    if not is_inside_battlefield(robot["CurrentX"], robot["CurrentY"], battlefield):
        return True

    return False


# eren
def get_active_robots(battlefield):
    """Return a new list of the robots that are not eliminated."""
    # Build a fresh list so the battlefield's own Robots list stays untouched
    active_robots = []
    for robot in battlefield["Robots"]:
        if not is_eliminated(robot, battlefield):
            active_robots.append(robot)

    return active_robots


# yunus
def get_hostile_robots(robot, battlefield):
    """Return the active robots that belong to a different team."""
    hostile_robots = []

    # Keep every active robot whose team differs from this robot's team
    for other_robot in get_active_robots(battlefield):
        if other_robot["Team"] != robot["Team"]:
            hostile_robots.append(other_robot)

    return hostile_robots


# =============================================================================
# ===== Display =====
# =============================================================================

# cinar
def print_battlefield(battlefield):
    
    battlefield_width = battlefield["Width"] # 20
    battlefield_height = battlefield["Height"] # 20
    all_robots = battlefield["Robots"] # [robot1, robot2, robot3]  robot = ("Name":, "Team":, "Controller":, "MaxHealth", "CurrentHealth", "MaxArmor", "CurrentArmor", "MaxShield", "CurrentShield", "Speed", "CurrentX", "CurrentY", "Weapeons")
    round_number = battlefield["CurrentRound"] # integer

    # Get active robots
    active_robots = get_active_robots(battlefield)

    empty_cell = "[ ]"
    player_cell = "[P]"
    ai_cell = "[A]"
    
    # Creating empty grid
    grid = [[empty_cell for _ in range(battlefield_width)] for _ in range(battlefield_height)]

    # Placing robots on the grid
    for robot in active_robots:
        y_coordinate = robot["CurrentY"]
        x_coordinate = robot["CurrentX"]
        
        if robot["Controller"] == "Player":
            grid[battlefield_height - 1 - y_coordinate][x_coordinate] = player_cell
        
        if robot["Controller"] == "AI":
            grid[battlefield_height - 1 - y_coordinate][x_coordinate] = ai_cell

    # Printing round number
    x = battlefield_width
    print("="*(x*3+7), "Round", round_number, "="*(x*3+7),)
    print()

    # Printing the grid with rows labeled
    y = battlefield_height - 1
    for row in grid:
        
        if y < 10: # If statement is to adjust the allignment depending on the number of characters. Prints Y from high to low
            print("", y, end="    ")
        else:
            print(y, end="    ")

        for cell in row:
            print(cell, end="    ")   
        print("\n")
        y -= 1
        





# =============================================================================
# ===== Input and setup helpers =====
# =============================================================================

# almina
def get_int_input(prompt, min_value, max_value):
    """Ask the user until a valid integer in the given range is entered."""
    value = input(prompt)
    while True:
        try:
            value = int(value)
            if min_value != None and max_value != None:
                if value < min_value or value > max_value:
                    raise ValueError
            return value
        except ValueError:
            print("Please enter a valid integer.")
            value = input(prompt)


# eren
def select_ai_weapons(arsenal):
    """Randomly choose two different weapons for an AI robot."""
    # random.sample picks two different items, so the AI never gets the same
    # weapon twice
    return random.sample(arsenal, 2)


# =============================================================================
# ===== Turns and game flow =====
# =============================================================================

# almina
def player_turn(robot, battlefield):
    """Handle one turn of the player's robot: Move, Fire or Skip."""
    #Get the move the player wants to do
    move = input(f"{robot['Name']}'s turn.\nChoose a move between three moves; Move (M)/Fire (F)/Skip (S):").strip().upper()
    #Check if the move is valid or if they punched the keyboard like me on cold days
    while move not in ["MOVE", "M", "FIRE", "F", "SKIP", "S"]:
        print("Invalid move. Please choose Move (M), Fire (F), or Skip (S).")
        move = input("Choose a move between three moves; Move (M)/Fire (F)/Skip (S):").strip().upper()

    #Handle the MOVE / M response gotta go fast
    if move == "MOVE" or move == "M":
        #Get the coords
        new_x = get_int_input("Enter the X coordinates to move to (0-19): ", None, None)
        new_y = get_int_input("Enter the Y coordinates to move to (0-19): ", None, None)
        
        state = move_robot(robot, new_x, new_y, battlefield)
        while True:
            if state == False:
                print("Can't move there. Choose another tile.")
                new_x = get_int_input("Enter the X coordinates to move to (0-19): ", None, None)
                new_y = get_int_input("Enter the Y coordinates to move to (0-19): ", None, None)   
                state = move_robot(robot, new_x, new_y, battlefield)
            else:
                print("Moved to the new location.")
                break

    #Handle the FIRE / F response gotta go pew pew
    if move == "FIRE" or move == "F":
        #Get weapon and coords
        weapon_index = get_int_input(f"0 - {robot['Weapons'][0]}\n1 - {robot['Weapons'][1]}\nEnter the weapon index to fire:", 0, 1)
        target_x = get_int_input("Enter the X coordinates to fire at (0-19): ", 0, 19)
        target_y = get_int_input("Enter the Y coordinates to fire at (0-19): ", 0, 19)
        
        state = fire_weapon(robot, target_x, target_y, weapon_index, battlefield)
        while True:
            if state == "HIT":
                print("BOOM. Hit the target.")
                break
            
            elif state == "MISS":
                print("Ughh. Missed the target.")
                break
            
            elif state == "EMPTY":
                print("Those coordinates are empty... Good job.")
                break
            
            elif state == "INVALID":
                print("Select a valid weapon and enemy coordinate.")
                weapon_index = get_int_input(f"0 - {robot['Weapons'][0]}\n1 - {robot['Weapons'][1]}\nEnter the weapon index to fire:", 0, 1)
                target_x = get_int_input("Enter the X coordinates to fire at (0-19): ", 0, 19)
                target_y = get_int_input("Enter the Y coordinates to fire at (0-19): ", 0, 19)
                state = fire_weapon(robot, target_x, target_y, weapon_index, battlefield)                

    #Handle the SKIP / S response gotta go sleep
    if move == "SKIP" or move == "S":
        print(f"{robot['Name']} skipped their turn.")


# yunus
def ai_turn(robot, battlefield):
    """Handle one turn of an AI robot: fire if an enemy is in range, else step closer."""
    robot_x = robot["CurrentX"]
    robot_y = robot["CurrentY"]

    # 1. Find the active enemies; with no enemies there is nothing to do
    hostile_robots = get_hostile_robots(robot, battlefield)
    if len(hostile_robots) == 0:
        print(robot["Name"] + " has no enemies left and skips its turn.")
        return

    # 2. For each weapon, collect the enemies inside its range
    targets_per_weapon = []
    usable_weapon_indexes = []
    for weapon_index in range(len(robot["Weapons"])):
        weapon = robot["Weapons"][weapon_index]
        targets_in_range = []
        for enemy in hostile_robots:
            distance = calculate_distance(robot_x, robot_y, enemy["CurrentX"], enemy["CurrentY"])
            if distance <= weapon["Range"]:
                targets_in_range.append(enemy)
        targets_per_weapon.append(targets_in_range)
        if len(targets_in_range) > 0:
            usable_weapon_indexes.append(weapon_index)

    # 3. If a weapon can reach an enemy: pick a random usable weapon,
    #    then a random enemy in that weapon's range, and fire at it
    if len(usable_weapon_indexes) > 0:
        weapon_index = random.choice(usable_weapon_indexes)
        target = random.choice(targets_per_weapon[weapon_index])
        weapon_name = robot["Weapons"][weapon_index]["Name"]
        result = fire_weapon(robot, target["CurrentX"], target["CurrentY"], weapon_index, battlefield)
        print(robot["Name"] + " fires " + weapon_name + " at " + target["Name"]
              + " (" + str(target["CurrentX"]) + ", " + str(target["CurrentY"]) + "): " + result)
        return

    # 4. No enemy in range: find the nearest enemy
    nearest_enemy = hostile_robots[0]
    nearest_distance = calculate_distance(robot_x, robot_y, nearest_enemy["CurrentX"], nearest_enemy["CurrentY"])
    for enemy in hostile_robots:
        distance = calculate_distance(robot_x, robot_y, enemy["CurrentX"], enemy["CurrentY"])
        if distance < nearest_distance:
            nearest_enemy = enemy
            nearest_distance = distance

    # Step one cell towards it: X and Y each change by -1, 0 or +1
    step_x = 0
    if nearest_enemy["CurrentX"] > robot_x:
        step_x = 1
    elif nearest_enemy["CurrentX"] < robot_x:
        step_x = -1

    step_y = 0
    if nearest_enemy["CurrentY"] > robot_y:
        step_y = 1
    elif nearest_enemy["CurrentY"] < robot_y:
        step_y = -1

    new_x = robot_x + step_x
    new_y = robot_y + step_y

    # 5. Skip the turn if the destination is outside the battlefield or occupied
    if not is_inside_battlefield(new_x, new_y, battlefield):
        print(robot["Name"] + " cannot move outside the battlefield and skips its turn.")
        return
    if get_robot_at(new_x, new_y, battlefield) is not None:
        print(robot["Name"] + " finds (" + str(new_x) + ", " + str(new_y) + ") occupied and skips its turn.")
        return

    # Try the move; skip the turn if move_robot rejects it
    if move_robot(robot, new_x, new_y, battlefield):
        print(robot["Name"] + " moves to (" + str(new_x) + ", " + str(new_y) + ").")
    else:
        print(robot["Name"] + " could not move and skips its turn.")


# eren
def check_game_status(battlefield, player_robot):
    """Return PLAYER_VICTORY, PLAYER_DEFEAT, DRAW, or None if the battle goes on."""
    # The player's robot being destroyed ends the battle immediately in defeat
    if is_eliminated(player_robot, battlefield):
        return "PLAYER_DEFEAT"

    # If no active robot of another team is left, the player has won
    enemy_alive = False
    for robot in get_active_robots(battlefield):
        if robot["Team"] != player_robot["Team"]:
            enemy_alive = True
            break

    if not enemy_alive:
        return "PLAYER_VICTORY"

    # Reaching the round limit without a winner is a draw
    if battlefield["CurrentRound"] > MAX_ROUNDS:
        return "DRAW"

    # Both sides are still alive and the round limit is not reached yet
    return None


# cinar
def run_simulation():
    """Set up the robots and run the battle until it ends."""
    # Defining Common Arsenal
    HEAVY_ROTARY_CANNON = {"Name": "Heavy Rotary Cannon",
                        "Damage": 100,
                        "Range": 12,
                        "HitProbability": 0.85}

    PLASMA_CANNON = {"Name": "Plasma Cannon",
                    "Damage": 250,
                    "Range": 17,
                    "HitProbability": 0.65}

    THERMAL_PROJECTOR = {"Name": "Thermal Projector",
                        "Damage": 300,
                        "Range": 6,
                        "HitProbability": 0.70}

    LONG_RANGE_LASER = {"Name": "Long-Range Laser",
                        "Damage": 200,
                        "Range": 24,
                        "HitProbability": 0.55}

    all_weapons = [HEAVY_ROTARY_CANNON, PLASMA_CANNON, THERMAL_PROJECTOR, LONG_RANGE_LASER]

    # Variable battlefield is assigned to a dictionary
    battlefield = create_battlefield(BATTLEFIELD_WIDTH, BATTLEFIELD_HEIGHT)

    player_robot_name = input("Give your robot a name: ")
    while player_robot_name == "": # Validate the name
        player_robot_name = input("Name cannot be empty. Give your robot a name: ")

    # List containing 2 dictionaries
    player_weapons = get_player_weapons(all_weapons)

    # Create then append 1 player and 2 AI robots to the robots list inside the battlefield dictionary
    player_robot = create_robot(player_robot_name, 1, "Player", 2, 10, player_weapons)
    ai_robot_1 = create_robot("Enemy 1", 2, "AI", 17, 4, select_ai_weapons(all_weapons))
    ai_robot_2 = create_robot("Enemy 2", 2, "AI", 17, 15, select_ai_weapons(all_weapons))
    battlefield["Robots"].append(player_robot)
    battlefield["Robots"].append(ai_robot_1)
    battlefield["Robots"].append(ai_robot_2)

    print_battlefield(battlefield)
    
    # Start the gameplay loop
    while True:
        # Give each active robot exactly one turn per round, in the order in which it appears in the Robots list
        for robot in battlefield["Robots"]:
            if is_eliminated(robot, battlefield):
                continue
            else: # If the robot is not eliminated
                if robot["Controller"] == "Player":
                    player_turn(robot, battlefield)
                elif robot["Controller"] == "AI":
                    ai_turn(robot, battlefield)
        
            state = check_game_status(battlefield, player_robot)
            if state is not None:
                break
            
        if state == "PLAYER_DEFEAT":
            print("You lost :(")
            break
            
        elif state == "PLAYER_VICTORY":
            print("You won :)")
            break
            
        elif state == "DRAW":
            print("Draw :/")
            break
            
        # The round is over: show the battlefield, then move on to the next round
        print_battlefield(battlefield)
        battlefield["CurrentRound"] += 1

        # Check the round limit before the next round starts, so the game never goes past MAX_ROUNDS
        state = check_game_status(battlefield, player_robot)
        if state == "DRAW":
            print("Draw :/")
            break


# =============================================================================
# ===== Program entry point =====
# The simulation starts only when this file is run directly.
# =============================================================================

if __name__ == "__main__":
    run_simulation()
