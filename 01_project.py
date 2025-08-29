import random

subject = ["shahrukh khan", "virat kohli", "nirmala sitaraman", "modi ji", "auto rikshaw driver from delhi", "A mumbai cat", "bhabiji"]

actions = ["launches", "declear war on", "eats", "orders", "celebrates", "dances with", "cancel"]

places_or_things = ["at red fort", "in mumbai local train", "during ipl matches", "at india gate", "inside parliament", "at ganga ghat", "a plate of"]


while True:
    subj = random.choice(subject)
    act = random.choice(actions)
    place = random.choice(places_or_things)

    headlines = f"BREAKING NEWS:  {subj} {act} {place}"

    print("\n"+ headlines)

    user_input = input("\n Do you want another line yes/no: ").strip().lower()

    if user_input == "no":
        break

print("\nGood By")
