from formatting import *
from typewriter import *


def present_maker(data):

    slow_print("The nice thing about present tense, is that it is the default tense for everything we have done so far.")
    slow_print("That means we don't need to change anything!")

    if data["singular_plural"] == "singular" and data["person_123"] == "3rd person" and data["verb"] == data["v1"]:
        slow_print("Well...except for 3rd person singular verbs!")
        slow_print("You still have to add an 's' to those...")
        data["verb"] = f"{data["v1"]}s"


    return data
