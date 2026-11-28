from formatting import *
from typewriter import *
import re


def future_maker(data):

    slow_print("Now we get to the easy part!")
    slow_print("Let's change our sentence into Future Tense!")
    slow_print("All we really need to do is add 'will' in front of whatever verb we have.")
    slow_print("There is one small thing to remember though!")
    slow_print("Because 'will' is a helping verb, the helping verb behind it needs to be in it's base form! That means: ")
    slow_print("am/are/is --> be")
    slow_print("has --> have")


    data["verb"] = re.sub(
        rf"\b{re.escape(data["be_form"])}\b",
        "be",
        data["verb"],
        flags=re.IGNORECASE
    )

    data["verb"] = re.sub(
        rf"\b{re.escape(data["have_form"])}\b",
        "have",
        data["verb"],
        flags=re.IGNORECASE
    )

    data["verb"] = f"will {data["verb"]}"

    return data
