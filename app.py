
import streamlit as st
import time

st.set_page_config(
    page_title="ChronoX | Секундомер",
    page_icon="⏱️",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Inter:wght@400;500;600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at 50% 0%, #17365b 0%, #111827 48%, #080e19 100%);
    color: #F3F4F6;
    font-family: 'Inter', sans-serif;
}

header, footer, #MainMenu {visibility: hidden;}

.block-container {
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.brand {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 7px;
    color: #60A5FA;
    text-shadow: 0 0 25px #2563eb88;
}

.subtitle {
    text-align: center;
    color: #8293aa;
    letter-spacing: 3px;
    font-size: 11px;
    margin-top: 8px;
}

.status {
    text-align: center;
    margin: 35px auto 10px;
    color: #60A5FA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.clock {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(48px, 12vw, 78px);
    font-weight: 700;
    letter-spacing: 2px;
    color: #F8FAFC;
    padding: 28px 0;
    text-shadow: 0 0 35px #60A5FA44;
    font-variant-numeric: tabular-nums;
}

.clock-label {
    text-align: center;
    color: #64748b;
    font-size: 11px;
    letter-spacing: 2px;
    margin-top: -22px;
    margin-bottom: 28px;
}

div.stButton > button {
    border-radius: 14px;
    height: 52px;
    font-weight: 700;
    letter-spacing: 1px;
    border: 1px solid #334155;
    background: #1e293b;
    color: #e2e8f0;
}

div.stButton > button:hover {
    border-color: #60A5FA;
    color: white;
    background: #263b56;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #2563eb, #38bdf8);
    border: none;
    color: white;
    box-shadow: 0 5px 25px #2563eb55;
}

.panel {
    background: linear-gradient(145deg, #1e293b, #172235);
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 18px 12px;
    margin: 10px 0;
    text-align: center;
}

.stat-title {
    color: #8293aa;
    font-size: 11px;
    letter-spacing: 1px;
}

.stat-value {
    color: #f8fafc;
    font-family: 'Orbitron', sans-serif;
    font-size: 21px;
    margin-top: 9px;
}

.section-title {
    color: #dbeafe;
    font-size: 17px;
    font-weight: 700;
    margin: 30px 0 15px;
}

.lap-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 14px 17px;
    margin: 8px 0;
}

.lap-name {
    color: #94a3b8;
    font-size: 13px;
}

.lap-time {
    color: #f1f5f9;
    font-family: 'Orbitron', sans-serif;
    font-size: 15px;
}

.footer {
    text-align: center;
    color: #475569;
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: 45px;
}
</style>
""", unsafe_allow_html=True)


# СОСТОЯНИЕ СЕКУНДОМЕРА
defaults = {
    "running": False,
    "elapsed": 0.0,
    "started_at": 0.0,
    "laps": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def format_time(seconds):
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    hundredths = int((seconds % 1) * 100)
    return f"{minutes:02}:{secs:02}.{hundredths:02}"


# ЗАГОЛОВОК
st.markdown(
    '<div class="brand">CHRONOX</div>'
    '<div class="subtitle">ТОЧНОСТЬ В КАЖДОЙ СЕКУНДЕ</div>',
    unsafe_allow_html=True
)


@st.fragment(run_every=0.05)
def stopwatch():

    elapsed = st.session_state.elapsed

    if st.session_state.running:
        elapsed += time.perf_counter() - st.session_state.started_at
        status = "● СЕКУНДОМЕР РАБОТАЕТ"
    else:
        status = "● СЕКУНДОМЕР ОСТАНОВЛЕН"

    st.markdown(
        f'<div class="status">{status}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="clock">{format_time(elapsed)}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="clock-label">МИНУТЫ : СЕКУНДЫ . СОТЫЕ</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        if st.button(
            "⚑ КРУГ",
            use_container_width=True,
            disabled=not st.session_state.running
        ):
            previous = (
                st.session_state.laps[-1]["total"]
                if st.session_state.laps else 0
            )

            st.session_state.laps.append({
                "total": elapsed,
                "lap": elapsed - previous
            })

    with b:
        if not st.session_state.running:
            if st.button(
                "▶ СТАРТ",
                type="primary",
                use_container_width=True
            ):
                st.session_state.started_at = time.perf_counter()
                st.session_state.running = True
                st.rerun(scope="fragment")
        else:
            if st.button(
                "Ⅱ ПАУЗА",
                type="primary",
                use_container_width=True
            ):
                st.session_state.elapsed = elapsed
                st.session_state.running = False
                st.rerun(scope="fragment")

    with c:
        if st.button(
            "↻ СБРОС",
            use_container_width=True,
            disabled=st.session_state.running
        ):
            st.session_state.elapsed = 0.0
            st.session_state.laps = []
            st.rerun(scope="fragment")

    # СТАТИСТИКА
    laps = st.session_state.laps

    best = min(
        (lap["lap"] for lap in laps),
        default=0
    )

    st.markdown(
        '<div class="section-title">СТАТИСТИКА</div>',
        unsafe_allow_html=True
    )

    s1, s2, s3 = st.columns(3)

    with s1:
        st.markdown(
            f'<div class="panel"><div class="stat-title">'
            f'ВСЕГО КРУГОВ</div><div class="stat-value">'
            f'{len(laps)}</div></div>',
            unsafe_allow_html=True
        )

    with s2:
        st.markdown(
            f'<div class="panel"><div class="stat-title">'
            f'ЛУЧШИЙ КРУГ</div><div class="stat-value">'
            f'{format_time(best)}</div></div>',
            unsafe_allow_html=True
        )

    with s3:
        last = laps[-1]["lap"] if laps else 0

        st.markdown(
            f'<div class="panel"><div class="stat-title">'
            f'ПОСЛЕДНИЙ КРУГ</div><div class="stat-value">'
            f'{format_time(last)}</div></div>',
            unsafe_allow_html=True
        )

    # ИСТОРИЯ КРУГОВ
    st.markdown(
        '<div class="section-title">ИСТОРИЯ КРУГОВ</div>',
        unsafe_allow_html=True
    )

    if not laps:
        st.info("Здесь будут отображаться результаты твоих кругов.")

    else:
        for index in range(len(laps) - 1, -1, -1):
            lap = laps[index]

            is_best = lap["lap"] == best
            badge = " ★ ЛУЧШИЙ" if is_best else ""

            st.markdown(
                f'<div class="lap-row">'
                f'<span class="lap-name">'
                f'КРУГ {index + 1}{badge}</span>'
                f'<span class="lap-time">'
                f'{format_time(lap["lap"])}</span>'
                f'</div>',
                unsafe_allow_html=True
            )


stopwatch()

st.markdown(
    '<div class="footer">CHRONOX • СОЗДАНО С ПОМОЩЬЮ PYTHON</div>',
    unsafe_allow_html=True
)
