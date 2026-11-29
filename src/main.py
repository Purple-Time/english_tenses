import streamlit as st

from formatting import *
from typewriter import *
from sentence_data import sentence_data
from passive_maker import passive_maker
from perfect_maker import perfect_maker
from continuous_maker import continuous_maker
from perfect_continuous_maker import perfect_continuous_maker
from past_maker import past_maker
from present_maker import present_maker
from future_maker import future_maker


if st.button("Start over"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]

    st.rerun()

st.write("TEST 1: Main.py is running")

st.session_state["_slow_input_index"] = 0

st.write("TEST 2: About to call sentence_data")

data = sentence_data()

st.write("TEST 3: sentence_data finished")
# Gathers all of the variables needed for sentence construction as input by the user
data = passive_maker(data)
# Makes the sentence into a passive sentence

if data["perfect_continuous"] == "perfect":
    data = perfect_maker(data)

elif data["perfect_continuous"] == "continuous":
    data = continuous_maker(data)

elif data["perfect_continuous"] == "perfect continuous":
    data = perfect_continuous_maker(data)



if data["past_present_future"] == "past":
    data = past_maker(data)

elif data["past_present_future"] == "present":
    data = present_maker(data)

elif data["past_present_future"] == "future":
    data = future_maker(data)

slow_print("And we are done! The final sentence is...\n\n\n\n\n\n\n")
heading(data["sentence"].replace("_", data["verb"]))
