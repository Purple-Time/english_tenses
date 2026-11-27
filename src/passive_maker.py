import re
from formatting import *
from typewriter import *
from singular_plural_123 import singular_plural_123




def passive_maker(data):

    sentence = data["sentence"]
    verb = data["verb"]
    v1 = data["v1"]
    v2 = data["v2"]
    v3 = data["v3"]
    active_passive = data["active_passive"]
    perfect_continuous = data["perfect_continuous"]
    past_present_future = data["past_present_future"]

    heading("Let's put it all together now!")
    slow_print("Our current sentence is:")
    instruction(sentence.replace('_', '________'))
    slow_print(f"and we want to use the verb:\n{v1}\nto make a {past_present_future}, {perfect_continuous}, {active_passive} tense sentence!")
    while True:
        slow_print(f"What is the first thing we should do?\n1. Make it into {past_present_future} tense")
        answer_1 = slow_input(f"2. Make it into {perfect_continuous} tense\n3. Make it into {active_passive} tense\n")
        if answer_1 == "1" or answer_1 == "2" or answer_1 == "3":
            break
        else:
            warn("Please input 1, 2, or 3!")
    if answer_1 == "3":
        instruction("Correct! We should always focus on active/passive first!")
    else:
        instruction("Not quite...We should always focus on active/passive first!")

    slow_print(f"Now let's make the sentence into {active_passive} tense")

    # already active
    if active_passive == "active":
        heading("Good news! We started in active tense, so there is nothing to do!")
        slow_print("However, it will come in handy to know what person the subject is in!")
        while True:
            slow_print(f"What is the subject?\nSentence: {sentence.replace('_', '________')}")
            instruction("Add any adjectives to the subject\nExample: the big brown bear")
            subject = slow_input("").lower()
            if subject in sentence:
                break
            else:
                warn("Make sure the spelling matches the subject in your sentence!")
        slow_print(f"Is the subject({subject}):")
        data = singular_plural_123(subject, data)
        data["verb"] = v1
        return data

    # change to passive
    else:
        heading("The first step is to find the subject and object of the sentence!")
        while True:
            slow_print(f"What is the subject?\nSentence: {sentence.replace('_', '________')}")
            instruction("Add any adjectives to the subject\nExample: the big brown bear")
            subject = slow_input("").lower()
            if subject in sentence:
                break
            else:
                warn("Make sure the spelling matches the subject in your sentence!")
        while True:
            slow_print(f"What is the object?\nSentence: {sentence.replace('_', '________')}")
            instruction("Add any adjectives to the object\nExample: the big brown bear")
            object = slow_input("").lower()
            if object in sentence:
                break
            else:
                warn("Make sure the spelling matches the object in your sentence!")
        heading("Now let's make the object the new subject!")
        object_temp = object

        if object.lower() == "me":
            object_temp = "i"

        if object.lower() == "him":
            object_temp = "he"

        if object.lower() == "her":
            object_temp = "she"

        if object.lower() == "us":
            object_temp = "we"

        if object.lower() == "them":
            object_temp = "they"

        subject_temp = subject

        if subject.lower() == "i":
            subject_temp = "me"

        if subject.lower() == "he":
            subject_temp = "him"

        if subject.lower() == "she":
            subject_temp = "her"

        if subject.lower() == "we":
            subject_temp = "us"

        if subject.lower() == "they":
            subject_temp = "them"

        s1 = re.sub(
            rf"\b{re.escape(subject)}\b",
            "~",
            sentence,
            flags=re.IGNORECASE
        )

        s2 = re.sub(
            rf"\b{re.escape(object)}\b",
            "%",
            s1,
            flags=re.IGNORECASE
        )

        s3 = s2.replace("~", object_temp)
        instruction(s3.replace("%", ""))
        slow_print("And then we add the subject to the end of the sentence using by + subject")
        sentence = s3.replace("%", f"by {subject_temp}")
        instruction(sentence)
        slow_print("The last thing we do is add the verb!")
        slow_print("When making a sentence into passive tense we always add be + v3 so...")
        verb = f"be {v3}"
        sentence_preview = sentence.replace("_", verb)
        while True:
            slow_print("Now the sentence looks like this: ")
            instruction(sentence_preview)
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

        slow_print(f"Is the subject({object_temp}) in the sentence({sentence_preview}) in: ")

        data = singular_plural_123(object_temp, data)

        person_123 = data["person_123"]
        singular_plural = data["singular_plural"]


        verb = re.sub(
            r"\bbe\b",
            data["be_form"],
            verb,
            flags=re.IGNORECASE
        )

        final_passive_sentence = sentence.replace("_", verb)
        slow_print(f"Because {object_temp} is {person_123} {singular_plural} our sentence becomes: ")
        instruction(final_passive_sentence)
        data["verb"] = verb
        data["sentence"] = sentence
        return data
