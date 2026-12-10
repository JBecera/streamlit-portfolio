"""
Autobiography & Portfolio — CSIT 349 Applied AI
Run:  streamlit run app.py
Author: Jian Brenz Becera
"""
import datetime as dt
import os

import numpy as np
import pandas as pd
import streamlit as st


st.set_page_config(page_title="Jian Brenz Becera | Portfolio", page_icon="🛡️", layout="wide")


PROFILE = {
    "name": "Jian Brenz Becera",
    "section": "CSIT 349 – G01",          
    "program": "BS Information Technology, 4th Year",
    "school": "Cebu Institute of Technology – University",
    "location": "Cebu City, Philippines",
    "email": "jianbrenz.becera@cit.edu",
    "github": "https://github.com/JBecera",
    "linkedin": "https://linkedin.com/in/becerajian",
    "tagline": "Building a career in cybersecurity, one CTF at a time.",
}

MILESTONES = [  
    ("2004", "👶", "Born and raised in Cebu City."),
    ("2022", "🏫", "Graduated STEM in Senior High School with honors."),
    ("2022", "🚀", "Entered BS Information Technology at CIT-U."),
    ("2024", "🔐", "Got hooked on cybersecurity and played my first CTF."),
    ("2026", "🧳", "Built our ServiceNow capstone: the Travel Document Checklist."),
    ("2027", "🎓", "Graduating, and aiming for a role in cybersecurity."),
]

SKILLS = pd.DataFrame({  
    "Skill": ["Linux", "Networking", "Python", "Wireshark", "Web Security", "SQL", "ServiceNow", "Git"],
    "Category": ["Systems", "Networking", "Programming", "Security", "Security", "Data", "Platform", "Tools"],
    "Proficiency": [75, 70, 72, 65, 60, 70, 68, 70],
    "Years": [2, 3, 3, 1, 1, 3, 1, 3],
})

PROJECTS = [
    {
        "title": "Intelligent Travel Document Checklist",
        "emoji": "🧳",
        "role": "Presentation lead",  
        "tools": ["ServiceNow", "Flow Designer", "JavaScript"],
        "category": "Platform",
        "year": 2026,
        "desc": "A ServiceNow app that generates a personalized list of travel documents based on destination, purpose, and citizenship.",
        "outcome": "Delivered as our CSIT342 group capstone.",
        "link": "https://github.com/JBecera",  
    },
    {   
        "title": "Home Network Security Lab",
        "emoji": "🖧",
        "role": "Solo",
        "tools": ["VirtualBox", "Kali Linux", "Wireshark", "Nmap"],
        "category": "Security",
        "year": 2025,
        "desc": "A virtual lab of attacker and target machines for practicing scanning and traffic analysis.",
        "outcome": "Set up 3 VMs (Kali, Ubuntu, Metasploitable) and documented 5 practice attacks and defenses.",
        "link": "https://github.com/JBecera",
    },
    {   
        "title": "CTF Write-ups",
        "emoji": "🚩",
        "role": "Player / writer",
        "tools": ["Python", "Burp Suite", "Linux"],
        "category": "Security",
        "year": 2025,
        "desc": "Notes and solutions from capture-the-flag challenges I've completed.",
        "outcome": "Completed 15 rooms on TryHackMe and published write-ups for each on GitHub.",
        "link": "https://github.com/JBecera",
    },
    {
        "title": "This Portfolio Site",
        "emoji": "🌐",
        "role": "Solo developer",
        "tools": ["Python", "Streamlit", "pandas"],
        "category": "Web",
        "year": 2026,
        "desc": "The site you're on: an autobiography and portfolio built for CSIT 349 Applied AI.",
        "outcome": "Deployed on Streamlit Community Cloud.",
        "link": "https://github.com/JBecera",
    },
]

# ─────────────────────────── STYLE ─────────────────────────────────
st.markdown(
    """
    <style>
    .hero {background: linear-gradient(120deg,#0f172a 0%,#0e7490 100%);
           padding: 2rem 2.2rem; border-radius: 18px; color: white; margin-bottom: 1rem;}
    .hero h1 {color: white; margin: 0; font-size: 2.6rem;}
    .hero p  {color: #cbd5e1; margin: .3rem 0 0 0; font-size: 1.1rem;}
    .tag {display:inline-block; background:#cffafe; color:#155e75; padding:2px 10px;
          border-radius:999px; font-size:.8rem; margin:2px 4px 2px 0;}
    .milestone {border-left: 3px solid #0e7490; padding: .2rem 0 .6rem 1rem; margin-left:.4rem;}
    .milestone b {color:#0e7490;}
    footer {visibility:hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────── SESSION STATE ─────────────────────────
st.session_state.setdefault("likes", {p["title"]: 0 for p in PROJECTS})
st.session_state.setdefault("messages", [])
st.session_state.setdefault("visits", 0)
st.session_state.visits += 1

# ─────────────────────────── SIDEBAR ───────────────────────────────
with st.sidebar:
    img = os.path.join(os.path.dirname(__file__), "profile.png")
    if os.path.exists(img):
        st.image(img, use_container_width=True)
    st.markdown(f"### {PROFILE['name']}")
    st.caption(f"{PROFILE['program']}  \n{PROFILE['section']}")
    st.divider()
    page = st.radio("Navigate", ["🏠 Home", "📖 Autobiography", "🛠️ Skills", "📁 Portfolio", "✉️ Contact"])
    st.divider()
    dark_cards = st.toggle("Show fun facts", value=True)
    st.markdown(f"[GitHub]({PROFILE['github']}) · [LinkedIn]({PROFILE['linkedin']})")
    st.caption(f"Session page views: {st.session_state.visits}")

# ─────────────────────────── HERO (always visible) ─────────────────
st.markdown(
    f"""<div class="hero"><h1>Hi, I'm {PROFILE['name']} 👋</h1>
    <p>{PROFILE['tagline']}</p>
    <p style="opacity:.8;font-size:.9rem">{PROFILE['program']} · {PROFILE['section']} · {PROFILE['location']}</p></div>""",
    unsafe_allow_html=True,
)

# ═════════════════════════ HOME ════════════════════════════════════
if page == "🏠 Home":
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Projects", len(PROJECTS))
    m2.metric("Year level", "4th")
    m3.metric("Skills tracked", len(SKILLS))
    m4.metric("CTFs played", 11)  

    left, right = st.columns([3, 2], gap="large")
    with left:
        st.header("About me")
        st.write(
            f"I'm a fourth-year Information Technology student at **{PROFILE['school']}**. "
            "I'm most interested in cybersecurity: how systems get attacked and how to defend them. "
            "I practice through CTFs and home labs, and I'm building my skills in Linux, networking and Python."  
        )
        st.info("🎯 **Current goal:** start a career in cybersecurity after graduating in 2027.")
        if dark_cards:
            with st.expander("🎲 Fun facts about me", expanded=True):
                st.markdown("- I've been hooked on solving puzzles since I was a kid 🧩\n- Favorite food: lechon 🐷\n- I read about cybersecurity breaches the way others read news 📰")
    with right:
        st.subheader("Quick snapshot")
        st.dataframe(
            pd.DataFrame({"": ["Program", "School", "Location", "Section"],
                          "Info": [PROFILE["program"], PROFILE["school"], PROFILE["location"], PROFILE["section"]]}),
            hide_index=True, use_container_width=True,
        )
        if st.button("🎉 Say hi!", use_container_width=True):
            st.balloons()
            st.success("Thanks for dropping by!")

# ═════════════════════════ AUTOBIOGRAPHY ═══════════════════════════
elif page == "📖 Autobiography":
    st.header("My story")
    t1, t2, t3, t4 = st.tabs(["🌱 Background", "🎓 Education", "🎮 Interests", "🗓️ Milestones"])
    with t1:
        st.write(
            "I got my first computer when I was 12, and I spent most of my time playing games "
            "and figuring out how things worked. That curiosity led me to BS Information Technology at CIT-U."
        )
    with t2:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**College** — BS Information Technology (2022 – present)  \n" + PROFILE["school"])
            st.progress(0.9, text="Degree progress: 4th year, graduating 2027")
        with c2:
            st.markdown("**Senior High** — STEM (2020 – 2022)")
            st.markdown("**Favorite courses:** Networking, Information Assurance & Security, Applied AI  ")
    with t3:
        interests = st.multiselect(
            "Pick topics to see what I like about them:",
            ["Cybersecurity", "CTFs", "Gaming", "Music"],
            default=["Cybersecurity", "CTFs"],
        )
        notes = {  

            "Cybersecurity": "I like figuring out how systems break and how to protect them.",
            "CTFs": "Capture-the-flag challenges are my favorite way to practice.",
            "Gaming": "I unwind with games on Steam, and strategy games keep my problem-solving sharp.",
            "Music": "Satisfying piano music is my go-to while coding or studying.",
        }
        for i in interests:
            st.markdown(f"- **{i}:** {notes[i]}")
    with t4:
        for year, icon, text in MILESTONES:
            st.markdown(f'<div class="milestone"><b>{year}</b> {icon} {text}</div>', unsafe_allow_html=True)

# ═════════════════════════ SKILLS ══════════════════════════════════
elif page == "🛠️ Skills":
    st.header("Skills")
    st.write("I'm building a cybersecurity toolkit: **Linux**, **networking** and **Python** are my base, "
             "and I'm growing in traffic analysis with Wireshark and web security.")
    cats = st.multiselect("Filter by category", sorted(SKILLS.Category.unique()), default=sorted(SKILLS.Category.unique()))
    min_p = st.slider("Minimum proficiency (%)", 0, 100, 50, step=5)
    view = SKILLS[SKILLS.Category.isin(cats) & (SKILLS.Proficiency >= min_p)]

    c1, c2 = st.columns([3, 2], gap="large")
    with c1:
        st.subheader("Proficiency")
        st.bar_chart(view.set_index("Skill")["Proficiency"], color="#0e7490", horizontal=True)
    with c2:
        st.subheader("Skill table")
        st.dataframe(
            view, hide_index=True, use_container_width=True,
            column_config={"Proficiency": st.column_config.ProgressColumn("Proficiency", min_value=0, max_value=100, format="%d%%")},
        )
    st.subheader("Hours practiced per month (2026, estimated)")
    months = pd.date_range("2026-01-01", periods=12, freq="MS").strftime("%b")
    rng = np.random.default_rng(7)
    hours = pd.DataFrame({"Security labs / CTFs": rng.integers(10, 40, 12), "Python": rng.integers(15, 40, 12),
                          "Coursework": rng.integers(30, 60, 12)}, index=pd.CategoricalIndex(months, categories=months, ordered=True))
    st.line_chart(hours)
    st.download_button("⬇️ Download skills as CSV", SKILLS.to_csv(index=False), "skills.csv", "text/csv")

# ═════════════════════════ PORTFOLIO ═══════════════════════════════
elif page == "📁 Portfolio":
    st.header("Projects")
    f1, f2, f3 = st.columns(3)
    cat = f1.selectbox("Category", ["All"] + sorted({p["category"] for p in PROJECTS}))
    query = f2.text_input("Search", placeholder="e.g. Python")
    newest_first = f3.checkbox("Newest first", value=True)

    shown = [p for p in PROJECTS
             if (cat == "All" or p["category"] == cat)
             and (query.lower() in (p["title"] + " " + " ".join(p["tools"]) + p["desc"]).lower())]
    shown.sort(key=lambda p: p["year"], reverse=newest_first)

    if not shown:
        st.warning("No projects match your filters.")
    cols = st.columns(2, gap="large")
    for i, p in enumerate(shown):
        with cols[i % 2]:
            with st.container(border=True):
                st.markdown(f"### {p['emoji']} {p['title']}")
                st.caption(f"{p['year']} · {p['category']}")
                st.write(p["desc"])
                st.markdown(f"**My role:** {p['role']}")
                st.markdown("**Tools:** " + "".join(f'<span class="tag">{t}</span>' for t in p["tools"]), unsafe_allow_html=True)
                st.markdown(f"**Outcome:** {p['outcome']}")
                a, b = st.columns(2)
                a.link_button("🔗 View project", p["link"], use_container_width=True)
                if b.button(f"👍 Like ({st.session_state.likes[p['title']]})", key=f"like_{i}", use_container_width=True):
                    st.session_state.likes[p["title"]] += 1
                    st.rerun()

    st.subheader("Tools used across projects")
    tool_counts = pd.Series([t for p in PROJECTS for t in p["tools"]]).value_counts()
    st.bar_chart(tool_counts, color="#0f172a")

# ═════════════════════════ CONTACT ═════════════════════════════════
elif page == "✉️ Contact":
    st.header("Get in touch")
    left, right = st.columns([3, 2], gap="large")
    with left:
        with st.form("contact", clear_on_submit=True):
            name = st.text_input("Your name *")
            email = st.text_input("Your email *")
            reason = st.selectbox("Reason", ["Just saying hi", "Project collaboration", "Internship / job", "Feedback on this site"])
            rating = st.slider("Rate this site", 1, 5, 4)
            msg = st.text_area("Message *", height=120)
            subscribe = st.checkbox("Send me updates on new projects")
            sent = st.form_submit_button("Send message ✉️", use_container_width=True)
        if sent:
            if not (name and email and msg):
                st.error("Please fill in all required (*) fields.")
            elif "@" not in email:
                st.error("That email doesn't look right.")
            else:
                st.session_state.messages.append({"Name": name, "Reason": reason, "Rating": "⭐" * rating,
                                                  "Subscribed": subscribe, "Time": dt.datetime.now().strftime("%H:%M")})
                st.success(f"Thanks, {name}! I'll reply to {email} soon.")
                st.toast("Message sent!", icon="✅")
    with right:
        st.subheader("Contact details")
        st.markdown(f"📧 {PROFILE['email']}  \n📍 {PROFILE['location']}  \n🐙 [GitHub]({PROFILE['github']})  \n💼 [LinkedIn]({PROFILE['linkedin']})")
        st.subheader("Messages this session")
        if st.session_state.messages:
            st.dataframe(pd.DataFrame(st.session_state.messages), hide_index=True, use_container_width=True)
        else:
            st.caption("No messages yet — be the first!")

# ─────────────────────────── FOOTER ────────────────────────────────
st.divider()
st.caption(f"© {dt.date.today().year} {PROFILE['name']} · {PROFILE['section']} · Built with Streamlit")
