from formatting import *
from typewriter import *
import re


def continuous_maker(data):
    sentence = data["sentence"]
    verb = data["verb"]
    v1 = data["v1"]
    v2 = data["v2"]
    v3 = data["v3"]
    active_passive = data["active_passive"]
    perfect_continuous = data["perfect_continuous"]
    past_present_future = data["past_present_future"]
    be_form = data["be_form"]
    person_123 = data["person_123"]
    singular_plural = data["singular_plural"]
    instruction("Now let's put our sentence into Continuous Tense")
    while True:
        slow_print("In order to change a sentence to Continuous Tense we need to do what?")
        question_1 = slow_input(f"1. be + v1({v1}) + ing\n2. have + v3({v3})\n3. have + been + v1({v1}) + ing").lower()
        if question_1 == "1" or question_1 == "2" or question_1 == "3":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if question_1 == "1":
        instruction(f"Correct! Continuous Tense is made by changing the verb to 'be + v1({v1}) + ing'!")
    else:
        instruction(f"Not quite...Continuous Tense is made by changing the verb to 'be + v1({v1}) + ing'!")

    #If the sentence is in passive tense

    if active_passive == "passive":
        instruction(f"Our current sentence is {sentence.replace("_", verb)}")

        while True:
            slow_print(f"Is there anything we need to do before we add 'be + v1({v1}) + ing'?")
            slow_print(f"1. Remove '{v3}' from the sentence")
            slow_print(f"2. Keep '{v3}' in the sentence and make the '{be_form}' in front of it the new main verb")
            question_2 = slow_input(f"3. Keep everything the same and add 'have + {v3}' at the end")
            if question_2 == "1" or question_2 == "2" or question_2 == "3":
                break
            else:
                warn("Please input 1, 2, or 3!")
        if question_2 == "2":
            instruction("Correct! When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Continuous Tense, we have to use the 'be' in front as the main verb!")
        elif question_2 == "1":
            instruction(f"Not quite...we still need {v3} to show that the sentence is passive!")
            slow_print("When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Continuous Tense, we have to use the 'be' in front as the main verb!")
        else:
            instruction("Not quite...rather than layer Continuous Tense on top of Passive Tense, we need to combine them together!")
            slow_print("When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Continuous Tense, we have to use the 'be' in front as the main verb!")
        slow_print("For example if our sentence is:")
        slow_print("The boy eats the apple")
        slow_print("Its Passive Tense would be:")
        slow_print("The boy eats the apples --> The apples are eaten by the boy")
        slow_print("If we want to add Continuous Tense as well, we will only change the 'be' verb in front:")
        slow_print("The apples are eaten by the boy --> The apples be eaten by the boy")
        slow_print("Notice how the 'be' verb used to be 'are' but it gets changed back to 'be'!")
        slow_print("We then take the v1 form 'be', add 'be' in front of it, and then add 'ing' to the end of the middle 'be'")
        instruction("Let's now do that with our sentence!")
        slow_print(f"Our original verb: \n{verb}\nbecomes: \n{verb} --> be {v3}")
        slow_print(f"Then we add 'be + v1 + ing' using 'be' as the main verb: \nbe {v3} --> be being {v3}")
        slow_print("Our full sentence is now: ")
        verb = f"be being {v3}"
        instruction(sentence.replace("_", verb))
        while True:
            not_done = slow_input("Are we done?\n1. yes\n2. no")
            if not_done == "1" or not_done == "2":
                break
            else:
                warn("Make sure you type 1 or 2!")

        if not_done == "2":
            slow_print("That's right! We still need to make sure that the first 'be' is in the right form!")
        else:
            slow_print("Not quite! We still need to make sure that the first 'be' is in the right form!")
        slow_print("Remember that we never say:\nI be happy\nWe have to change be --> am")
        instruction("I be happy --> I am happy")
        slow_print("The form that 'be' takes is based on whether the subject is 1st, 2nd, or 3rd person\nand whether it is singular or plural")
        slow_print(f"We already know that our subject is {person_123} {singular_plural} so...")
        slow_print(f"{sentence.replace("_", verb)} becomes: ")
        verb = re.sub(
            r"\bbe\b",
            data["be_form"],
            verb,
            flags=re.IGNORECASE
        )
        instruction(sentence.replace("_", verb))
        data["verb"] = verb
        return data

    #If the sentence is in active tense

    else:
        slow_print(f"Our current sentence is: \n{sentence.replace("_", verb)}")
        slow_print(f"All we need to do to make it into Continuous Tense is make the verb 'be + v1({v1}) + ing'")
        verb = f"be {v1}ing"
        while True:
            instruction(f"Now our sentence is\n{sentence.replace("_", verb)}")
            not_done = slow_input("Are we done?\n1. yes\n2. no")
            if not_done == "1" or not_done == "2":
                break
            else:
                warn("Make sure you type 1 or 2!")
        if not_done == "2":
            slow_print("That's right! We still need to make sure that 'be' is in the right form!")
        else:
            slow_print("Not quite! We still need to make sure that 'be' is in the right form!")
        slow_print("Remember that we never say:\nI be happy\nWe have to change be --> am")
        instruction("I be happy --> I am happy")
        slow_print("The form that 'be' takes is based on whether the subject is 1st, 2nd, or 3rd person\nand whether it is singular or plural")
        slow_print(f"We already know that our subject is {person_123} {singular_plural} so...")
        slow_print(f"{sentence.replace("_", verb)} becomes: ")
        verb = re.sub(
            r"\bbe\b",
            data["be_form"],
            verb,
            flags=re.IGNORECASE
        )
        instruction(sentence.replace("_", verb))
        data["verb"] = verb
        return data
