import streamlit as st

# -------------------------
# JEOPARDY - Improved UI
# -------------------------
# Save this file as app.py and run with:
#   streamlit run app.py
#
# I've kept all app logic the same but improved the styling:
# - cleaner background gradient
# - nicer category headers with rounded corners and shadow
# - improved point buttons (rounded, shadow, centered)
# - nicer scoreboard cards with contrast and spacing
# - overall spacing and typography improvements
#
# I avoided advanced JS or external libraries so the code stays simple
# and compatible with regular Streamlit usage.
# -------------------------

# Initialize game state
if 'num_teams' not in st.session_state:
    st.session_state.num_teams = None
if 'team_names' not in st.session_state:
    st.session_state.team_names = []
if 'team_scores' not in st.session_state:
    st.session_state.team_scores = {}
if 'answered' not in st.session_state:
    st.session_state.answered = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'show_answer' not in st.session_state:
    st.session_state.show_answer = False
if 'setup_step' not in st.session_state:
    st.session_state.setup_step = 1

# Categories and questions (kept your 25 Q&A)
categories = ["General Knowledge 1", "General Knowledge 2", "Science", "Geography", "History"]

questions = [
    # Row 1 - 100 points
    {"points": 100, "category": 0, "question": "What is the largest planet in our solar system?", "answer": "Jupiter."},
    {"points": 100, "category": 1, "question": "What animal is the largest mammal on Earth?", "answer": "The blue whale."},
    {"points": 100, "category": 2, "question": "What country is famous for the Great Wall?", "answer": "China."},
    {"points": 100, "category": 3, "question": "What fruit is known for keeping doctors away if eaten every day?", "answer": "An apple."},
    {"points": 100, "category": 4, "question": "What color is formed when you mix blue and yellow?", "answer": "Green."},
    # Row 2 - 200 points
    {"points": 200, "category": 0, "question": "What city is the capital of France?", "answer": "Paris."},
    {"points": 200, "category": 1, "question": "What type of animal is known for carrying its baby in a pouch?", "answer": "A kangaroo."},
    {"points": 200, "category": 2, "question": "What natural satellite orbits Earth?", "answer": "The Moon."},
    {"points": 200, "category": 3, "question": "What gas do humans need to breathe to stay alive?", "answer": "Oxygen."},
    {"points": 200, "category": 4, "question": "What famous scientist improved the light bulb and invented the phonograph?", "answer": "Thomas Edison."},
    # Row 3 - 300 points
    {"points": 300, "category": 0, "question": "What desert is the largest hot desert in the world?", "answer": "The Sahara Desert."},
    {"points": 300, "category": 1, "question": "What country is the origin of sushi?", "answer": "Japan."},
    {"points": 300, "category": 2, "question": "What is the hardest natural substance on Earth?", "answer": "Diamond."},
    {"points": 300, "category": 3, "question": "What continent is home to the Amazon rainforest?", "answer": "South America."},
    {"points": 300, "category": 4, "question": "What organ in the human body pumps blood?", "answer": "The heart."},
    # Row 4 - 400 points
    {"points": 400, "category": 0, "question": "What is the longest mountain range in the world?", "answer": "The Andes Mountains."},
    {"points": 400, "category": 1, "question": "What scientist proposed the idea of natural selection?", "answer": "Charles Darwin."},
    {"points": 400, "category": 2, "question": "What country is known as the 'Land Down Under'?", "answer": "Australia."},
    {"points": 400, "category": 3, "question": "What is the largest internal organ in the human body?", "answer": "The liver."},
    {"points": 400, "category": 4, "question": "What famous structure in Paris was completed in 1889 for the World's Fair?", "answer": "The Eiffel Tower."},
    # Row 5 - 500 points
    {"points": 500, "category": 0, "question": "What ancient civilization built Machu Picchu?", "answer": "The Inca civilization."},
    {"points": 500, "category": 1, "question": "What galaxy is Earth located in?", "answer": "The Milky Way."},
    {"points": 500, "category": 2, "question": "What metal was once known as 'fool's gold'?", "answer": "Pyrite."},
    {"points": 500, "category": 3, "question": "What sea creature has three hearts and blue blood?", "answer": "The octopus."},
    {"points": 500, "category": 4, "question": "What is the longest-running animated TV show in history?", "answer": "The Simpsons."},
]

# Improved CSS (simple and compatible)
st.markdown("""
<style>
/* Import a clean font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

:root{
  --bg-start: #0f1724;
  --bg-end: #071033;
  --card: #0b1220cc;
  --accent: #4f2cff;
  --accent-2: #2f7bff;
  --panel: rgba(255,255,255,0.04);
  --glass: rgba(255,255,255,0.02);
  --text-light: #e8f0ff;
  --muted: #bfc9df;
}

/* Overall app background */
.stApp {
  background: linear-gradient(180deg, var(--bg-start) 0%, var(--bg-end) 100%);
  font-family: 'Inter', sans-serif;
  color: var(--text-light);
  padding: 18px 28px;
}

/* Page title */
h1, h2, h3 {
  color: var(--text-light);
}

/* Header bar */
.top-bar {
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  margin-bottom: 18px;
}
.header-title {
  padding: 14px 18px;
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  border-radius: 10px;
  box-shadow: 0 6px 18px rgba(47,123,255,0.12);
  font-weight:700;
  font-size:20px;
  color:white;
}

/* Score cards */
.score-card {
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
  border-radius: 10px;
  padding: 10px;
  text-align:center;
  box-shadow: 0 6px 20px rgba(0,0,0,0.6);
  border: 1px solid rgba(255,255,255,0.03);
}
.score-team {
  font-weight:600;
  color: var(--muted);
}
.score-value {
  font-size:28px;
  font-weight:700;
  color: white;
}

/* Category headers */
.category-header {
  background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
  border-radius: 10px;
  padding: 18px;
  text-align:center;
  font-weight:700;
  color: white;
  box-shadow: 0 6px 18px rgba(0,0,0,0.6);
  border: 1px solid rgba(255,255,255,0.04);
  min-height:70px;
  display:flex;
  align-items:center;
  justify-content:center;
}

/* Board container */
.board-row {
  margin-top: 12px;
  margin-bottom: 12px;
}

/* Point buttons (use streamlit buttons but style globally) */
.stButton>button {
  width: 100%;
  min-height: 74px;
  border-radius: 12px;
  background: linear-gradient(180deg, #2e1bff 0%, #3b2bff 100%);
  color: white;
  font-size: 20px;
  font-weight:700;
  border: none;
  box-shadow: 0 6px 18px rgba(79,44,255,0.18);
  transition: transform 0.08s ease, box-shadow 0.08s ease;
}
.stButton>button:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(79,44,255,0.22);
}

/* Disabled / answered cells */
.stButton>button[disabled], .stButton>button:disabled {
  background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
  color: rgba(255,255,255,0.35);
  box-shadow: none;
  border: 1px solid rgba(255,255,255,0.02);
}

/* Question screen */
.question-screen {
  padding: 30px;
  text-align:center;
  border-radius: 12px;
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
  box-shadow: 0 12px 30px rgba(2,6,23,0.6);
}

/* Answer highlight */
.answer {
  color: #00d66a;
  font-weight:700;
  margin-top: 18px;
  margin-bottom: 18px;
}

/* Back to board button small */
.back-btn .stButton>button {
  min-height:48px;
  font-size:16px;
  border-radius:10px;
}

/* Small tweaks for inputs */
[data-testid="stNumberInput"] input, [data-testid="stTextInput"] input {
  border-radius: 8px;
  height: 44px;
  padding: 8px 12px;
}
</style>
""", unsafe_allow_html=True)

# Top area: Title + Scores (when game started)
st.markdown("<div class='top-bar'>", unsafe_allow_html=True)
st.markdown("<div class='header-title'>🎮 JEOPARDY - Friendly Edition</div>", unsafe_allow_html=True)

# If no teams yet, show small placeholder for scores
if st.session_state.num_teams is None or len(st.session_state.team_scores) == 0:
    placeholder_cols = st.columns(2)
    with placeholder_cols[0]:
        st.markdown("<div class='score-card'><div class='score-team'>Teams</div><div class='score-value'>—</div></div>", unsafe_allow_html=True)
    with placeholder_cols[1]:
        st.markdown("<div class='score-card'><div class='score-team'>Status</div><div class='score-value'>Setup</div></div>", unsafe_allow_html=True)
else:
    score_cols = st.columns(max(3, st.session_state.num_teams))
    for i, (team, score) in enumerate(st.session_state.team_scores.items()):
        with score_cols[i]:
            st.markdown(f"<div class='score-card'><div class='score-team'>{team}</div><div class='score-value'>${score}</div></div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

# Team setup screen
if st.session_state.num_teams is None or len(st.session_state.team_scores) == 0:
    st.markdown("<div class='question-screen'>", unsafe_allow_html=True)
    st.markdown("<h2 style='margin-bottom:6px;'>Set up teams</h2>", unsafe_allow_html=True)

    if st.session_state.setup_step == 1:
        st.markdown("<p style='color:var(--muted)'>Choose how many teams will play.</p>", unsafe_allow_html=True)
        num = st.number_input("Number of teams (2-8):", min_value=2, max_value=8, value=2, key="num_teams_input")
        st.write("")
        if st.button("Next: Enter Team Names", type="primary", use_container_width=True, key="next_btn"):
            st.session_state.num_teams = num
            st.session_state.setup_step = 2
            st.rerun()

    elif st.session_state.setup_step == 2:
        st.markdown("<p style='color:var(--muted)'>Enter team names (you can leave defaults).</p>", unsafe_allow_html=True)
        team_names = []
        for i in range(st.session_state.num_teams):
            name = st.text_input(f"Team {i+1} name:", value=f"Team {i+1}", key=f"team_name_{i}")
            team_names.append(name)
        st.write("")
        if st.button("Start Game", type="primary", use_container_width=True, key="start_game_btn"):
            st.session_state.team_names = team_names
            st.session_state.team_scores = {name: 0 for name in team_names}
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# Main game
else:
    st.title("")  # keep spacing under top-bar

    # If no question is selected, show the board
    if st.session_state.current_question is None:
        # Categories row
        cols = st.columns(5)
        for i, cat in enumerate(categories):
            with cols[i]:
                st.markdown(f"<div class='category-header'>{cat}</div>", unsafe_allow_html=True)

        # Show question board (5 rows x 5 columns)
        for point_value in [100, 200, 300, 400, 500]:
            st.markdown("<div class='board-row'>", unsafe_allow_html=True)
            cols = st.columns(5)
            for cat_idx in range(5):
                with cols[cat_idx]:
                    # Find question for this cell
                    q_idx = None
                    for idx, q in enumerate(questions):
                        if q['points'] == point_value and q['category'] == cat_idx:
                            q_idx = idx
                            break

                    if q_idx is not None and q_idx not in st.session_state.answered:
                        if st.button(f"${point_value}", key=f"btn_{q_idx}"):
                            st.session_state.current_question = q_idx
                            st.session_state.show_answer = False
                            st.rerun()
                    else:
                        # show a disabled button so the cell looks done
                        st.button("✓", key=f"done_{point_value}_{cat_idx}", disabled=True)
            st.markdown("</div>", unsafe_allow_html=True)

    # If a question is selected, show it full screen
    else:
        q_idx = st.session_state.current_question
        q = questions[q_idx]

        st.markdown("<div class='question-screen'>", unsafe_allow_html=True)
        st.markdown(f"<h1 style='font-size:52px; margin:6px 0;'>${q['points']}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='font-size:22px; color:var(--muted); margin-top:6px;'>{q['question']}</h3>", unsafe_allow_html=True)

        # Show answer button
        if not st.session_state.show_answer:
            if st.button("Show Answer", type="primary", use_container_width=True):
                st.session_state.show_answer = True
                st.rerun()

        # If answer is shown, display it and team buttons
        if st.session_state.show_answer:
            st.markdown(f"<div class='answer'>✅ Answer: {q['answer']}</div>", unsafe_allow_html=True)
            st.markdown("---")
            st.markdown("<h4 style='text-align:center; color:var(--muted)'>Which team got it correct?</h4>", unsafe_allow_html=True)

            # Create buttons for each team to award points
            cols = st.columns(st.session_state.num_teams + 1)
            team_list = list(st.session_state.team_scores.keys())
            for i, team in enumerate(team_list):
                with cols[i]:
                    if st.button(f"✅ {team}", key=f"correct_{i}_{q_idx}", use_container_width=True):
                        st.session_state.team_scores[team] += q['points']
                        st.session_state.answered.append(q_idx)
                        st.session_state.current_question = None
                        st.session_state.show_answer = False
                        st.rerun()

            with cols[st.session_state.num_teams]:
                if st.button("❌ No one", key=f"no_one_{q_idx}", use_container_width=True):
                    st.session_state.answered.append(q_idx)
                    st.session_state.current_question = None
                    st.session_state.show_answer = False
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='back-btn'>", unsafe_allow_html=True)
        if st.button("Back to Board"):
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    # Game over
    if len(st.session_state.answered) == 25:
        st.markdown("---")
        st.success("🎉 Game Complete!")

        # Show final scores
        for team, score in st.session_state.team_scores.items():
            st.write(f"**{team}: ${score}**")

        # Find winner (handle tie by choosing first max)
        winner = max(st.session_state.team_scores, key=st.session_state.team_scores.get)
        st.balloons()
        st.write(f"### 🏆 Winner: {winner}!")

        if st.button("Play Again"):
            st.session_state.num_teams = None
            st.session_state.team_names = []
            st.session_state.team_scores = {}
            st.session_state.answered = []
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.session_state.setup_step = 1
            st.rerun()