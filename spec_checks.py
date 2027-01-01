# spec_checks.py
# NOT part of the submission. Only for the group to check the main file.
# Every check below uses only values written explicitly in the assignment.
# Run with:  python3 spec_checks.py
# While function bodies are still "pass", most checks FAIL. That is expected.

import CENG113_G01_Project2 as sim

# Two weapons copied from the assignment table, used to build test robots.
CANNON = {"Name": "Heavy Rotary Cannon", "Damage": 100, "Range": 12, "HitProbability": 0.85}
THERMAL = {"Name": "Thermal Projector", "Damage": 300, "Range": 6, "HitProbability": 0.70}

ROBOT_KEYS = [
    "Name", "Team", "Controller", "MaxHealth", "CurrentHealth", "MaxArmor",
    "CurrentArmor", "MaxShield", "CurrentShield", "Speed", "CurrentX",
    "CurrentY", "Weapons",
]


def make_robot(x, y, team=1, controller="Player"):
    """Build a test robot with the group's create_robot()."""
    return sim.create_robot("Test", team, controller, x, y, [dict(CANNON), dict(THERMAL)])


def check_create_battlefield():
    bf = sim.create_battlefield(20, 20)
    assert isinstance(bf, dict), "create_battlefield must return a dict"
    assert set(bf.keys()) == {"Width", "Height", "Robots", "CurrentRound"}, "wrong keys: %s" % list(bf.keys())
    assert bf["Width"] == 20 and bf["Height"] == 20, "wrong size"
    assert bf["Robots"] == [], "Robots must start empty"
    assert bf["CurrentRound"] == 1, "CurrentRound must start at 1"


def check_create_robot():
    r = make_robot(2, 10)
    assert isinstance(r, dict), "create_robot must return a dict"
    assert set(r.keys()) == set(ROBOT_KEYS), "wrong keys: %s" % list(r.keys())
    assert r["MaxHealth"] == 1000 and r["CurrentHealth"] == 1000, "health must be 1000/1000"
    assert r["MaxArmor"] == 500 and r["CurrentArmor"] == 500, "armor must be 500/500"
    assert r["MaxShield"] == 300 and r["CurrentShield"] == 300, "shield must be 300/300"
    assert r["Speed"] == 2, "speed must be 2"
    assert r["CurrentX"] == 2 and r["CurrentY"] == 10, "wrong position"
    assert len(r["Weapons"]) == 2, "robot must have exactly two weapons"


def check_distance_3_4_5():
    assert sim.calculate_distance(0, 0, 3, 4) == 5, "(0,0)->(3,4) must be 5"


def check_distance_diagonal():
    d = sim.calculate_distance(10, 10, 11, 11)
    assert d is not None and abs(d - 1.41) < 0.01, "(10,10)->(11,11) must be ~1.41, got %s" % d


def check_take_damage_example():
    r = make_robot(5, 5)
    r["CurrentArmor"] = 400
    r["CurrentShield"] = 100
    result = sim.take_damage(r, 250)
    assert result is None, "take_damage must return None"
    assert abs(r["CurrentHealth"] - 940) < 1e-6, "health must be 940, got %s" % r["CurrentHealth"]
    assert abs(r["CurrentArmor"] - 325) < 1e-6, "armor must be 325, got %s" % r["CurrentArmor"]
    assert abs(r["CurrentShield"] - 0) < 1e-6, "shield must be 0, got %s" % r["CurrentShield"]


def check_eliminated_zero_health():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(5, 5)
    r["CurrentHealth"] = 0
    assert sim.is_eliminated(r, bf) is True, "robot with 0 health must be eliminated"


def check_eliminated_outside():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(-2, 10)
    assert sim.is_eliminated(r, bf) is True, "robot at (-2, 10) must be eliminated"


def check_active_robots_keeps_list():
    bf = sim.create_battlefield(20, 20)
    alive = make_robot(5, 5)
    dead = make_robot(6, 6, team=2, controller="AI")
    dead["CurrentHealth"] = 0
    bf["Robots"].append(alive)
    bf["Robots"].append(dead)
    active = sim.get_active_robots(bf)
    assert active == [alive], "only the living robot must be active"
    assert len(bf["Robots"]) == 2, "original Robots list must not be modified"
    assert active is not bf["Robots"], "must return a new list"


def check_move_too_far():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(10, 10)
    bf["Robots"].append(r)
    assert sim.move_robot(r, 13, 10, bf) is False, "distance 3 with Speed 2 must fail"
    assert r["CurrentX"] == 10 and r["CurrentY"] == 10, "position must not change"


def check_move_outside_allowed():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(0, 10)
    bf["Robots"].append(r)
    assert sim.move_robot(r, -1, 10, bf) is True, "leaving the battlefield must not be forbidden"
    assert sim.is_eliminated(r, bf) is True, "a robot outside the battlefield is eliminated"


def check_move_occupied():
    bf = sim.create_battlefield(20, 20)
    a = make_robot(5, 5)
    b = make_robot(6, 5)
    bf["Robots"].append(a)
    bf["Robots"].append(b)
    assert sim.move_robot(a, 6, 5, bf) is False, "moving onto another active robot must fail"
    assert a["CurrentX"] == 5, "position must not change"


def check_fire_out_of_range():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(0, 0)
    bf["Robots"].append(r)
    # Thermal Projector (index 1) has range 6; (10, 0) is 10 units away.
    assert sim.fire_weapon(r, 10, 0, 1, bf) == "INVALID", "out-of-range shot must be INVALID"


def check_fire_bad_index():
    bf = sim.create_battlefield(20, 20)
    r = make_robot(0, 0)
    bf["Robots"].append(r)
    assert sim.fire_weapon(r, 1, 1, 5, bf) == "INVALID", "weapon index 5 must be INVALID"


CHECKS = [
    check_create_battlefield,
    check_create_robot,
    check_distance_3_4_5,
    check_distance_diagonal,
    check_take_damage_example,
    check_eliminated_zero_health,
    check_eliminated_outside,
    check_active_robots_keeps_list,
    check_move_too_far,
    check_move_outside_allowed,
    check_move_occupied,
    check_fire_out_of_range,
    check_fire_bad_index,
]


def main():
    passed = 0
    for check in CHECKS:
        try:
            check()
            print("PASS  " + check.__name__)
            passed += 1
        except Exception as error:  # keep going even if one check crashes
            print("FAIL  %s: %s: %s" % (check.__name__, type(error).__name__, error))
    print("\n%d/%d passed" % (passed, len(CHECKS)))


if __name__ == "__main__":
    main()
