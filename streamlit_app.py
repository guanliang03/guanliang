from pathlib import Path

import streamlit as st


ROOT = Path(__file__).parent
st.set_page_config(page_title="Liew Guan Liang | Portfolio", page_icon="💻", layout="wide")

st.markdown("""
<style>
.stApp {background: #101113; color: #ece9df;}
[data-testid="stSidebar"] {background: #191a1d;}
h1, h2, h3 {color: #ece9df !important; letter-spacing: -0.035em;}
.eyebrow {color: #c9ab72; font-size: .8rem; letter-spacing: .22em; font-weight: 700;}
.hero-name {font-size: clamp(2.6rem, 6vw, 5.5rem); font-weight: 750; line-height: 1.06; color: #f0eadc; margin: .4rem 0 1rem;}
.subtle {color: #b6b3ab; font-size: 1.1rem;}
[data-testid="stVerticalBlockBorderWrapper"] {border-color: #383735 !important;}
.tag {display: inline-block; border: 1px solid #554b37; color: #e0c58d; border-radius: 20px; padding: 3px 11px; margin: 3px 4px 3px 0; font-size: .78rem;}
a {color: #e0c58d !important;}
</style>
""", unsafe_allow_html=True)

projects = [
    ("SmartBite: AI-Driven Restaurant Analytics Platform", "https://github.com/guanliang03/software-development-", [
        "Architected a real-time Firebase backend to synchronize data between cashiers and the kitchen, eliminating synchronization delays.",
        "Developed a QR code ordering system and cashier payment module, enabling direct ordering and reducing table turnover time by 35%.",
        "Designed automated non-functional testing workflows with Playwright and Mockaroo, saving 10 hours of manual testing while ensuring data integrity under simulated loads.",
    ], ["Firebase", "Playwright", "Mockaroo", "AI Analytics"]),
    ("StockSync App", "https://github.com/guanliang03/StockSync", [
        "Architected a local inventory app with Jetpack Compose and Room to track stock levels and trigger low-ingredient alerts.",
        "Developed an XGBoost inventory forecasting module using historical sales data, reducing food waste by 35%.",
    ], ["Jetpack Compose", "Room", "XGBoost"]),
    ("GaiaTender: Tender Prediction System", "https://github.com/guanliang03/GaiaTender", [
        "Designed and developed an AI-powered tender prediction platform integrating data collection, preprocessing, predictive analytics and visualization.",
        "Optimized a rule-based algorithm using historical tender datasets to estimate winning probabilities and identify key factors influencing bidding outcomes.",
        "Built an automated ETL pipeline processing over 1,000 historical tender records, reducing manual data preparation time by approximately 80%.",
    ], ["Python", "Predictive Analytics", "ETL"]),
]

page = st.sidebar.radio("Portfolio", ["Overview", "Work experience", "Projects", "Education & exchange", "Contact"])
st.sidebar.markdown("[GitHub](https://github.com/guanliang03) · [LinkedIn](https://www.linkedin.com/in/guanliang03)")

def tags(values):
    st.markdown("".join(f'<span class="tag">{value}</span>' for value in values), unsafe_allow_html=True)

if page == "Overview":
    left, right = st.columns([3, 1], vertical_alignment="center")
    with left:
        st.markdown('<div class="eyebrow">SOFTWARE ENGINEERING PORTFOLIO</div><div class="hero-name">Liew Guan Liang</div><div class="subtle">Software Engineering student · Petronas Scholar</div>', unsafe_allow_html=True)
    with right:
        if (ROOT / "profile.png").exists():
            st.image(str(ROOT / "profile.png"), use_container_width=True)
    st.divider()
    st.subheader("About me")
    st.write("I am a third-year Software Engineering student majoring in Information Systems at Universiti Kebangsaan Malaysia. I build applications ranging from Android apps to data analytics systems using Python, Java, Kotlin and SQL.")
    cols = st.columns(4)
    for col, value, label in zip(cols, ["3.84", "3", "2", "8+"], ["CGPA", "Featured projects", "Countries studied", "Technologies"]):
        col.metric(label, value)
    st.subheader("Technical skills")
    tags(["Java", "Python", "JavaScript", "SQL", "C / C++", "Kotlin", "Git", "Docker"])
    st.subheader("Achievements")
    st.markdown("- **Huawei ICT Competition Malaysia 2024/2025** · Third Prize, national Computing Track\n- **Codenection 2024** · Top 40 of over 200 teams\n- **Certifications** · Google UX Design, Alibaba Cloud Certified Associate, Cisco CCNA Introduction to Networks")
elif page == "Work experience":
    st.title("Work experience")
    with st.container(border=True):
        st.subheader("Visiting Researcher (Research Intern)")
        st.write("Ontario Tech University · Oshawa, Canada")
        st.caption("Aug. 2026 – Dec. 2026")
        st.markdown("- Conducted research on human-robot interaction (HRI) and human-machine trust, evaluating user collaboration with autonomous robotic systems.\n- Engineered and enhanced *brandoXR*, an Extended Reality (XR) Unity application for the Unitree Go1 quadruped robot, using Unity XR SDK and VITURE XR SDK.\n- Co-authored a research manuscript investigating trust calibration and visualization techniques in human-robot interfaces.")
elif page == "Projects":
    st.title("Key projects")
    for title, source, features, stack in projects:
        with st.container(border=True):
            st.subheader(title)
            st.markdown(f"[Source Code]({source})")
            for feature in features:
                st.markdown(f"- {feature}")
            tags(stack)
elif page == "Education & exchange":
    st.title("Education & exchange")
    st.subheader("Universiti Kebangsaan Malaysia")
    st.write("Bachelor of Software Engineering · 2023–Present · CGPA 3.84 / 4.0")
    st.write("Petronas Scholar (PESP)")
    st.subheader("STPM Science Stream")
    st.write("SMK Green Road · 2020–2022")
    for title, description, folder in [
        ("Chonnam National University · South Korea", "Spring 2025 semester exchange in Computer Science, collaborating with international peers.", "cnu"),
        ("Kunming University of Science and Technology · China", "Summer 2025 program focused on technological innovation and cultural exchange.", "kust"),
    ]:
        st.divider()
        st.subheader(title)
        st.write(description)
        photos = sorted((ROOT / folder).glob("*.jpg"))
        if photos:
            for col, photo in zip(st.columns(len(photos)), photos):
                col.image(str(photo), use_container_width=True)
else:
    st.title("Contact")
    st.write("Let's connect.")
    st.markdown("[Email](mailto:liewguanliang@hotmail.com) · [LinkedIn](https://www.linkedin.com/in/guanliang03) · [GitHub](https://github.com/guanliang03)")

st.divider()
st.caption("© 2026 Liew Guan Liang")
