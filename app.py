import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Zaki | AI/ML Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Streamlit to match the dark theme
st.markdown("""
<style>
    /* Main container */
    .stApp {
        background: radial-gradient(circle at top, #1e293b, #020617);
    }
    
    /* Text colors */
    .stMarkdown, p, li, span {
        color: #d8c8ff !important;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #c4b5fd !important;
    }
    
    /* Main title gradient */
    .main-title {
        font-size: 52px !important;
        font-weight: 900 !important;
        background: linear-gradient(90deg, #a78bfa, #38bdf8) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
        font-family: 'Segoe UI', sans-serif !important;
    }
    
    /* Subtitle */
    .subtitle {
        font-size: 22px !important;
        color: #cbd5f5 !important;
        margin-bottom: 30px !important;
    }
    
    /* Section title */
    .section-title {
        font-size: 30px !important;
        font-weight: 800 !important;
        color: #c4b5fd !important;
        margin: 40px 0 20px !important;
        border-left: 5px solid #8b5cf6 !important;
        padding-left: 15px !important;
    }
    
    /* Card styling */
    .custom-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.10), rgba(255,255,255,0.03));
        padding: 22px;
        border-radius: 18px;
        box-shadow: 0 20px 45px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.12);
        margin-bottom: 25px;
        border: 1px solid rgba(255,255,255,0.10);
        transition: transform 0.35s ease, box-shadow 0.35s ease;
        color: #d8c8ff;
    }
    
    .custom-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 28px 65px rgba(49, 0, 97, 0.85), 0 0 25px rgba(139, 92, 246, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.15);
    }
    
    /* Project title */
    .project-title {
        font-size: 20px;
        font-weight: 700;
        margin-bottom: 6px;
        color: #d8c8ff !important;
    }
    
    .project-title i {
        color: #a78bfa;
        filter: drop-shadow(0 0 6px rgba(167, 139, 250, 0.6));
    }
    
    /* Project meta */
    .project-meta {
        font-size: 14px;
        color: #94a3b8 !important;
        margin-bottom: 8px;
    }
    
    /* Custom divider */
    hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, #6366f1, transparent) !important;
        margin: 40px 0 20px !important;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #7594c0 !important;
        font-size: 14px;
        margin-top: 60px;
        padding: 20px;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        color: #60a5fa !important;
        font-weight: 600 !important;
        background: transparent !important;
        font-size: 18px !important;
    }
    
    .streamlit-expanderHeader:hover {
        color: #a78bfa !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Icon colors */
    .fa-solid, .fa-brands {
        color: #a78bfa;
        margin-right: 8px;
    }
    
    /* Links */
    a {
        color: #60a5fa !important;
        text-decoration: none !important;
    }
    
    a:hover {
        color: #a78bfa !important;
        text-decoration: underline !important;
    }
    
    /* Contact card text alignment */
    .contact-card {
        text-align: center;
    }
</style>

<!-- Font Awesome -->
<link rel="stylesheet" 
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
""", unsafe_allow_html=True)

# Header section
st.markdown('<p class="main-title">Zaki Ur Rahman Ansari</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI/ML Engineer | Computer Vision | Deep Learning</p>', unsafe_allow_html=True)

st.markdown("---")

# Summary section
st.markdown('<p class="section-title">Summary</p>', unsafe_allow_html=True)

st.markdown("""
<div class="custom-card">
    AI/ML Engineer with <b>6 months of industry experience</b> at Kenz Innovative Pvt Ltd and
    over <b>1 year of hands-on deep learning experience</b>. Worked on real-world projects
    across <b>computer vision, NLP, LLMs, and model deployment</b>. Skilled in building
    production-ready AI solutions using <b>Python, PyTorch, FastAPI, YOLO</b>, and deploying
    models on cloud platforms such as <b>Render</b>.
</div>
""", unsafe_allow_html=True)

# Contact section
st.markdown('<p class="section-title">Contact</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="custom-card contact-card">
        <i class="fa-solid fa-envelope" style="font-size: 28px; margin-bottom: 10px;"></i><br>
        <b>Email</b><br>
        <a href="mailto:zakiurrahman333@gmail.com">zakiurrahman333@gmail.com</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="custom-card contact-card">
        <i class="fa-brands fa-linkedin" style="font-size: 28px; margin-bottom: 10px;"></i><br>
        <b>LinkedIn</b><br>
        <a href="https://www.linkedin.com/in/zaki-ur-rahman-ansari-0250872b2" target="_blank">
            View Profile
        </a>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="custom-card contact-card">
        <i class="fa-brands fa-github" style="font-size: 28px; margin-bottom: 10px;"></i><br>
        <b>GitHub</b><br>
        <a href="https://github.com/zakiurrahman333" target="_blank">
            View Repositories
        </a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Skills section
st.markdown('<p class="section-title">Skills</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="custom-card">
        <i class="fa-solid fa-code"></i> <b>Programming</b><br><br>
        • Python<br>
        • SQL<br>
        • JavaScript
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="custom-card">
        <i class="fa-solid fa-brain"></i> <b>AI & Machine Learning</b><br><br>
        • Deep Learning<br>
        • PyTorch & TensorFlow<br>
        • Computer Vision (YOLO)<br>
        • NLP & Transformers
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="custom-card">
        <i class="fa-solid fa-cloud-arrow-up"></i> <b>Tools & Deployment</b><br><br>
        • FastAPI<br>
        • Streamlit<br>
        • Git & GitHub<br>
        • Model Serving & APIs
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Experience section
st.markdown('<p class="section-title">Experience</p>', unsafe_allow_html=True)

st.markdown("""
<div class="custom-card">
    <i class="fa-solid fa-briefcase"></i>
    <b>AI/ML Engineer — Kenz Innovative Pvt Ltd</b><br>
    <span style="color:#94a3b8;">6 Months</span><br><br>
    • Built and deployed production-grade ML & DL models<br>
    • Designed FastAPI-based inference services<br>
    • Improved model accuracy and optimized inference latency
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="custom-card">
    <i class="fa-solid fa-laptop-code"></i>
    <b>Deep Learning Engineer — Projects</b><br>
    <span style="color:#94a3b8;">1 Year</span><br><br>
    • Delivered end-to-end AI solutions in CV, NLP, and Audio ML<br>
    • Worked with EfficientNet, YOLOv8, Transformers, and VGG
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Projects section
st.markdown('<p class="section-title">Projects</p>', unsafe_allow_html=True)

# Project 1
with st.expander("🍔 Food Image Classification"):
    st.markdown("""
    <div class="project-meta">
        <i class="fa-solid fa-tag"></i> PyTorch · EfficientNet · Computer Vision
    </div>
    <div style="margin-top: 15px; color: #d8c8ff;">
        Designed and deployed an EfficientNetB2-based food image classification system achieving over 90% accuracy.
        Implemented advanced data augmentation and transfer learning techniques to improve generalization.
        Built a clean inference pipeline for real-time predictions and model evaluation.
    </div>
    """, unsafe_allow_html=True)

# Project 2
with st.expander("🛡️ PPE Detection System"):
    st.markdown("""
    <div class="project-meta">
        <i class="fa-solid fa-tag"></i> YOLOv8 · OpenCV · Real-time Detection
    </div>
    <div style="margin-top: 15px; color: #d8c8ff;">
        Developed a real-time PPE detection system using YOLOv8 to identify helmets and safety vests.
        Optimized object detection performance for industrial surveillance environments.
        Integrated OpenCV-based video processing for live camera and recorded footage analysis.
    </div>
    """, unsafe_allow_html=True)

# Project 3
with st.expander("🤔 Human Preference Prediction"):
    st.markdown("""
    <div class="project-meta">
        <i class="fa-solid fa-tag"></i> Transformers · MiniLM · DeBERTa · NLP
    </div>
    <div style="margin-top: 15px; color: #d8c8ff;">
        Trained transformer-based models including MiniLM and DeBERTa to predict human preferences.
        Applied pairwise text comparison techniques on chatbot response datasets.
        Focused on improving model accuracy, generalization, and inference efficiency.
    </div>
    """, unsafe_allow_html=True)

# Project 4
with st.expander("🎤 Voice Detection System"):
    st.markdown("""
    <div class="project-meta">
        <i class="fa-solid fa-tag"></i> Audio ML · Deep Learning · FastAPI
    </div>
    <div style="margin-top: 15px; color: #d8c8ff;">
        Developed a deep learning–based voice detection system for real-time audio classification.
        Extracted audio features and trained neural network models for accurate voice analysis.
        Deployed the model as a FastAPI service enabling low-latency inference via REST APIs.
    </div>
    """, unsafe_allow_html=True)

# Project 5
with st.expander("🤖 JARVIS – AI Chatbot Assistant"):
    st.markdown("""
    <div class="project-meta">
        <i class="fa-solid fa-tag"></i> Python · NLP · Speech Recognition · Chatbot
    </div>
    <div style="margin-top: 15px; color: #d8c8ff;">
        Built a personal AI assistant capable of understanding and responding to voice commands.
        Integrated speech recognition, NLP, and chatbot logic for interactive conversations.
        Automated tasks such as information retrieval, system commands, and basic assistance.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Education section
st.markdown('<p class="section-title">Education</p>', unsafe_allow_html=True)

st.markdown("""
<div class="custom-card">
    <i class="fa-solid fa-graduation-cap"></i>
    <b>B.E. (CSE – AIML)</b><br>
    Osmania University<br>
    2021 – 2025 (With Distinction)
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Footer
st.markdown("""
<div class="footer">
    <i class="fa-regular fa-copyright"></i> 2025 Zaki Ur Rahman Ansari | AI/ML Portfolio
</div>
""", unsafe_allow_html=True)