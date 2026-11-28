from formatting import *
from typewriter import *
import re


def past_maker(data):

    slow_print("Now we get to the easy part!")
    slow_print("Let's change our sentence into Past Tense!")
    instruction(data["sentence"].replace("_", data["verb"]))
    slow_print("All we need to do is change the first verb or helping verb to it's past tense form.")


    if data["active_passive"] == "active" and data["perfect_continuous"] == "regular":
        print(f"{data["sentence"].replace("_", data["verb"])} -->")
        data["verb"] = data["v2"]
        print(data["sentence"].replace("_", data["verb"]))
        return data
        # She love me --> She loved me.

    elif data["singular_plural"] == "plural" or data["person_123"] == "2nd person":
        print(f"{data["sentence"].replace("_", data["verb"])} -->")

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

        print(data["sentence"].replace("_", data["verb"]))
        return data

    else:
        print(f"{data["sentence"].replace("_", data["verb"])} -->")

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

        print(data["sentence"].replace("_", data["verb"]))
        return data


    if data["active_passive"] == "active" and data["perfect_continuous"] == "perfect":
        pass
        # She has loved me --> She had loved me

    if data["active_passive"] == "active" and data["perfect_continuous"] == "continuous":
        pass
        # She is loveing me --> She was loveing me

    if data["active_passive"] == "active" and data["perfect_continuous"] == "perfect continuous":
        pass
        # She has been loveing me --> She had been loveing me

    if data["active_passive"] == "passive" and data["perfect_continuous"] == "regular":
        pass
        # I am loved by her --> I was loved by her

    if data["active_passive"] == "passive" and data["perfect_continuous"] == "perfect":
        pass
        # I have been loved her --> I had been loved by her

    if data["active_passive"] == "passive" and data["perfect_continuous"] == "continuous":
        pass
        # I am being loved by her  --> I was being loved by her

    if data["active_passive"] == "passive" and data["perfect_continuous"] == "perfect continuous":
        pass
        # I have been being loved by her --> I had been being loved by her
