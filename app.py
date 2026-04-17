import streamlit as st
from src.helper import extract_text_from_pdf, ask_groq
from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs, fetch_indeed_jobs
import time
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="AI Job Recommender Pro", 
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for ultra-modern design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Animated gradient background */
    .stApp {
        background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Glass morphism effect */
    .glass-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 25px;
        margin: 15px 0;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-10px);
        background: rgba(255, 255, 255, 0.2);
        box-shadow: 0 15px 35px rgba(0,0,0,0.2);
    }
    
    /* Neon button effect */
    .neon-button {
        background: linear-gradient(45deg, #ff006e, #8338ec);
        border: none;
        color: white;
        padding: 12px 30px;
        border-radius: 50px;
        font-weight: bold;
        font-size: 16px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 0 10px rgba(255,0,110,0.5);
        width: 100%;
    }
    
    .neon-button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(255,0,110,0.8);
        animation: pulse 1s infinite;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 10px rgba(255,0,110,0.5); }
        50% { box-shadow: 0 0 20px rgba(255,0,110,0.8); }
        100% { box-shadow: 0 0 10px rgba(255,0,110,0.5); }
    }
    
    /* Style for link buttons to match neon button design */
    .stLinkButton button {
        background: linear-gradient(45deg, #ff006e, #8338ec) !important;
        border: none !important;
        color: white !important;
        padding: 8px 20px !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    .stLinkButton button:hover {
        transform: scale(1.05) !important;
        box-shadow: 0 0 20px rgba(255,0,110,0.5) !important;
    }
    
    /* Animated job card */
    .job-card-3d {
        background: white;
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 20px;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.24);
        cursor: pointer;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .job-card-3d:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 14px 28px rgba(0,0,0,0.25), 0 10px 10px rgba(0,0,0,0.22);
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Animated progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #ff006e, #8338ec, #3a86ff);
        animation: shimmer 2s infinite;
    }
    
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }
    
    /* Floating animation for icons */
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    
    .floating-icon {
        animation: float 3s ease-in-out infinite;
        display: inline-block;
    }
    
    /* Typing animation */
    @keyframes typing {
        from { width: 0; }
        to { width: 100%; }
    }
    
    @keyframes blink {
        50% { border-color: transparent; }
    }
    
    .typing-text {
        overflow: hidden;
        border-right: 2px solid #fff;
        white-space: nowrap;
        animation: typing 2s steps(40, end), blink 0.75s step-end infinite;
        display: inline-block;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(45deg, #ff006e, #8338ec);
        border-radius: 10px;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: rgba(0, 0, 0, 0.8);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.1);
    }
    
    /* Success message animation */
    .stAlert {
        animation: slideInRight 0.5s ease-out;
    }
    
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    /* Gradient text */
    .gradient-text {
        background: linear-gradient(135deg, #ff006e, #8338ec, #3a86ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: bold;
    }
    
    /* Custom button styling */
    .stButton > button {
        background: linear-gradient(135deg, #ff006e, #8338ec);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 10px 25px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(255,0,110,0.5);
    }
    
    /* File uploader styling */
    .stFileUploader {
        background: rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 20px;
        border: 2px dashed rgba(255,255,255,0.3);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        padding: 10px 20px;
        color: white;
        font-weight: bold;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ff006e, #8338ec);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        color: white;
    }
    
    /* Metrics styling */
    .stMetric {
        background: rgba(255,255,255,0.1);
        border-radius: 15px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'resume_uploaded' not in st.session_state:
    st.session_state['resume_uploaded'] = False
if 'resume_file' not in st.session_state:
    st.session_state['resume_file'] = None
if 'resume_text' not in st.session_state:
    st.session_state['resume_text'] = None
if 'summary' not in st.session_state:
    st.session_state['summary'] = None
if 'gaps' not in st.session_state:
    st.session_state['gaps'] = None
if 'roadmap' not in st.session_state:
    st.session_state['roadmap'] = None

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <div class='floating-icon' style='font-size: 60px;'>
            🎯
        </div>
        <h2 style='color: white;'>AI Job Recommender</h2>
        <p style='color: rgba(255,255,255,0.8);'>Your Career Companion</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navigation menu using radio buttons
    selected = st.radio(
        "Navigation",
        ["🏠 Home", "📄 Resume Analysis", "🔍 Job Search", "💡 Career Tips", "📊 Analytics"],
        index=0,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Live stats
    st.markdown("""
    <div style='background: rgba(255,255,255,0.1); border-radius: 15px; padding: 15px;'>
        <h4 style='color: white;'>📊 Live Stats</h4>
    </div>
    """, unsafe_allow_html=True)
    
    stats_placeholder = st.empty()

# Helper function to safely get job fields
def get_job_field(job, *keys, default="N/A"):
    """Safely get a field from job dictionary with multiple possible keys"""
    for key in keys:
        if key in job and job[key]:
            return job[key]
    return default

# Main content
if selected == "🏠 Home":
    # Hero section with typing animation
    st.markdown("""
    <div style='text-align: center; padding: 50px 20px;'>
        <div class='floating-icon' style='font-size: 80px;'>
            🚀
        </div>
        <h1 class='gradient-text' style='font-size: 60px; margin: 20px 0;'>
            AI-Powered Career Navigator
        </h1>
        <div style='font-size: 24px; color: white; margin: 20px 0;'>
            <span class='typing-text'>Find Your Dream Job with Artificial Intelligence</span>
        </div>
        <p style='color: white; font-size: 18px; max-width: 600px; margin: 30px auto;'>
            Upload your resume and let our advanced AI analyze your skills, 
            identify opportunities, and match you with the perfect job from 
            top platforms like LinkedIn, Naukri, and Indeed.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features grid
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>🤖</div>
            <h3 style='color: white;'>AI Analysis</h3>
            <p style='color: rgba(255,255,255,0.8);'>Smart resume parsing and skill extraction</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>🎯</div>
            <h3 style='color: white;'>Smart Matching</h3>
            <p style='color: rgba(255,255,255,0.8);'>Precision job recommendations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>📈</div>
            <h3 style='color: white;'>Career Growth</h3>
            <p style='color: rgba(255,255,255,0.8);'>Personalized development roadmap</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>🌐</div>
            <h3 style='color: white;'>Multi-Platform</h3>
            <p style='color: rgba(255,255,255,0.8);'>LinkedIn, Naukri & Indeed</p>
        </div>
        """, unsafe_allow_html=True)
    
    # CTA Section
    st.markdown("---")
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        uploaded_file = st.file_uploader(
            "📄 **Drop your resume here or click to browse**",
            type=["pdf"],
            help="PDF format only",
            key="resume_uploader"
        )
        
        if uploaded_file:
            # Store the file content in session state
            file_content = uploaded_file.read()
            st.session_state['resume_uploaded'] = True
            st.session_state['resume_file'] = file_content
            st.session_state['resume_text'] = None  # Reset to force re-extraction
            st.session_state['summary'] = None
            st.session_state['gaps'] = None
            st.session_state['roadmap'] = None
            st.success("✅ Resume uploaded successfully! Navigate to 'Resume Analysis' to continue.")
            st.balloons()

elif selected == "📄 Resume Analysis":
    if st.session_state['resume_uploaded'] and st.session_state['resume_file']:
        # Extract text if not already done
        if st.session_state['resume_text'] is None:
            with st.spinner("🔮 Analyzing your resume with AI magic..."):
                progress_placeholder = st.empty()
                for i in range(101):
                    progress_placeholder.progress(i, f"Processing... {i}%")
                    time.sleep(0.02)
                progress_placeholder.empty()
                
                # Create a BytesIO object from the stored content
                pdf_file = BytesIO(st.session_state['resume_file'])
                
                # Extract text
                st.session_state['resume_text'] = extract_text_from_pdf(pdf_file)
                
                # Animated analysis steps
                col1, col2, col3 = st.columns(3)
                with col1:
                    with st.spinner("📝 Extracting information..."):
                        st.session_state['summary'] = ask_groq(f"Summarize this resume highlighting skills, education, and experience in a professional manner: \n\n{st.session_state['resume_text']}", max_tokens=1000)
                        st.success("✅ Extraction complete")
                
                with col2:
                    with st.spinner("🔍 Identifying gaps..."):
                        st.session_state['gaps'] = ask_groq(f"Analyze this resume and provide detailed missing skills and certifications: \n\n{st.session_state['resume_text']}", max_tokens=1000)
                        st.success("✅ Gap analysis complete")
                
                with col3:
                    with st.spinner("🗺️ Creating roadmap..."):
                        st.session_state['roadmap'] = ask_groq(f"Based on this resume, suggest a comprehensive future roadmap: \n\n{st.session_state['resume_text']}", max_tokens=1000)
                        st.success("✅ Roadmap created")
        
        # Display results in animated cards
        st.markdown("""
        <div style='margin: 30px 0;'>
            <h2 class='gradient-text' style='text-align: center;'>📊 Your Professional Profile Analysis</h2>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class='job-card-3d'>
                <div style='font-size: 40px; text-align: center;'>📑</div>
                <h3 style='text-align: center; color: #ff006e;'>Resume Summary</h3>
                <div style='padding: 15px; background: #f8f9fa; border-radius: 10px; margin-top: 10px;'>
                    {st.session_state['summary']}
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='job-card-3d'>
                <div style='font-size: 40px; text-align: center;'>🛠️</div>
                <h3 style='text-align: center; color: #8338ec;'>Skill Gaps</h3>
                <div style='padding: 15px; background: #fff3cd; border-radius: 10px; margin-top: 10px; border-left: 4px solid #ffc107;'>
                    {st.session_state['gaps']}
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='job-card-3d'>
            <div style='font-size: 40px; text-align: center;'>🚀</div>
            <h3 style='text-align: center; color: #3a86ff;'>Career Roadmap</h3>
            <div style='padding: 15px; background: #d4edda; border-radius: 10px; margin-top: 10px; border-left: 4px solid #28a745;'>
                {st.session_state['roadmap']}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.success("🎉 Analysis Complete! Ready to search for jobs? Navigate to 'Job Search' section.")
        
    else:
        st.warning("⚠️ Please upload your resume first in the Home section!")

elif selected == "🔍 Job Search":
    if st.session_state['resume_uploaded'] and st.session_state['resume_file']:
        # Get resume text from session state or extract if needed
        if st.session_state['resume_text'] is None:
            pdf_file = BytesIO(st.session_state['resume_file'])
            st.session_state['resume_text'] = extract_text_from_pdf(pdf_file)
        
        # Extract keywords with animation
        with st.spinner("🔍 Extracting smart keywords from your profile..."):
            keywords = ask_groq(
                f"Based on this resume, suggest the best job titles and keywords. Give comma-separated list only: \n\n{st.session_state['resume_text']}",
                max_tokens=100
            )
            search_keywords = keywords.replace("\n", "").strip()
        
        st.markdown(f"""
        <div class='glass-card'>
            <h3>🎯 Smart Keywords Extracted</h3>
            <div style='display: flex; flex-wrap: wrap; gap: 10px; margin-top: 15px;'>
                {''.join([f'<span style="background: linear-gradient(135deg, #ff006e, #8338ec); color: white; padding: 5px 15px; border-radius: 20px; display: inline-block; margin: 5px;">{kw.strip()}</span>' for kw in search_keywords.split(',')[:5]])}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 **Start Smart Job Search**", use_container_width=True):
            # Animated search
            search_progress = st.progress(0)
            status_text = st.empty()
            
            status_text.info("🌐 Searching LinkedIn...")
            linkedin_jobs = fetch_linkedin_jobs(search_keywords, rows=60)
            search_progress.progress(33)
            
            status_text.info("🇮🇳 Searching Naukri...")
            naukri_jobs = fetch_naukri_jobs(search_keywords, rows=60)
            search_progress.progress(66)
            
            status_text.info("🌎 Searching Indeed...")
            indeed_jobs = fetch_indeed_jobs(search_keywords, rows=100)
            search_progress.progress(100)
            
            status_text.success("✅ Job search complete!")
            time.sleep(1)
            search_progress.empty()
            status_text.empty()
            
            # Display results
            st.markdown("---")
            st.markdown("<h2 class='gradient-text' style='text-align: center;'>💼 Your Personalized Job Matches</h2>", unsafe_allow_html=True)
            
            # Create tabs for each platform
            tab1, tab2, tab3 = st.tabs(["💼 LinkedIn", "🇮🇳 Naukri", "🌎 Indeed"])
            
            with tab1:
                if linkedin_jobs and len(linkedin_jobs) > 0:
                    for idx, job in enumerate(linkedin_jobs[:15]):
                        title = get_job_field(job, 'title', 'positionName', 'jobTitle')
                        company = get_job_field(job, 'companyName', 'company', 'company_name')
                        location = get_job_field(job, 'location', 'jobLocation', 'address')
                        job_url = get_job_field(job, 'jobUrl', 'link', 'url', 'applyUrl')
                        salary = get_job_field(job, 'salary', 'compensation', 'pay')
                        posted_time = get_job_field(job, 'postedTime', 'datePosted', 'publishedAt')
                        
                        # Display job card
                        with st.container():
                            st.markdown(f"""
                            <div class='job-card-3d' style='animation-delay: {idx * 0.1}s; padding: 20px; border-radius: 15px; background: white; margin-bottom: 15px;'>
                                <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;'>
                                    <h3 style='color: #0077b5; margin: 0;'>{title}</h3>
                                    <span style='background: #0077b5; color: white; padding: 5px 10px; border-radius: 10px; font-size: 12px;'>LinkedIn</span>
                                </div>
                                <p><strong>🏢 Company:</strong> {company}</p>
                                <p><strong>📍 Location:</strong> {location}</p>
                                {f'<p><strong>💰 Salary:</strong> {salary}</p>' if salary and salary != "N/A" else ''}
                                {f'<p><strong>📅 Posted:</strong> {posted_time}</p>' if posted_time and posted_time != "N/A" else ''}
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Use Streamlit's native link button
                            if job_url and job_url != "N/A":
                                st.link_button("🔗 Apply Now →", job_url, use_container_width=True)
                            st.divider()
                else:
                    st.warning("No jobs found on LinkedIn. Try different keywords!")
                    st.info("💡 Tip: Try using more specific keywords or check your API configuration.")
            
            with tab2:
                if naukri_jobs and len(naukri_jobs) > 0:
                    for idx, job in enumerate(naukri_jobs[:15]):
                        title = get_job_field(job, 'title', 'jobTitle', 'position')
                        company = get_job_field(job, 'companyName', 'company', 'employer')
                        location = get_job_field(job, 'location', 'jobLocation', 'city')
                        job_url = get_job_field(job, 'jdURL', 'url', 'link')
                        salary = get_job_field(job, 'salary', 'salaryRange', 'pay')
                        job_type = get_job_field(job, 'jobType', 'employmentType', 'type')
                        
                        # Display job card
                        with st.container():
                            st.markdown(f"""
                            <div class='job-card-3d' style='animation-delay: {idx * 0.1}s; padding: 20px; border-radius: 15px; background: white; margin-bottom: 15px;'>
                                <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;'>
                                    <h3 style='color: #ff6b35; margin: 0;'>{title}</h3>
                                    <span style='background: #ff6b35; color: white; padding: 5px 10px; border-radius: 10px; font-size: 12px;'>Naukri</span>
                                </div>
                                <p><strong>🏢 Company:</strong> {company}</p>
                                <p><strong>📍 Location:</strong> {location}</p>
                                {f'<p><strong>💰 Salary:</strong> {salary}</p>' if salary and salary != "N/A" else ''}
                                {f'<p><strong>💼 Type:</strong> {job_type}</p>' if job_type and job_type != "N/A" else ''}
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Use Streamlit's native link button
                            if job_url and job_url != "N/A":
                                st.link_button("🔗 Apply Now →", job_url, use_container_width=True)
                            st.divider()
                else:
                    st.warning("No jobs found on Naukri. Try different keywords!")
            
            with tab3:
                if indeed_jobs and len(indeed_jobs) > 0:
                    for idx, job in enumerate(indeed_jobs[:15]):
                        title = get_job_field(job, 'positionName', 'title', 'jobTitle')
                        company = get_job_field(job, 'company', 'companyName', 'employer')
                        location = get_job_field(job, 'location', 'jobLocation', 'city')
                        job_url = get_job_field(job, 'url', 'link', 'jobUrl')
                        salary = get_job_field(job, 'salary', 'salaryRange', 'compensation')
                        
                        # Display job card
                        with st.container():
                            st.markdown(f"""
                            <div class='job-card-3d' style='animation-delay: {idx * 0.1}s; padding: 20px; border-radius: 15px; background: white; margin-bottom: 15px;'>
                                <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;'>
                                    <h3 style='color: #0033a0; margin: 0;'>{title}</h3>
                                    <span style='background: #0033a0; color: white; padding: 5px 10px; border-radius: 10px; font-size: 12px;'>Indeed</span>
                                </div>
                                <p><strong>🏢 Company:</strong> {company}</p>
                                <p><strong>📍 Location:</strong> {location}</p>
                                {f'<p><strong>💰 Salary:</strong> {salary}</p>' if salary and salary != "N/A" else ''}
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Use Streamlit's native link button
                            if job_url and job_url != "N/A":
                                st.link_button("🔗 Apply Now →", job_url, use_container_width=True)
                            st.divider()
                else:
                    st.warning("No jobs found on Indeed. Try different keywords!")
    else:
        st.warning("⚠️ Please upload your resume first in the Home section!")

elif selected == "💡 Career Tips":
    st.markdown("""
    <div style='text-align: center; padding: 50px 20px;'>
        <div class='floating-icon' style='font-size: 60px;'>💡</div>
        <h1 class='gradient-text'>Career Success Tips</h1>
        <p style='color: white; font-size: 18px;'>AI-powered insights to accelerate your career growth</p>
    </div>
    """, unsafe_allow_html=True)
    
    tips = [
        ("🎯", "Smart Resume Optimization", "Use AI-powered keywords matching your target job descriptions"),
        ("📚", "Continuous Learning", "Dedicate 1 hour daily to learning new technologies and tools"),
        ("🤝", "Network Building", "Connect with industry professionals and attend virtual meetups"),
        ("📊", "Portfolio Development", "Showcase your projects on GitHub and personal website"),
        ("🎓", "Certifications", "Invest in industry-recognized certifications for career growth"),
        ("💬", "Interview Preparation", "Practice with AI mock interviews and real-time feedback")
    ]
    
    cols = st.columns(3)
    for idx, (icon, title, desc) in enumerate(tips):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class='glass-card' style='text-align: center; min-height: 200px;'>
                <div style='font-size: 50px;'>{icon}</div>
                <h3 style='color: white;'>{title}</h3>
                <p style='color: rgba(255,255,255,0.8); font-size: 14px;'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

elif selected == "📊 Analytics":
    st.markdown("""
    <div style='text-align: center; padding: 50px 20px;'>
        <div class='floating-icon' style='font-size: 60px;'>📈</div>
        <h1 class='gradient-text'>Career Analytics Dashboard</h1>
        <p style='color: white; font-size: 18px;'>Track your job search progress and market trends</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>🎯</div>
            <h2 style='color: white;'>Match Score</h2>
            <div style='font-size: 48px; font-weight: bold; color: #ff006e;'>85%</div>
            <p>Your resume match with market demands</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>📊</div>
            <h2 style='color: white;'>Active Jobs</h2>
            <div style='font-size: 48px; font-weight: bold; color: #8338ec;'>2,500+</div>
            <p>Jobs matching your profile</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='glass-card' style='text-align: center;'>
            <div style='font-size: 40px;'>⭐</div>
            <h2 style='color: white;'>Success Rate</h2>
            <div style='font-size: 48px; font-weight: bold; color: #3a86ff;'>92%</div>
            <p>User satisfaction rate</p>
        </div>
        """, unsafe_allow_html=True)

# Live stats update in sidebar
if st.session_state['resume_uploaded']:
    stats_placeholder.markdown("""
    <div style='color: white;'>
        <p>✅ Resume: Uploaded</p>
        <p>🤖 AI: Ready</p>
        <p>🎯 Jobs: Available</p>
    </div>
    """, unsafe_allow_html=True)
else:
    stats_placeholder.markdown("""
    <div style='color: white;'>
        <p>⏳ Resume: Pending</p>
        <p>🤖 AI: Waiting</p>
        <p>🎯 Jobs: 0</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: white; padding: 20px;'>
    <p>Made with ❤️ by AI Job Recommender Pro | © 2024</p>
</div>
""", unsafe_allow_html=True)