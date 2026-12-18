# =============================================================================
# CENG113 - Introduction to Programming
# Project 02 - Battle Robot Combat Simulator
# Group: G01
#
# Group members:
#   Cagan   - Student ID: XXXXXXXXX
#   Almina  - Student ID: XXXXXXXXX
#   Yunus   - Student ID: XXXXXXXXX
#   Eren    - Student ID: XXXXXXXXX
#
# Description:
#   A turn-based combat simulator played in the console. The player controls
#   one robot (Team 1) and fights against two AI-controlled robots (Team 2) on
#   a 20 x 20 battlefield. Robots can move, fire one of their two weapons, or
#   skip their turn. Damage passes through energy shields, armor and hull.
#   The battle ends when the player's robot is eliminated, only one team is
#   left, or 30 rounds have been played.
#
# Rules we must follow (from the assignment):
#   - Single file, only "import random", no classes.
#   - Robots, weapons and the battlefield are dictionaries; lists hold them.
#   - The 13 required function names / parameters / return values must not
#     change.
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

# cagan
def create_battlefield(width, height):
    """
    Create and return a new, empty battlefield dictionary.

    Parameters:
        width (int): Battlefield width (number of columns).
        height (int): Battlefield height (number of rows).

    Returns:
        dict: The new battlefield dictionary.

    Steps:
        1. Build a dictionary with exactly these keys:
           "Width", "Height", "Robots", "CurrentRound".
        2. "Width" and "Height" take the values of the parameters.
        3. "Robots" starts as an empty list.
        4. "CurrentRound" starts at 1.
        5. Return the dictionary.

    Notes:
        - Do not add robots here; run_simulation() adds them later.
        - Key names must match the assignment exactly (case-sensitive).

    Used by:
        run_simulation() (cagan).
    """
    pass


# almina
def create_robot(name, team, controller, x, y, weapons):
    """
    Create and return a new robot dictionary with the starting statistics.

    Parameters:
        name (str): The robot's name.
        team (int): Team identifier (PLAYER_TEAM or AI_TEAM).
        controller (str): Either "Player" or "AI".
        x (int): Starting horizontal position.
        y (int): Starting vertical position.
        weapons (list): A list containing exactly two weapon dictionaries.

    Returns:
        dict: The new robot dictionary.

    Steps:
        1. Build a dictionary with these 13 keys (exact spelling):
           Name, Team, Controller, MaxHealth, CurrentHealth, MaxArmor,
           CurrentArmor, MaxShield, CurrentShield, Speed, CurrentX,
           CurrentY, Weapons.
        2. Name, Team, Controller come from the parameters.
        3. MaxHealth and CurrentHealth both start at INITIAL_HEALTH (1000).
        4. MaxArmor and CurrentArmor both start at INITIAL_ARMOR (500).
        5. MaxShield and CurrentShield both start at INITIAL_SHIELD (300).
        6. Speed starts at INITIAL_SPEED (2).
        7. CurrentX and CurrentY come from x and y.
        8. Weapons holds the two weapon dictionaries.
        9. Return the dictionary.

    Notes:
        - Max and Current values of each defensive system must be equal at
          the start.
        - Recommended: put copies of the weapon dictionaries into the robot,
          so that no robot can change the dictionaries in the shared arsenal.

    Used by:
        run_simulation() (cagan), spec_checks.py.
    """
    pass


# =============================================================================
# ===== Geometry helpers =====
# =============================================================================

# yunus
def calculate_distance(x1, y1, x2, y2):
    """
    Calculate the Euclidean distance between two positions.

    Parameters:
        x1, y1 (int/float): Coordinates of the first position.
        x2, y2 (int/float): Coordinates of the second position.

    Returns:
        float: The distance between the two positions.

    Steps:
        1. Use the formula from the assignment:
           d = sqrt((x2 - x1)^2 + (y2 - y1)^2)
        2. Return d.

    Notes:
        - The "math" module is NOT allowed (only "random" may be imported).
          Take the square root with the power operator "** 0.5".
        - The assignment requires this function to be used for BOTH movement
          validation and weapon range checks; do not compute distances
          anywhere else.
        - Examples: (0, 0) -> (3, 4) is 5.0; (10, 10) -> (11, 11) is ~1.41.

    Used by:
        move_robot() (eren), fire_weapon() (almina), ai_turn() (yunus).
    """
    pass


# yunus
def is_inside_battlefield(x, y, battlefield):
    """
    Helper: check whether a coordinate lies inside the battlefield.

    Parameters:
        x (int): Horizontal coordinate.
        y (int): Vertical coordinate.
        battlefield (dict): The battlefield dictionary.

    Returns:
        bool: True if the coordinate is inside, otherwise False.

    Steps:
        1. A coordinate is inside when 0 <= x < Width and 0 <= y < Height
           (Width and Height are read from the battlefield dictionary).
        2. Return True or False accordingly.

    Notes:
        - Read the size from the battlefield, not from the constants, so the
          function works for any battlefield size.

    Used by:
        is_eliminated() (yunus), fire_weapon() (almina), ai_turn() (yunus).
    """
    pass


# eren
def get_robot_at(x, y, battlefield):
    """
    Helper: find the ACTIVE robot that stands on a given coordinate.

    Parameters:
        x (int): Horizontal coordinate.
        y (int): Vertical coordinate.
        battlefield (dict): The battlefield dictionary.

    Returns:
        dict or None: The active robot at (x, y), or None if the tile is
        empty.

    Steps:
        1. Go through the robots on the battlefield.
        2. Skip robots that are eliminated (use is_eliminated()).
        3. If a remaining robot's CurrentX and CurrentY equal x and y,
           return that robot.
        4. If no robot was found, return None.

    Notes:
        - Eliminated robots must never "occupy" a tile.

    Used by:
        move_robot() (eren), fire_weapon() (almina), ai_turn() (yunus),
        print_battlefield() (cagan, optional).
    """
    pass


# =============================================================================
# ===== Movement =====
# =============================================================================

# eren
def move_robot(robot, new_x, new_y, battlefield):
    """
    Try to move a robot to a new position.

    Parameters:
        robot (dict): The robot that wants to move.
        new_x (int): Destination horizontal coordinate.
        new_y (int): Destination vertical coordinate.
        battlefield (dict): The battlefield dictionary.

    Returns:
        bool: True if the movement succeeded, otherwise False.

    Steps:
        1. Calculate the distance between the robot's current position and
           the destination with calculate_distance().
        2. If the distance is greater than the robot's Speed, the move is
           invalid -> return False.
        3. If the destination is occupied by ANOTHER active robot
           (get_robot_at()), the move is invalid -> return False.
           The moving robot itself does not count as an obstacle.
        4. Otherwise update CurrentX and CurrentY and return True.
        5. When the move is invalid, CurrentX and CurrentY must stay
           unchanged.

    Notes:
        - Moving OUTSIDE the battlefield must NOT be blocked. If the distance
          is valid the move succeeds; the robot is then treated as eliminated
          by is_eliminated().
          Example: (5, 10) -> (-2, 10) is too far for Speed 2, but
          (0, 10) -> (-1, 10) is a valid move that eliminates the robot.
        - Example: Speed 2, (10, 10) -> (11, 11) is valid (~1.41);
          (10, 10) -> (13, 10) is invalid (3.0).
        - Open question for the group: is "moving" to the robot's own tile
          (distance 0) a valid move? See README.

    Used by:
        player_turn() (almina), ai_turn() (yunus).
    """
    pass


# =============================================================================
# ===== Combat and damage =====
# =============================================================================

# cagan
def take_damage(robot, damage):
    """
    Apply incoming damage to a robot through its three defensive layers.

    Parameters:
        robot (dict): The robot that is hit. It is modified directly.
        damage (int/float): The incoming damage (the weapon's Damage).

    Returns:
        None

    Steps:
        1. Energy shields (CurrentShield) absorb damage first.
           - If the damage is less than the remaining shield, the shield
             absorbs all of it and the remaining damage is 0.
           - Otherwise the shield drops to 0 and the rest of the damage
             (D_remaining) moves on to the armor.
           - Shields never regenerate.
        2. Armor mitigation ratio, computed with the armor value BEFORE it
           is degraded in this hit:
               M = 0.75 * CurrentArmor / MaxArmor     (at most 75 %)
        3. Damage that reaches the hull:
               D_hull = D_remaining * (1 - M)
        4. Armor degradation:
               D_armor = 0.5 * D_remaining
           CurrentArmor cannot go below 0.
        5. Subtract D_hull from CurrentHealth. CurrentHealth cannot go
           below 0.

    Notes:
        - Change the given dictionary directly; do not create a new robot.
        - Be careful about division by zero if MaxArmor were 0.
        - Shield, armor and health must never become negative.

    Test case (from the assignment, section 5.4):
        Before: Health 1000/1000, Armor 400/500, Shield 100/300
        Incoming damage: 250
          - Shield absorbs 100, 150 damage remains
          - M = 0.75 * 400 / 500 = 0.60
          - Hull receives 150 * (1 - 0.60) = 60
          - Armor loses 0.5 * 150 = 75
        After:  Health 940, Armor 325, Shield 0

    Used by:
        fire_weapon() (almina).
    """
    pass


# almina
def fire_weapon(attacker, target_x, target_y, weapon_index, battlefield):
    """
    Try to fire one of the attacker's weapons at a target coordinate.

    Parameters:
        attacker (dict): The robot that fires.
        target_x (int): Target horizontal coordinate.
        target_y (int): Target vertical coordinate.
        weapon_index (int): Index of the weapon in attacker["Weapons"]
                            (0 or 1).
        battlefield (dict): The battlefield dictionary.

    Returns:
        str: One of "HIT", "MISS", "EMPTY", "INVALID".

    Steps (in this order; ALL validity checks happen before any random
    number is drawn):
        1. Check that weapon_index points to an existing weapon in the
           attacker's Weapons list. If not -> "INVALID".
        2. Check that the target lies inside the battlefield
           (is_inside_battlefield()). If not -> "INVALID".
        3. Calculate the distance between the attacker and the target with
           calculate_distance(). If it is greater than the weapon's Range
           -> "INVALID".
        4. Use the random module to decide whether the shot hits; it must
           hit with probability HitProbability (0.85 means 85 %).
           If it misses -> "MISS".
        5. If it hits, look for an active robot on the target tile
           (get_robot_at()).
           - If there is one, call take_damage(that_robot, weapon Damage)
             and return "HIT".
           - If the tile is empty, return "EMPTY".

    Notes:
        - The player may fire at empty tiles; such shots are wasted.
        - Friendly fire is allowed. If the attacker targets its own tile it
          damages itself.
        - Weapon statistics must never be changed.

    Used by:
        player_turn() (almina), ai_turn() (yunus).
    """
    pass


# =============================================================================
# ===== Robot status =====
# =============================================================================

# yunus
def is_eliminated(robot, battlefield):
    """
    Decide whether a robot has been eliminated.

    Parameters:
        robot (dict): The robot to check.
        battlefield (dict): The battlefield dictionary.

    Returns:
        bool: True if the robot is eliminated, otherwise False.

    Steps:
        1. If CurrentHealth is zero (or less), the robot is eliminated.
        2. If its position (CurrentX, CurrentY) is outside the battlefield
           (is_inside_battlefield()), the robot is eliminated.
        3. Otherwise it is still active.

    Notes:
        - This function only checks; it must not change the robot or remove
          it from the Robots list.
        - Examples: a robot with CurrentHealth 0 -> True;
          a robot at (-2, 10) -> True.

    Used by:
        get_robot_at() (eren), get_active_robots() (eren),
        check_game_status() (eren), print_battlefield() (cagan),
        run_simulation() (cagan).
    """
    pass


# eren
def get_active_robots(battlefield):
    """
    Return a NEW list containing every robot that is not eliminated.

    Parameters:
        battlefield (dict): The battlefield dictionary.

    Returns:
        list: Active robot dictionaries.

    Steps:
        1. Start with a new, empty list.
        2. For every robot in battlefield["Robots"], use is_eliminated() to
           decide whether it is still active.
        3. Add the active ones to the new list.
        4. Return the new list.

    Notes:
        - The original Robots list must NOT be modified; eliminated robots
          stay in it.
        - The assignment requires is_eliminated() to be used here.

    Used by:
        get_hostile_robots() (yunus), check_game_status() (eren),
        run_simulation() (cagan).
    """
    pass


# yunus
def get_hostile_robots(robot, battlefield):
    """
    Helper: return the active robots that belong to a different team.

    Parameters:
        robot (dict): The robot whose enemies we want.
        battlefield (dict): The battlefield dictionary.

    Returns:
        list: Active robots whose Team differs from robot["Team"].

    Steps:
        1. Get the active robots with get_active_robots().
        2. Keep only those whose Team is different from the given robot's
           Team.
        3. Return the resulting list.

    Notes:
        - The given robot itself never appears (same team).

    Used by:
        ai_turn() (yunus).
    """
    pass


# =============================================================================
# ===== Display =====
# =============================================================================

# cagan
def print_battlefield(battlefield):
    """
    Print the battlefield to the console.

    Parameters:
        battlefield (dict): The battlefield dictionary.

    Returns:
        None

    Steps:
        1. Print the current round number (CurrentRound).
        2. Print the complete grid, one row per line:
           - Rows go from the HIGHEST Y (Height - 1, i.e. 19) down to 0.
           - Columns go from X = 0 to Width - 1 (19).
        3. Each cell is printed as:
           - "[ ]" for an empty cell,
           - "[P]" for the player-controlled robot (Controller "Player"),
           - "[A]" for an AI-controlled robot (Controller "AI").
        4. Eliminated robots are not shown (their cells look empty).

    Notes:
        - Optional extras: axis numbers, and a short summary of each robot's
          health / armor / shield under the grid. Extras must not break the
          required cell format.

    Used by:
        run_simulation() (cagan).
    """
    pass


# =============================================================================
# ===== Input and setup helpers =====
# =============================================================================

# almina
def get_int_input(prompt, min_value, max_value):
    """
    Helper: ask the user for an integer until a valid one is entered.

    Parameters:
        prompt (str): The text shown to the user.
        min_value (int or None): Smallest allowed value, or None for no
                                 lower limit.
        max_value (int or None): Largest allowed value, or None for no
                                 upper limit.

    Returns:
        int: The valid integer the user entered.

    Steps:
        1. Show the prompt and read the input.
        2. If the input is not a valid integer, print an error message and
           ask again.
        3. If a limit is given and the value is outside it, print an error
           message (mention the allowed range) and ask again.
        4. When the value is valid, return it as an int.

    Notes:
        - None limits are needed for movement targets: moving outside the
          battlefield is allowed, so -1 or 20 must be accepted there.
        - The program must not crash on input like "abc" or "".

    Used by:
        select_player_weapons() (eren), player_turn() (almina).
    """
    pass


# eren
def select_player_weapons(arsenal):
    """
    Helper: let the player choose two DIFFERENT weapons from the arsenal.

    Parameters:
        arsenal (list): The list of the four weapon dictionaries.

    Returns:
        list: A list containing the two chosen weapon dictionaries.

    Steps:
        1. Show the arsenal as a numbered list (1-4) with each weapon's
           Name, Damage, Range and HitProbability.
        2. Ask for the first weapon number with get_int_input().
        3. Ask for the second weapon number with get_int_input().
        4. If the second choice is the same weapon as the first, warn the
           player and ask again.
        5. Return the two chosen weapons in a list.

    Notes:
        - The numbers shown to the player start at 1, list indexes start
          at 0.

    Used by:
        run_simulation() (cagan).
    """
    pass


# eren
def select_ai_weapons(arsenal):
    """
    Helper: randomly choose two DIFFERENT weapons for an AI robot.

    Parameters:
        arsenal (list): The list of the four weapon dictionaries.

    Returns:
        list: A list containing two distinct weapon dictionaries.

    Steps:
        1. Use the random module to pick two different weapons from the
           arsenal.
        2. Return them in a list.

    Notes:
        - The same weapon must never be picked twice for one robot.

    Used by:
        run_simulation() (cagan).
    """
    pass


# =============================================================================
# ===== Turns and game flow =====
# =============================================================================

# almina
def player_turn(robot, battlefield):
    """
    Handle one complete turn of the player-controlled robot.

    Parameters:
        robot (dict): The player's robot.
        battlefield (dict): The battlefield dictionary.

    Returns:
        None

    Steps:
        1. Show the player the options Move, Fire and Skip. It helps to also
           show the robot's position, health/armor/shield and its weapons.
        2. Move:
           - Ask for destination X and Y (integers, use get_int_input()).
             Coordinates outside the battlefield ARE accepted (the robot
             will be eliminated); warning the player is allowed.
           - Call move_robot(). If it returns False, explain why (too far /
             tile occupied) and ask again.
        3. Fire:
           - Ask for the weapon (1 or 2, which means index 0 or 1) and the
             target X and Y.
           - Call fire_weapon(). If it returns "INVALID", explain why and
             ask again. Otherwise print the result ("HIT", "MISS",
             "EMPTY").
        4. Skip: end the turn without changing anything.
        5. Invalid menu choices, non-integers and out-of-range values must
           be explained and asked again.

    Notes:
        - A VALID action uses up the turn. An INVALID action must NOT use up
          the turn: keep asking until a valid action happens.

    Used by:
        run_simulation() (cagan).
    """
    pass


# yunus
def ai_turn(robot, battlefield):
    """
    Handle one complete turn of an AI-controlled robot.

    Parameters:
        robot (dict): The AI robot whose turn it is.
        battlefield (dict): The battlefield dictionary.

    Returns:
        None

    Steps:
        1. Find the active hostile robots (get_hostile_robots()). If there
           are none, skip the turn.
        2. For each of the two weapons, find which hostile robots are within
           its Range (use calculate_distance()).
        3. If at least one weapon can reach at least one hostile robot:
           - randomly pick one of the weapons that can reach a hostile
             robot,
           - randomly pick one hostile robot within that weapon's range,
           - fire at that robot's coordinates with fire_weapon().
        4. If no weapon can reach any hostile robot:
           - find the nearest hostile robot,
           - try to move ONE grid cell towards it: X and Y may each change
             by -1, 0 or +1 (a diagonal step is allowed, ~1.41 <= Speed).
        5. If that destination is occupied, outside the battlefield or
           otherwise invalid, skip the turn.

    Notes:
        - The AI must never deliberately fire at empty tiles or at friendly
          robots.
        - No pathfinding or advanced AI is expected.
        - Print what the AI did and the result so the player can follow the
          battle.

    Used by:
        run_simulation() (cagan).
    """
    pass


# eren
def check_game_status(battlefield, player_robot):
    """
    Decide whether the battle has ended.

    Parameters:
        battlefield (dict): The battlefield dictionary.
        player_robot (dict): The player's robot.

    Returns:
        str or None: "PLAYER_VICTORY", "PLAYER_DEFEAT", "DRAW", or None if
        the battle continues.

    Steps (check in EXACTLY this order):
        1. If the player's robot is eliminated -> "PLAYER_DEFEAT".
        2. Look at the teams of the active robots (get_active_robots()).
           If exactly one team remains and it is the player's team
           -> "PLAYER_VICTORY".
        3. If exactly one team remains and it is not the player's team
           -> "PLAYER_DEFEAT".
        4. If no team remains -> "DRAW".
        5. If CurrentRound is greater than MAX_ROUNDS (30) -> "DRAW".
        6. Otherwise return None.

    Notes:
        - The order matters; do not rearrange the checks.

    Used by:
        run_simulation() (cagan).
    """
    pass


# cagan
def run_simulation():
    """
    Create and run the complete combat simulator.

    Parameters:
        None

    Returns:
        None

    Steps:
        1. Define the arsenal INSIDE this function: a list of four weapon
           dictionaries (keys Name, Damage, Range, HitProbability):
             Heavy Rotary Cannon  - Damage 100, Range 12, HitProbability 0.85
             Plasma Cannon        - Damage 250, Range 17, HitProbability 0.65
             Thermal Projector    - Damage 300, Range 6,  HitProbability 0.70
             Long-Range Laser     - Damage 200, Range 24, HitProbability 0.55
        2. Create a 20 x 20 battlefield with create_battlefield().
        3. Ask the player for a robot name and two distinct weapons
           (select_player_weapons()).
        4. Create the player's robot: Team 1 (PLAYER_TEAM), Controller
           "Player", position (2, 10).
        5. Create two AI robots: Team 2 (AI_TEAM), Controller "AI",
           positions (17, 4) and (17, 15). Give each two weapons with
           select_ai_weapons().
        6. Add all robots to battlefield["Robots"] in this order: player,
           AI 1, AI 2.
        7. Game loop: in every round, give each ACTIVE robot exactly one
           turn, in the order of the Robots list (player_turn() for
           Controller "Player", ai_turn() for Controller "AI").
        8. After EVERY turn, call check_game_status(). If it returns a
           result, the battle ends immediately.
        9. When a round is complete: print the battlefield
           (print_battlefield()), increase CurrentRound by 1, and check the
           status again (this is how the 30-round limit ends the game).
        10. Announce the final result (PLAYER_VICTORY / PLAYER_DEFEAT /
            DRAW) in a clear message.

    Notes:
        - The battle must never go beyond 30 rounds.
        - Eliminated robots stay in the Robots list.
        - Printing the battlefield once before the first round is allowed.
        - OPEN QUESTION: The spec says "Make sure at least one weapon
          contains the word turbo in it", but the four predefined weapon
          names do not contain "turbo" and weapon statistics must not be
          modified. Confirm with the TAs before deciding.

    Used by:
        The if __name__ == "__main__": block at the bottom of this file.
    """
    pass


# =============================================================================
# ===== Program entry point =====
# The simulation starts only when this file is run directly.
# =============================================================================

if __name__ == "__main__":
    run_simulation()
