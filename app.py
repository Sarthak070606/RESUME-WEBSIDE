import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Sarthak Jain | AI/ML Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Beautiful multi-layer background */
    .stApp {
        background: 
            radial-gradient(ellipse 80% 50% at 20% -10%, rgba(56, 189, 248, 0.18), transparent),
            radial-gradient(ellipse 60% 40% at 90% 10%, rgba(129, 140, 248, 0.15), transparent),
            radial-gradient(ellipse 50% 30% at 50% 100%, rgba(192, 132, 252, 0.12), transparent),
            linear-gradient(160deg, #0b1220 0%, #111827 35%, #0f172a 70%, #0c1425 100%);
        color: #e2e8f0;
        background-attachment: fixed;
    }

    /* Soft grid overlay */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image: 
            linear-gradient(rgba(56, 189, 248, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.03) 1px, transparent 1px);
        background-size: 48px 48px;
        pointer-events: none;
        z-index: 0;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a0f1c 0%, #111827 50%, #0f172a 100%);
        border-right: 1px solid rgba(56, 189, 248, 0.15);
        box-shadow: 4px 0 24px rgba(0,0,0,0.3);
    }

    section[data-testid="stSidebar"] .stMarkdown {
        color: #e2e8f0;
    }

    h1, h2, h3 {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    .skill-card {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.9), rgba(15, 23, 42, 0.85));
        border: 1px solid rgba(56, 189, 248, 0.18);
        border-radius: 14px;
        padding: 18px 20px;
        margin-bottom: 14px;
        transition: all 0.3s ease;
        backdrop-filter: blur(8px);
    }
    .skill-card:hover {
        border-color: #38bdf8;
        transform: translateY(-3px);
        box-shadow: 0 12px 32px rgba(56, 189, 248, 0.2);
    }

    .project-card {
        background: linear-gradient(155deg, rgba(30, 41, 59, 0.95), rgba(15, 23, 42, 0.9));
        border: 1px solid rgba(56, 189, 248, 0.15);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 18px;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    .project-card:hover {
        border-color: #38bdf8;
        box-shadow: 0 16px 48px rgba(56, 189, 248, 0.22);
        transform: translateY(-4px);
    }

    .tag {
        display: inline-block;
        background: rgba(56, 189, 248, 0.12);
        color: #7dd3fc;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 500;
        margin: 3px 4px 3px 0;
        border: 1px solid rgba(56, 189, 248, 0.28);
    }

    .live-badge {
        background: linear-gradient(90deg, #10b981, #059669);
        color: white;
        padding: 3px 10px;
        border-radius: 12px;
        font-size: 0.72rem;
        font-weight: 600;
        margin-left: 8px;
        box-shadow: 0 2px 8px rgba(16, 185, 129, 0.4);
    }

    .hero-title {
        font-size: 2.9rem !important;
        font-weight: 800 !important;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc, #38bdf8);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.3rem !important;
        animation: shine 6s linear infinite;
    }

    @keyframes shine {
        to { background-position: 200% center; }
    }

    .hero-subtitle {
        font-size: 1.2rem;
        color: #94a3b8;
        margin-bottom: 1.2rem;
    }

    .stat-box {
        background: linear-gradient(145deg, rgba(56, 189, 248, 0.1), rgba(129, 140, 248, 0.06));
        border: 1px solid rgba(56, 189, 248, 0.28);
        border-radius: 14px;
        padding: 18px 16px;
        text-align: center;
        transition: all 0.25s ease;
    }
    .stat-box:hover {
        border-color: #38bdf8;
        box-shadow: 0 8px 24px rgba(56, 189, 248, 0.2);
    }
    .stat-number {
        font-size: 1.75rem;
        font-weight: 700;
        color: #38bdf8;
    }
    .stat-label {
        font-size: 0.85rem;
        color: #94a3b8;
    }

    #MainMenu, footer, header {visibility: hidden;}
    
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        position: relative;
        z-index: 1;
    }

    /* Soft glow on success boxes */
    div[data-testid="stSuccess"] {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    # Try multiple photo names so it works on Streamlit Cloud
    base = Path(__file__).parent
    photo = None
    for name in ["profile.jpg", "photo-000.jpg", "photo.jpg", "image.jpg"]:
        p = base / name
        if p.exists():
            photo = p
            break
    if photo:
        st.image(str(photo), width=170)
    else:
        st.markdown("### 👨‍💻")

    st.markdown("## Sarthak Jain")
    st.caption("B.Tech CSE (AI-IBM) · 2023–2027")
    st.markdown("---")

    st.markdown("**Location**")
    st.write("Indore, India")

    st.markdown("**Contact**")
    st.write("+91 78798 34418")
    st.write("jainsarthak517@gmail.com")

    st.markdown("**Links**")
    st.markdown("[GitHub Profile](https://github.com/Sarthak070606)")

    st.markdown("---")
    st.markdown("**Open to**")
    st.success("AI / ML Internships")
    st.success("Data Science Roles")
    st.success("Backend Development")

    st.markdown("---")
    st.markdown("**Download Resume**")

    resume_path = Path(__file__).parent / "Sarthak_Jain_Resume.pdf"
    if resume_path.exists():
        with open(resume_path, "rb") as f:
            st.download_button(
                label="Download ATS Resume",
                data=f,
                file_name="Sarthak_Jain_Resume.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

    resume_beautiful = Path(__file__).parent / "Sarthak_Jain_Resume_Beautiful.pdf"
    if resume_beautiful.exists():
        with open(resume_beautiful, "rb") as f:
            st.download_button(
                label="Download Visual Resume",
                data=f,
                file_name="Sarthak_Jain_Resume_Beautiful.pdf",
                mime="application/pdf",
                use_container_width=True,
            )


st.markdown('<p class="hero-title">Sarthak Jain</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-subtitle">AI / Machine Learning / Data Science Engineer & Backend Developer</p>',
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown('<div class="stat-box"><div class="stat-number">15+</div><div class="stat-label">Projects</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="stat-box"><div class="stat-number">2</div><div class="stat-label">Live Apps</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="stat-box"><div class="stat-number">5+</div><div class="stat-label">Certificates</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="stat-box"><div class="stat-number">AI-IBM</div><div class="stat-label">Specialization</div></div>', unsafe_allow_html=True)

st.markdown("")
st.write(
    "B.Tech CSE (AI-IBM) student who builds and deploys Machine Learning, Deep Learning and NLP applications. "
    "Strong in Python, Scikit-learn, PyTorch, Hugging Face and Streamlit. Looking for AI/ML or Data Science internships."
)

st.markdown("---")


st.header("Technical Skills")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">Languages</h4>
        <span class="tag">Python</span>
        <span class="tag">C++</span>
        <span class="tag">Java</span>
        <span class="tag">C</span>
        <span class="tag">SQL</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">Data Science & ML</h4>
        <span class="tag">NumPy</span>
        <span class="tag">Pandas</span>
        <span class="tag">Matplotlib</span>
        <span class="tag">Seaborn</span>
        <span class="tag">Scikit-learn</span>
        <span class="tag">EDA</span>
        <span class="tag">Feature Engineering</span>
        <span class="tag">Model Evaluation</span>
        <span class="tag">Regression</span>
        <span class="tag">Classification</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">Deep Learning</h4>
        <span class="tag">PyTorch</span>
        <span class="tag">Neural Networks</span>
        <span class="tag">ANN</span>
        <span class="tag">CNN</span>
        <span class="tag">Transfer Learning</span>
        <span class="tag">Data Augmentation</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">NLP</h4>
        <span class="tag">Tokenization</span>
        <span class="tag">NER</span>
        <span class="tag">POS Tagging</span>
        <span class="tag">Word2Vec</span>
        <span class="tag">GloVe</span>
        <span class="tag">FastText</span>
        <span class="tag">Sentiment Analysis</span>
        <span class="tag">Text Summarization</span>
        <span class="tag">Hugging Face</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">Computer Vision</h4>
        <span class="tag">OpenCV</span>
        <span class="tag">Pillow</span>
        <span class="tag">MediaPipe</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0 0 8px 0; color:#38bdf8;">Backend & Tools</h4>
        <span class="tag">FastAPI</span>
        <span class="tag">Flask</span>
        <span class="tag">Streamlit</span>
        <span class="tag">REST APIs</span>
        <span class="tag">MySQL</span>
        <span class="tag">SQLite</span>
        <span class="tag">Git</span>
        <span class="tag">GitHub</span>
        <span class="tag">Docker</span>
        <span class="tag">Jupyter</span>
        <span class="tag">VS Code</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")


st.header("Featured Projects")

projects = [
    {
        "title": "AI Resume Screening System",
        "live": "https://sarthak070606-ai-resume-screening-system-app-xqiwiw.streamlit.app/",
        "github": "https://github.com/Sarthak070606/ai-resume-screening-System",
        "tech": ["Python", "NLP", "Scikit-learn", "Streamlit", "TF-IDF"],
        "desc": "Classifies resumes into 16+ job categories (Data Science, AI, Web, Cybersecurity and more). Uses TF-IDF and an ensemble of LinearSVC, Logistic Regression and Random Forest with full text cleaning and PDF support.",
    },
    {
        "title": "Auto Target Variable Detector",
        "live": "https://auto-target-variable-detector-bqeybfjapfk9kau2po6q2j.streamlit.app/",
        "github": "https://github.com/Sarthak070606/Auto-Target-Variable-Detector",
        "tech": ["Python", "Streamlit", "Pandas", "Scikit-learn"],
        "desc": "Upload any dataset and the app automatically finds the best target column for machine learning. Shows confidence score, reasons and useful charts.",
    },
    {
        "title": "PDF Text Summarizer",
        "live": None,
        "github": "https://github.com/Sarthak070606/pdf-Summarizer",
        "tech": ["Python", "PyTorch", "Hugging Face", "BART", "Streamlit"],
        "desc": "Summarizes PDF documents using both AI (BART model) and classic NLP methods. Shows word statistics and lets you download the summary.",
    },
    {
        "title": "Spam Detection System",
        "live": None,
        "github": "https://github.com/Sarthak070606/spam-detection-nlp",
        "tech": ["Python", "NLP", "Scikit-learn", "TF-IDF"],
        "desc": "Detects spam messages using TF-IDF and machine learning models. Includes complete text cleaning and model performance metrics.",
    },
    {
        "title": "Customer Segmentation & Churn Prediction",
        "live": None,
        "github": "https://github.com/Sarthak070606",
        "tech": ["Python", "Scikit-learn", "Pandas", "EDA"],
        "desc": "Groups customers using clustering and predicts which customers are likely to leave, helping with retention planning.",
    },
    {
        "title": "Sentiment Analysis",
        "live": None,
        "github": "https://github.com/Sarthak070606/SENTIMENT-ANALYSIS-USING-ML-NLP-",
        "tech": ["Python", "NLP", "Scikit-learn"],
        "desc": "Classifies text as positive, negative or neutral using TF-IDF and machine learning models with full evaluation.",
    },
]

for p in projects:
    live_badge = '<span class="live-badge">LIVE</span>' if p["live"] else ""
    tags = "".join([f'<span class="tag">{t}</span>' for t in p["tech"]])

    links = ""
    if p["live"]:
        links += f'<a href="{p["live"]}" target="_blank" style="color:#38bdf8; margin-right:18px; text-decoration:none;">Live Demo</a>'
    if p["github"]:
        links += f'<a href="{p["github"]}" target="_blank" style="color:#94a3b8; text-decoration:none;">GitHub</a>'

    st.markdown(f"""
    <div class="project-card">
        <h3 style="margin:0 0 8px 0; color:#f1f5f9;">{p["title"]} {live_badge}</h3>
        <div style="margin-bottom:12px;">{tags}</div>
        <p style="color:#cbd5e1; line-height:1.6; margin-bottom:14px;">{p["desc"]}</p>
        <div>{links}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")


st.header("Education")

e1, e2 = st.columns(2)
with e1:
    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0; color:#38bdf8;">Shri Vaishnav Vidyapeeth Vishwavidyalaya</h4>
        <p style="margin:6px 0 0 0; color:#e2e8f0;">B.Tech CSE (AI-IBM)</p>
        <p style="margin:4px 0 0 0; color:#94a3b8;">2023 – 2027 · Indore</p>
        <p style="margin:8px 0 0 0; font-size:0.85rem; color:#94a3b8;">
            DSA · Machine Learning · Deep Learning · Data Science · DBMS · AI
        </p>
    </div>
    """, unsafe_allow_html=True)

with e2:
    st.markdown("""
    <div class="skill-card">
        <h4 style="margin:0; color:#38bdf8;">Doon World Public School</h4>
        <p style="margin:6px 0 0 0; color:#e2e8f0;">Class XII — 71.5% (2023)</p>
        <p style="margin:4px 0 0 0; color:#e2e8f0;">Class X — 75% (2021)</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")


st.header("Certificates")
certs = [
    "Programming with Java",
    "Deep Learning",
    "AI – Machine Learning Engineer",
    "Business Intelligence",
    "Soft Skill Development",
]
st.markdown(" ".join([f'<span class="tag">{c}</span>' for c in certs]), unsafe_allow_html=True)

st.markdown("---")


st.header("Let's Connect")
st.write("I am looking for **AI / ML / Data Science / Backend** internship opportunities.")

b1, b2, b3, b4 = st.columns(4)

with b1:
    st.link_button("Email Me", "mailto:jainsarthak517@gmail.com", use_container_width=True)

with b2:
    st.link_button("GitHub Profile", "https://github.com/Sarthak070606", use_container_width=True)

with b3:
    resume_ats = Path(__file__).parent / "Sarthak_Jain_Resume.pdf"
    if resume_ats.exists():
        with open(resume_ats, "rb") as f:
            st.download_button(
                label="ATS Resume",
                data=f,
                file_name="Sarthak_Jain_Resume.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

with b4:
    resume_vis = Path(__file__).parent / "Sarthak_Jain_Resume_Beautiful.pdf"
    if resume_vis.exists():
        with open(resume_vis, "rb") as f:
            st.download_button(
                label="Visual Resume",
                data=f,
                file_name="Sarthak_Jain_Resume_Beautiful.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

st.markdown("")
st.caption("Built with Python & Streamlit · Sarthak Jain")
