import time
import streamlit as st
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"], .stApp, button, input, textarea, [data-testid="stDialog"] {
        font-family: 'IBM Plex Sans Thai', sans-serif !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"], .stApp, button, input, textarea, [data-testid="stDialog"] {
        font-family: 'IBM Plex Sans Thai', sans-serif !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⏱️ เกมเติมศัพท์จับเวลา")

for i in range(1, 11):
    key = f"ans{i}_val"
    if key not in st.session_state:
        st.session_state[key] = ""


def reset_game():
    for i in range(1, 11):
        st.session_state[f"ans{i}_val"] = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False


@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    st.balloons()
    correct_answers = [
        "apple",
        "fish",
        "banana",
        "orange",
        "mango",
        "lemon",
        "pencil",
        "key",
        "car",
        "gift",
    ]
    score = 0

    for i, (user_ans, correct) in enumerate(zip(answers, correct_answers), start=1):
        u_ans = user_ans.strip().lower()
        if u_ans == correct:
            st.success(f"✅ ข้อ {i}: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ {i}: ยังไม่ถูกต้อง (คุณตอบ '{u_ans}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} / 10 คะแนน")

    if score == 10:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(60 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

questions = [
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    "ข้อ 2: Cats love to eat `f _ s h`. 🐟",
    "ข้อ 3: Monkeys love to eat yellow `b _ n _ n _`. 🍌",
    "ข้อ 4: This round fruit is full of vitamin C: `o _ _ n g e`. 🍊",
    "ข้อ 5: A sweet tropical fruit in Thailand: `m _ n _ o`. 🥭",
    "ข้อ 6: A sour yellow fruit: `l _ m _ n`. 🍋",
    "ข้อ 7: You use a `p _ n _ i l` to write and erase. ✏️",
    "ข้อ 8: You need a `k _ _` to unlock the door. 🔑",
    "ข้อ 9: My dad drives a red `c _ _` to work. 🚗",
    "ข้อ 10: I got a birthday `g _ _ t` box today. 🎁",
]

user_answers = []
for i, q in enumerate(questions, start=1):
    val = st.text_input(q, value=st.session_state[f"ans{i}_val"])
    st.session_state[f"ans{i}_val"] = val
    user_answers.append(val)

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

if st.session_state.get("is_ended", False):
    show_result_dialog(user_answers)

st.divider()
st.write("นางสาวธัญพิมล แสนใจพรม เลขที่ 14 ม.4/5")
