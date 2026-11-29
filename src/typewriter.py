import streamlit as st


def slow_print(text):
    st.write(text)


def slow_input(text):
    index = st.session_state["_slow_input_index"]
    st.session_state["_slow_input_index"] += 1

    answer_key = f"_slow_answer_{index}"

    # If this question has already been answered, reuse the answer
    if answer_key in st.session_state:
        return st.session_state[answer_key]

    # Otherwise, display a form and wait for submission
    with st.form(key=f"_slow_form_{index}"):
        st.write(text)
        answer = st.text_input("Your answer")
        submitted = st.form_submit_button("Continue")

    if submitted:
        if answer == "!edit":
            answer = "EDIT"

        st.session_state[answer_key] = answer
        return answer

    st.stop()
