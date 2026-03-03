print("Welcome to Boulder grade finder v2.0\nMade by Charlie Liu")

print("\nThe purpose of this project is to estimate a boulder grade before the routesetters grade it.")

score = 0

wall_angle = input("\nWall angle? Slab, Vertical, Slight Overhang, Steep Overhang, Roof (Pick one): ").lower().strip()
if wall_angle == "slab":
    score -= 2
elif wall_angle == "vertical":
    score += 0
elif wall_angle == "slight overhang":
    score += 2
elif wall_angle == "steep overhang":
    score += 4
elif wall_angle == "roof":
    score += 6

move_count = int(input("\nMove count? "))
move_count = move_count // 5
score += move_count

print("\nHold Types (Enter quantity)")
jugs = int(input("How many Jugs? "))
crimps = int(input("How many Crimps? "))
slopers = int(input("How many Slopers? "))
pinches = int(input("How many Pinches? "))
pockets = int(input("How many Pockets? "))

score += (jugs * -1) + (crimps * 2) + (slopers * 2) + (pinches * 1) + (pockets * 3)

print("\nDynamic / Power Elements")
dynos = int(input("How many Dynos? "))
if dynos == 0:
    score += 0
elif dynos == 1:
    score += 4
elif dynos >= 2:
    score += 7
big_reaches = input("Big Reaches? None, Some, Many (Pick One): ").lower()
if big_reaches == "none":
    score += 0
elif big_reaches == "some":
    score += 2
elif big_reaches == "many":
    score += 4

footwork = input("\nTechnical Footwork - Easy Footwork, Normal Footwork, Precise Footwork (Pick one): ").lower().strip()
if footwork == "easy footwork":
    score += 0
elif footwork == "normal footwork":
    score += 1
elif footwork == "precise footwork":
    score += 3

print("\nExtra Technique Bonus")
heel_hooks = input("Heel Hooks Present? y/n ").lower()
if heel_hooks == "y":
    score += 2
toe_hooks = input("Toe Hooks Present? y/n ").lower()
if toe_hooks == "y":
    score += 2
core_tension = input("Core Intensive Tension? y/n ").lower()
if core_tension == "y":
    score += 2

print("\nFinal Difficulty Score:", score)

if score <= 5:
    print("Grade: V0")
elif score >= 6 and score <= 9:
    print("Grade: V1")
elif score >= 10 and score <= 14:
    print("Grade: V2")
elif score >= 15 and score <= 19:
    print("Grade: V3")
elif score >= 20 and score <= 24:
    print("Grade: V4")
elif score >= 25 and score <= 30:
    print("Grade: V5")
elif score >= 31 and score <= 36:
    print("Grade: V6")
elif score >= 37 and score <= 43:
    print("Grade: V7")
elif score >= 44 and score <= 50:
    print("Grade: V8")
elif score >= 51:
    print("Grade: V9+")