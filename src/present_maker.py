from formatting import *
from typewriter import *


def present_maker(data):

    slow_print("The nice thing about present tense, is that it is the default tense for everything we have done so far.")
    slow_print("That means we don't need to change anything!")
    return data


    if data["active_passive"] == "active" and data["perfect_continuous"] == "regular":
        pass
        # She love me --> She loved me.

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
