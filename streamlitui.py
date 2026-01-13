import streamlit as st
import random

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎯",
    layout="centered"
)

# ---------------- Sounds ----------------
def play_sound(file):
    try:
        st.audio(file)
    except:
        pass

# ---------------- Session State ----------------
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False

# ---------------- UI ----------------
st.markdown(
    "<h1 style='text-align:center;'>🎯 Number Guessing Game</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Guess a number between <b>1 to 100</b></p>",
    unsafe_allow_html=True
)

guess = st.number_input(
    "Enter your number 👇",
    min_value=1,
    max_value=100,
    step=1
)

col1, col2 = st.columns(2)

# ---------------- Guess Button ----------------
with col1:
    if st.button("🎮 Guess"):
        play_sound("click.mp3")
        st.session_state.attempts += 1

        if guess < st.session_state.number:
            play_sound("wrong.mp3")
            st.warning("⬇️ Too Low! Try again.")
        elif guess > st.session_state.number:
            play_sound("wrong.mp3")
            st.warning("⬆️ Too High! Try again.")
        else:
            st.session_state.won = True
            play_sound("win.mp3")
            st.success(f"🎉 yashodip WON! Number was {st.session_state.number}")
            st.info(f"🔥 Attempts: {st.session_state.attempts}")
            st.balloons()

# ---------------- Restart Button ----------------
with col2:
    if st.button("🔄 Restart"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.won = False
        st.experimental_rerun()

# ---------------- Footer ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Made with ❤️ yashodip</p>",
    unsafe_allow_html=True
)
 
 