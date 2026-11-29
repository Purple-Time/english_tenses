import streamlit as st


def heading(title):
    st.header(title)


def instruction(message):
    st.info(message)


def warn(message):
    st.warning(message)
