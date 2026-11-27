from sentence_data import sentence_data
from passive_maker import passive_maker
from perfect_maker import perfect_maker
from continuous_maker import continuous_maker
from perfect_continuous_maker import perfect_continuous_maker


testing = False

if testing:
    sentence = {"The dog _ the cat": "_"}
    verb = "chase"
    v1 = "chase"
    v2 = "chased"
    v3 = "chased"
    a = "passive"
    p_c = "Perfect"
    ppf = "present"

else:

    data = sentence_data()
    # Gathers all of the variables needed for sentence construction as input by the user
    data = passive_maker(data)
    # Makes the sentence into a passive sentence
    #
    print(data)
    if data["perfect_continuous"] == "perfect":
        data = perfect_maker(data)

    elif data["perfect_continuous"] == "continuous":
        data = continuous_maker(data)

    elif data["perfect_continuous"] == "perfect continuous":
        data = perfect_continuous_maker(data)

    print(data)
