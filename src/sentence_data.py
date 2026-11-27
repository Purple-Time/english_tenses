from formatting import *
from typewriter import *


def sentence_data():
    heading("Hello! Today we will practice using tenses in English!")
    slow_print("What sentence should we use?")
    sentence = input("(Remove the verb and helping verbs and replace them with an underscore (_)\nExample: She _ her grandparents.\n> ").lower()
    sentence = sentence.replace(".", "")
    instruction(f"Your sentence is:\n{sentence.replace('_', '________')}")
    verb = slow_input("What verb should we use?").lower()
    v1 = slow_input(f"Ok let's use {verb}!\nCan you give me the v1 form?").lower()
    v2 = slow_input("what about v2?").lower()
    v3 = slow_input("and v3?").lower()
    slow_print("Perfect! So the present tense of your sentence will look like this:")
    instruction(sentence.replace("_", v1))
    print("\n")
    while True:
        ap = slow_input("Now let's decide if we want our sentence to be: \n1. Active\n2. Passive").lower()
        if ap == "1" or ap == "2":
            break
        else:
            warn("Please input either 1 or 2!")
    if ap == "1":
        ap = "active"
        slow_print("Ok! The sentence is active\n")
    if ap == "2":
        ap = "passive"
        slow_print("Ok! The sentence is passive\n")
    while True:
        pc = slow_input("Now let's decide if we want our sentence to be: \n1. Continuous\n2. Perfect\n3. Perfect Continuous\n4. Regular Sentence").lower()
        if pc == "1" or pc == "2" or pc == "3" or pc == "4":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if pc == "1":
        pc = "continuous"
        slow_print("Ok, the sentence is Continuous!\n")
    if pc == "2":
        pc = "perfect"
        slow_print("Ok, the sentence is Perfect!\n")
    if pc == "3":
        pc = "perfect continuous"
        slow_print("Ok, the sentence is Perfect Continuous!\n")
    if pc == "4":
        pc = "regular"
        slow_print("Ok, the sentence has no advanced tense!\n")
    while True:
        ppf = slow_input("And finally, Let's decide if the sentence should be: \n1. Past\n2. Present\n3. Future").lower()
        if ppf == "1" or ppf == "2" or ppf == "3":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if ppf == "1":
        ppf = "past"
        slow_print("Ok, the sentence is past tense!\n")
    if ppf == "2":
        ppf = "present"
        slow_print("Ok, the sentence is present tense!\n")
    if ppf == "3":
        ppf = "future"
        slow_print("Ok, the sentence is future tense!\n")

    sentence_data_dict = {
        "sentence": sentence,
        "verb": "_",
        "v1": v1,
        "v2": v2,
        "v3": v3,
        "active_passive": ap,
        "perfect_continuous": pc,
        "past_present_future": ppf,
        "person_123": None,
        "singular_plural": None,
        "be_form": None,
        "have_form": None
    }
    return sentence_data_dict
