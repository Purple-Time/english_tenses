from formatting import *
from typewriter import *


def perfect_continuous_maker(data):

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
    instruction("Now let's put our sentence into Perfect Continuous Tense")
    while True:

        slow_print("In order to change a sentence to Perfect Continuous Tense we need to do what?")
        question_1 = slow_input(f"1. be + v1({v1}) + ing\n2. have + v3({v3})\n3. have + been + v1({v1}) + ing").lower()
        if question_1 == "1" or question_1 == "2" or question_1 == "3":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if question_1 == "3":
        instruction(f"Correct! Perfect Continuous Tense is made by changing the verb to 'have + been + v1({v1}) + ing'!")
    else:
        instruction(f"Not quite...Perfect Continuous Tense is made by changing the verb to 'have + been + v1({v1}) + ing'!")

        #If the sentence is in passive tense

    if active_passive == "passive":
        instruction(f"Our current sentence is {sentence.replace("_", verb)}")
        while True:
            slow_print(f"Is there anything we need to do before we add 'have + been + v1({v1}) + ing'?")
            slow_print(f"1. Remove '{v3}' from the sentence")
            slow_print(f"2. Keep '{v3}' in the sentence and make the '{be_form}' in front of it the new main verb")
            question_2 = slow_input(f"3. Keep everything the same and add 'have + {v3}' at the end")
            if question_2 == "1" or question_2 == "2" or question_2 == "3":
                break
            else:
                warn("Please input 1, 2, or 3!")
        if question_2 == "2":
            instruction("Correct! When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Perfect Continuous Tense, we have to use the 'be' in front as the main verb!")
        elif question_2 == "1":
            instruction(f"Not quite...we still need {v3} to show that the sentence is passive!")
            slow_print("When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Perfect Continuous Tense, we have to use the 'be' in front as the main verb!")
        else:
            instruction("Not quite...rather than layer Perfect Continuous Tense on top of Passive Tense, we need to combine them together!")
            slow_print("When a sentence is in passive tense, the final verb should always be in v3 form.\nIf we want to add an advanced tense like Perfect Continuous Tense, we have to use the 'be' in front as the main verb!")
        slow_print("For example if our sentence is:")
        slow_print("The boy eats the apple")
        slow_print("Its Passive Tense would be:")
        slow_print("The boy eats the apples --> The apples are eaten by the boy")
        slow_print("If we want to add Perfect Continuous Tense as well, we will only change the 'be' verb in front:")
        slow_print("The apples are eaten by the boy --> The apples be eaten by the boy")
        slow_print("Notice how the 'be' verb used to be 'are' but it gets changed back to 'be'!")
        slow_print("We then take the v1 form 'be', add 'have been' in front of it, and then add 'ing' behind it")
        instruction("Let's now do that with our sentence!")
        slow_print(f"Our original verb: \n{verb}\nbecomes: \n{verb} --> be {v3}")
        slow_print(f"Then we add 'have + been + v1 + ing' using 'be' as the main verb: \nbe {v3} --> have been being {v3}")
        slow_print("Our full sentence is now: ")
        verb = f"have been being {v3}"
        instruction(sentence.replace("_", verb))
        while True:
            not_done = slow_input("Are we done?\n1. yes\n2. no")
            if not_done == "1" or not_done == "2":
                break
            else:
                warn("Make sure you type 1 or 2!")
        if person_123 == "3rd person" and singular_plural == "singular" and not_done == "2":
            slow_print("That's right! We still need to change 'have' to 'has' because has must be used with 3rd person singular subjects")
            slow_print("have --> has")
            verb = f"{data["have_form"]} been being {v3}"
            heading(sentence.replace("_", verb))
        elif person_123 == "3rd person" and singular_plural == "singular" and not_done == "1":
            slow_print("Not quite...We still need to change 'have' to 'has' because 'has' must be used with 3rd person singular subjects")
            slow_print("have --> has")
            verb = f"{data["have_form"]} been being {v3}"
            heading(sentence.replace("_", verb))
        elif not_done == "1":
            slow_print(f"Yes! We are done as there is no need to change 'have' to 'has' when the sentence is {person_123} {singular_plural}")
        else:
            slow_print(f"Actually we are done as there is no need to change 'have' to 'has' when the sentence is {person_123} {singular_plural}!")
        data["verb"] = verb
        return data
    #If the sentence is in active tense
    else:
        slow_print(f"Our current sentence is: \n{sentence.replace("_", verb)}")
        slow_print(f"All we need to do to make it into Perfect Continuous Tense is make the verb 'have + been + v1({v1}) + ing'")
        verb = f"have been {v1}ing"
        while True:
            instruction(f"Now our sentence is\n{sentence.replace("_", verb)}")
            not_done = slow_input("Are we done?\n1. yes\n2. no")
            if not_done == "1" or not_done == "2":
                break
            else:
                warn("Make sure you type 1 or 2!")

        if data["be_form"] == "is" and not_done == "2":
            slow_print("Correct! We still need to change 'have' to 'has' because the subject is 3rd person singular!")
            verb = f"{data["have_form"]} been {v1}ing"
            instruction(f"{sentence.replace("_", f"have been {v1}ing")} --> {sentence.replace("_", verb)}")
        elif data["be_form"] == "is" and not_done == "1":
            slow_print("Not quite...We still need to change 'have' to 'has' because the subject is 3rd person singular!")
            verb = f"{data["have_form"]} been {v1}ing"
            instruction(f"{sentence.replace("_", f"have been {v1}ing")} --> {sentence.replace("_", verb)}")
        elif not_done == "1":
            slow_print("Correct! The subject is not 3rd person singular, so there is no need to change the form of 'have'")
            instruction(sentence.replace("_", verb))
        else:
            slow_print("Not quite...We are done because the subject is not 3rd person singular, so there is no need to change the form of 'have'")
            instruction(sentence.replace("_", verb))
        data["verb"] = verb
        return data
