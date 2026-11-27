from formatting import *
from typewriter import *



def singular_plural_123(subject, data):
    while True:
        person_123 = slow_input("1. 1st person\n2. 2nd person\n3. 3rd person").lower()
        if person_123 == "1" or person_123 == "2" or person_123 == "3":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if person_123 == "1":
        data["person_123"] = "1st person"
    elif person_123 == "2":
        data["person_123"] = "2nd person"
    elif person_123 == "3":
        data["person_123"] = "3rd person"

    while True:
        slow_print(f"And is the subject({subject}): ")
        singular_plural = slow_input("1. Singular\n2. Plural").lower()
        if singular_plural == "1" or singular_plural == "2":
            break
        else:
            warn("Please input 1 or 2!")
    if singular_plural == "1":
        data["singular_plural"] = "singular"
    elif singular_plural == "2":
        data["singular_plural"] = "plural"

    if data["person_123"] == "1st person" and data["singular_plural"] == "singular":
        data["be_form"] = "am"
        data["have_form"] = "have"

    elif data["person_123"] == "3rd person" and data["singular_plural"] == "singular":
        data["be_form"] = "is"
        data["have_form"] = "has"

    else:
        data["be_form"] = "are"
        data["have_form"] = "have"

    return data
