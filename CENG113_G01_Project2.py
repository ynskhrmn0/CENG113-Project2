# =============================================================================
# CENG113 - Introduction to Programming
# Project 02 - Battle Robot Combat Simulator
# Group: G01
#
# Group members:
#   Cinar   - Student ID: 340201007
#   Almina  - Student ID: XXXXXXXXX
#   Yunus   - Student ID: 330201034
#   Eren    - Student ID: XXXXXXXXX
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

# Defining Common Arsenal
HEAVY_ROTARY_CANNON = {"Name": "Heavy Rotary Canon",
                       "Damage": 100,
                       "Range": 12,
                       "HitProbability": 0.85}

PLASMA_CANNON = {"Name": "Plasma Canon",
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


# =============================================================================
# ===== Battlefield and robot creation =====
# =============================================================================

# cinar
def create_battlefield(width, height):
    """Create and return an empty battlefield dictionary."""
    
    battlefield = {"Width": width, "Height": height, "Robots": [], "CurrentRound": 1}
    return battlefield


# almina
def create_robot(name, team, controller, x, y, weapons):
    """Create and return a robot dictionary with the starting statistics."""
    pass


# =============================================================================
# ===== Geometry helpers =====
# =============================================================================

# yunus
def calculate_distance(x1, y1, x2, y2):
    """Return the Euclidean distance between two positions."""
    pass


# yunus
def is_inside_battlefield(x, y, battlefield):
    """Return True if (x, y) lies inside the battlefield."""
    pass


# eren
def get_robot_at(x, y, battlefield):
    """Return the active robot at (x, y), or None if the tile is empty."""
    pass


# =============================================================================
# ===== Movement =====
# =============================================================================

# eren
def move_robot(robot, new_x, new_y, battlefield):
    """Try to move the robot; return True on success, otherwise False."""
    pass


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
        max_health = robot["MaxHealth"]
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
            robot["CurrentHealh"] = new_health


# almina
def fire_weapon(attacker, target_x, target_y, weapon_index, battlefield):
    """Fire a weapon at a coordinate; return HIT, MISS, EMPTY or INVALID."""
    pass


# =============================================================================
# ===== Robot status =====
# =============================================================================

# yunus
def is_eliminated(robot, battlefield):
    """Return True if the robot has zero health or is outside the battlefield."""
    pass


# eren
def get_active_robots(battlefield):
    """Return a new list of the robots that are not eliminated."""
    pass


# yunus
def get_hostile_robots(robot, battlefield):
    """Return the active robots that belong to a different team."""
    pass


# =============================================================================
# ===== Display =====
# =============================================================================

# cinar
def print_battlefield(battlefield):
    """Print the round number and the battlefield grid."""
    pass


# =============================================================================
# ===== Input and setup helpers =====
# =============================================================================

# almina
def get_int_input(prompt, min_value, max_value):
    """Ask the user until a valid integer in the given range is entered."""
    pass


# eren
def select_player_weapons(arsenal):
    """Let the player choose two different weapons from the arsenal."""
    pass


# eren
def select_ai_weapons(arsenal):
    """Randomly choose two different weapons for an AI robot."""
    pass


# =============================================================================
# ===== Turns and game flow =====
# =============================================================================

# almina
def player_turn(robot, battlefield):
    """Handle one turn of the player's robot: Move, Fire or Skip."""
    pass


# yunus
def ai_turn(robot, battlefield):
    """Handle one turn of an AI robot: fire if an enemy is in range, else step closer."""
    pass


# eren
def check_game_status(battlefield, player_robot):
    """Return PLAYER_VICTORY, PLAYER_DEFEAT, DRAW, or None if the battle goes on."""
    pass


# cinar
def run_simulation():
    """Set up the robots and run the battle until it ends."""
    pass


# =============================================================================
# ===== Program entry point =====
# The simulation starts only when this file is run directly.
# =============================================================================

if __name__ == "__main__":
    run_simulation()
