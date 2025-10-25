import streamlit as st
from PIL import Image
import time
import os

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(page_title="Ancient Tales", layout="wide")

# -----------------------
# Helper function to load images safely
# -----------------------
def load_image(img_path):
    if os.path.exists(img_path):
        return Image.open(img_path)
    else:
        st.warning(f"⚠️ Image not found: {img_path}")
        return None

# -----------------------
# Session state defaults
# -----------------------
if "page" not in st.session_state:
    st.session_state.page = "menu"
if "character" not in st.session_state:
    st.session_state.character = None
if "score" not in st.session_state:
    st.session_state.score = 0
if "hearts" not in st.session_state:
    st.session_state.hearts = 4
if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

# -----------------------
# MENU PAGE
# -----------------------
if st.session_state.page == "menu":
    bg = load_image("menu_background.png")
    if bg:
        st.image(bg, use_column_width=True)

    st.title("🏝️ Welcome to Ancient Tales")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Enter as Guest"):
            st.session_state.page = "character_select"
    with col2:
        email = st.text_input("Sign In (Email)")
        password = st.text_input("Create Password", type="password")
        if st.button("Sign In"):
            st.session_state.page = "character_select"

# -----------------------
# CHARACTER SELECTION
# -----------------------
elif st.session_state.page == "character_select":
    st.title("🎭 Choose Your Character")

    col1, col2 = st.columns(2)
    with col1:
        nayhan = load_image("nayhan.png")
        if nayhan:
            st.image(nayhan, width=250)
        if st.button("Play as Nayhan"):
            st.session_state.character = "nayhan"
            st.session_state.page = "seacoast"

    with col2:
        dhabia = load_image("dhabia.png")
        if dhabia:
            st.image(dhabia, width=250)
        if st.button("Play as Dhabia"):
            st.session_state.character = "dhabia"
            st.session_state.page = "seacoast"

# -----------------------
# SEA COAST SCENE
# -----------------------
elif st.session_state.page == "seacoast":
    bg = load_image("underwater_background.png")
    if bg:
        st.image(bg, use_column_width=True)

    char_img = load_image(f"{st.session_state.character}.png")
    if char_img:
        st.image(char_img, width=150)

    robot = load_image("robot.png")
    if robot:
        st.image(robot, width=100)

    st.write("🤖 Robot: Welcome to the Seaside Adventure!")
    kids = load_image("kids.png")
    if kids:
        st.image(kids, width=200)
    st.write("You see two kids playing. Ask them about their game.")

    # Quiz with kids
    kid_questions = [
        ("Which game are they playing?", ["Tila", "Qubba", "Salam bil Aqaal", "Khosah Biboosah"], "Tila"),
        ("And the second game?", ["Khosah Biboosah", "Tila", "Mawiyah", "Alghimayah"], "Khosah Biboosah")
    ]

    for i, (q, opts, ans) in enumerate(kid_questions):
        choice = st.radio(q, opts, key=f"kidq{i}")
        if st.button(f"Submit Answer {i+1}", key=f"submit_kid{i}"):
            if choice == ans:
                st.success("✅ Correct! +1 point")
                st.session_state.score += 1
            else:
                st.error(f"❌ Wrong! The correct answer was: {ans}")

    if st.button("Proceed to Ship"):
        st.session_state.page = "ship_intro"

# -----------------------
# SHIP INTRO AND CREW
# -----------------------
elif st.session_state.page == "ship_intro":
    bg = load_image("ship_background.png")
    if bg:
        st.image(bg, use_column_width=True)

    char_img = load_image(f"{st.session_state.character}.png")
    if char_img:
        st.image(char_img, width=150)

    st.write("⛵ Naukhada: Welcome aboard! Let me introduce the crew:")

    crew = [
        ("naukhada.png", "Naukhada - Leader of the ship."),
        ("ghais.png", "Ghais - Main pearl diver, strong and can hold breath for long periods."),
        ("seeb.png", "Seeb - Surface assistant, pulls diver up with rope."),
        ("naham.png", "Naham - Ship entertainer, sings 'Oh Ya Mal' for communication and motivation."),
        ("jallas.png", "Jallas - Pearl inspector, opens oysters with a knife called Sakaria."),
        ("skuni.png", "Skuni - Helmsman, steers the ship per Naukhada's orders."),
        ("cook.png", "Tabakh - Responsible for food."),
        ("radif.png", "Radif - Assists Seeb with light tasks, learning the trade.")
    ]

    for img_name, desc in crew:
        img = load_image(img_name)
        if img:
            st.image(img, width=80)
        st.write(desc)

    st.write("""
    ### 🐚 Diving process:
    1. Diver places a nose clip and holds a rope tied to a weight.  
    2. Descends quickly to the sea bottom.  
    3. Collects oysters and puts them in a basket.  
    4. Seeb pulls the diver up when air runs low.  
    5. This repeats many times a day!
    """)

    if st.button("Start Pearl Game"):
        st.session_state.page = "pearl_game"
        st.session_state.start_time = time.time()
        st.session_state.hearts = 4

# -----------------------------
# PEARL GAME
# -----------------------------
elif st.session_state.page == "pearl_game":
    bg = load_image("underwater_background.png")
    if bg:
        st.image(bg, use_column_width=True)

    char_img = load_image(f"{st.session_state.character}.png")
    if char_img:
        st.image(char_img, width=150)

    elapsed = int(time.time() - st.session_state.start_time)
    remaining = max(0, 120 - elapsed)

    # Hearts
    cols = st.columns(4)
    for i in range(4):
        heart_img = "heart_full.png" if i < st.session_state.hearts else "heart_empty.png"
        heart = load_image(heart_img)
        if heart:
            cols[i].image(heart, width=40)

    st.write(f"⏱️ Time remaining: {remaining} sec | 💯 Score: {st.session_state.score}")

    # Reduce hearts every 30 seconds
    if elapsed // 30 > (4 - st.session_state.hearts):
        st.session_state.hearts -= 1

    # Pearl questions
    pearl_data = [
        ("pearl1.png", "What is the knife used to open oysters called?", ["Sakaria", "Mafak", "Tasa"], "Sakaria"),
        ("pearl2.png", "Large white/pinkish pearl?", ["Danah", "Yaqooti", "Jiwan"], "Danah"),
        ("pearl3.png", "Smaller white shiny pearl?", ["Yaqooti", "Yika", "Mauz"], "Yaqooti"),
        ("pearl4.png", "Yellowish/blueish pearl?", ["Batniyah", "Qimashi", "Rasiyah"], "Qimashi")
    ]

    for i, (pearl_img, q, opts, ans) in enumerate(pearl_data):
        if st.button(f"Pearl {i+1}", key=f"pearl{i}"):
            st.session_state.current_pearl = i

    if "current_pearl" in st.session_state:
        i = st.session_state.current_pearl
        _, question, options, answer = pearl_data[i]
        choice = st.radio(question, options, key=f"q{i}")
        if st.button("Submit Answer", key=f"submit{i}"):
            if choice == answer:
                st.success("✅ Correct! +1 point")
                st.session_state.score += 1
            else:
                st.error(f"❌ Wrong! The correct answer was: {answer}")
            del st.session_state.current_pearl

    # End conditions
    if st.session_state.hearts <= 0:
        st.error("💔 All hearts lost! You failed this level.")
        if st.button("Restart Pearl Game"):
            st.session_state.page = "ship_intro"
            st.session_state.hearts = 4
            st.session_state.start_time = time.time()
    elif elapsed >= 120:
        st.success("🎉 Time's up! Level complete.")
        if st.button("Proceed to Ship Quiz"):
            st.session_state.page = "ship_quiz"

# -----------------------------
# SHIP QUIZ
# -----------------------------
elif st.session_state.page == "ship_quiz":
    bg = load_image("ship_background.png")
    if bg:
        st.image(bg, use_column_width=True)

    char_img = load_image(f"{st.session_state.character}.png")
    if char_img:
        st.image(char_img, width=150)

    ship_questions = [
        ("What is the Naukhada's role?", ["Captain / Chief", "Main diver", "Assistant diver"], "Captain / Chief"),
        ("What is Naham's role?", ["Motivator and singer", "Main diver", "Pearl inspector", "Cook"], "Motivator and singer"),
        ("Who steers the ship?", ["Trainee", "Skuni", "Naham", "Seeb"], "Skuni"),
        ("'Oh Ya Mal' is sung during…", ["Pearl diving trips", "Fishing trips", "Exploration"], "Pearl diving trips"),
        ("Why was 'Oh Ya Mal' sung?", ["For morale and communication", "To scare sharks", "No reason"], "For morale and communication")
    ]

    for i, (q, opts, ans) in enumerate(ship_questions):
        choice = st.radio(q, opts, key=f"sq{i}")
        if st.button(f"Submit {i+1}", key=f"submit_sq{i}"):
            if choice == ans:
                st.success("✅ Correct! +1 point")
                st.session_state.score += 1
            else:
                st.error(f"❌ Wrong! The correct answer was: {ans}")

    if st.button("Finish Adventure"):
        st.session_state.page = "summary"

# -----------------------------
# SUMMARY
# -----------------------------
elif st.session_state.page == "summary":
    st.title("🏆 Adventure Complete!")
    st.write(f"🤖 Robot: Well done, {st.session_state.character.capitalize()}! You completed your first adventure.")
    st.write(f"**Your total score:** {st.session_state.score}")
    if st.button("Play Again"):
        st.session_state.page = "menu"
        st.session_state.score = 0
        st.session_state.hearts = 4
        st.session_state.character = None
