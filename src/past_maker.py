from formatting import *
from typewriter import *
import re


def past_maker(data):

    slow_print("Now we get to the easy part!")
    slow_print("Let's change our sentence into Past Tense!")
    instruction(data["sentence"].replace("_", data["verb"]))
    slow_print("All we need to do is change the first verb or helping verb to it's past tense form.")


    if data["active_passive"] == "active" and data["perfect_continuous"] == "regular":
        slow_print(f"{data["sentence"].replace("_", data["verb"])} -->")
        data["verb"] = data["v2"]
        slow_print(data["sentence"].replace("_", data["verb"]))
        return data
        # She love me --> She loved me.

    elif data["singular_plural"] == "plural" or data["person_123"] == "2nd person":
        slow_print(f"{data["sentence"].replace("_", data["verb"])} -->")

        data["verb"] = re.sub(
            rf"\b{re.escape(data["be_form"])}\b",
            "were",
            data["verb"],
            flags=re.IGNORECASE
        )

        data["verb"] = re.sub(
            rf"\b{re.escape(data["have_form"])}\b",
            "had",
            data["verb"],
            flags=re.IGNORECASE
        )

        slow_print(data["sentence"].replace("_", data["verb"]))
        return data

    else:
        slow_print(f"{data["sentence"].replace("_", data["verb"])} -->")

        data["verb"] = re.sub(
            rf"\b{re.escape(data["be_form"])}\b",
            "was",
            data["verb"],
            flags=re.IGNORECASE
        )

        data["verb"] = re.sub(
            rf"\b{re.escape(data["have_form"])}\b",
            "had",
            data["verb"],
            flags=re.IGNORECASE
        )

        slow_print(data["sentence"].replace("_", data["verb"]))
        return data
