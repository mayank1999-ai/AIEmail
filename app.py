import streamlit as st
import openai
import os
from dotenv import load_dotenv
import json
import time

# Load environment variables
load_dotenv()

# Configure page
st.set_page_config(
    page_title="AI Email Subject Line Generator",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sub-header {
        font-size: 1.5rem;
        text-align: center;
        color: #666;
        margin-bottom: 3rem;
    }
    .stTextArea > div > div > textarea {
        background-color: #f8f9fa;
        border: 2px solid #e9ecef;
        border-radius: 10px;
        padding: 15px;
    }
    .stButton > button {
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 12px 30px;
        font-weight: bold;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    .result-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        margin: 20px 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    .subject-line {
        font-size: 1.3rem;
        font-weight: bold;
        margin: 10px 0;
        padding: 15px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        border-left: 4px solid #ffd700;
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_openai():
    """Initialize OpenAI client"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        st.error("⚠️ OpenAI API key not found. Please set your OPENAI_API_KEY in the .env file.")
        return None
    
    try:
        # Initialize OpenAI client with minimal configuration
        client = openai.OpenAI(api_key=api_key)
        return client
    except Exception as e:
        st.error(f"Error initializing OpenAI client: {str(e)}")
        st.info("💡 Try updating your OpenAI API key or check your internet connection.")
        return None

def generate_subject_lines(client, email_content, tone, industry, num_options=5):
    """Generate email subject lines using OpenAI"""
    
    # Create a comprehensive prompt
    prompt = f"""
    You are an expert email marketing specialist. Generate {num_options} engaging and effective email subject lines based on the following email content.
    
    Email Content:
    {email_content}
    
    Tone: {tone}
    Industry: {industry}
    
    Requirements:
    1. Each subject line should be compelling and encourage opens
    2. Keep subject lines under 50 characters when possible
    3. Use the specified tone and consider the industry context
    4. Avoid spam trigger words
    5. Make them personal and relevant to the content
    6. Include a mix of different approaches (questions, statements, urgency, etc.)
    
    Return the subject lines as a JSON array with this format:
    {{
        "subject_lines": [
            {{
                "text": "Subject line text",
                "type": "question/statement/urgency/benefit",
                "character_count": 45,
                "estimated_open_rate": "high/medium/low"
            }}
        ]
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert email marketing specialist with years of experience in creating high-converting subject lines."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=500
        )
        
        # Parse the response
        content = response.choices[0].message.content
        try:
            result = json.loads(content)
            return result.get('subject_lines', [])
        except json.JSONDecodeError:
            # Fallback: extract subject lines from text
            lines = content.split('\n')
            subject_lines = []
            for line in lines:
                if line.strip() and not line.startswith('{') and not line.startswith('}'):
                    subject_lines.append({
                        "text": line.strip().replace('- ', '').replace('* ', ''),
                        "type": "generated",
                        "character_count": len(line.strip()),
                        "estimated_open_rate": "medium"
                    })
            return subject_lines[:num_options]
            
    except Exception as e:
        st.error(f"Error generating subject lines: {str(e)}")
        return []

def analyze_subject_line(subject_line):
    """Analyze a subject line for various metrics"""
    text = subject_line.get('text', '')
    
    # Basic metrics
    char_count = len(text)
    word_count = len(text.split())
    
    # Analysis
    has_question = '?' in text
    has_number = any(char.isdigit() for char in text)
    has_emoji = any(ord(char) > 127 for char in text)
    
    # Spam trigger words (simplified list)
    spam_words = ['free', 'act now', 'limited time', 'click here', 'buy now', 'cash', 'earn money']
    has_spam_words = any(word in text.lower() for word in spam_words)
    
    # Estimated open rate based on characteristics
    score = 0
    if char_count <= 50:
        score += 20
    if has_question:
        score += 15
    if has_number:
        score += 10
    if not has_spam_words:
        score += 25
    if word_count >= 3 and word_count <= 8:
        score += 15
    
    if score >= 70:
        open_rate = "High"
    elif score >= 50:
        open_rate = "Medium"
    else:
        open_rate = "Low"
    
    return {
        "char_count": char_count,
        "word_count": word_count,
        "has_question": has_question,
        "has_number": has_number,
        "has_emoji": has_emoji,
        "has_spam_words": has_spam_words,
        "score": score,
        "open_rate": open_rate
    }

def main():
    # Header
    st.markdown('<h1 class="main-header">📧 AI Email Subject Line Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Transform your email content into compelling subject lines that drive opens and engagement</p>', unsafe_allow_html=True)
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Generation options
        st.subheader("🎯 Generation Options")
        tone = st.selectbox(
            "Email Tone",
            ["Professional", "Casual", "Friendly", "Urgent", "Informative", "Persuasive"],
            help="Choose the tone that matches your brand voice"
        )
        
        industry = st.selectbox(
            "Industry Context",
            ["General", "Technology", "Healthcare", "Finance", "Education", "E-commerce", "Real Estate", "Marketing", "Consulting"],
            help="Select your industry for more relevant subject lines"
        )
        
        num_options = st.slider(
            "Number of Subject Lines",
            min_value=3,
            max_value=10,
            value=5,
            help="How many subject line options would you like to generate?"
        )
        
        st.markdown("---")
        st.markdown("### 📊 Tips for Better Subject Lines")
        st.markdown("""
        - Keep it under 50 characters
        - Use questions to create curiosity
        - Include numbers when relevant
        - Personalize when possible
        - Avoid spam trigger words
        - Test different approaches
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Email Content")
        email_content = st.text_area(
            "Paste your email content here",
            height=200,
            placeholder="Enter the main content of your email. The AI will analyze this to generate relevant subject lines..."
        )
        
        if st.button("🚀 Generate Subject Lines", type="primary", use_container_width=True):
            if not email_content.strip():
                st.warning("Please enter some email content first.")
            else:
                with st.spinner("🤖 AI is crafting your subject lines..."):
                    client = initialize_openai()
                    if client:
                        subject_lines = generate_subject_lines(
                            client, email_content, tone, industry, num_options
                        )
                        
                        if subject_lines:
                            st.session_state.subject_lines = subject_lines
                            st.success(f"✅ Generated {len(subject_lines)} subject lines!")
                        else:
                            st.error("❌ Failed to generate subject lines. Please check your API key and try again.")
                    else:
                        # Demo mode - show sample subject lines
                        st.info("🎭 Demo Mode: Showing sample subject lines (add your OpenAI API key to .env file for AI-generated ones)")
                        demo_subject_lines = [
                            {"text": "Transform Your Email Marketing with AI-Powered Subject Lines", "type": "benefit", "character_count": 58, "estimated_open_rate": "high"},
                            {"text": "Ready to boost your email open rates?", "type": "question", "character_count": 42, "estimated_open_rate": "high"},
                            {"text": "5 proven strategies for better email engagement", "type": "number", "character_count": 49, "estimated_open_rate": "medium"},
                            {"text": "Don't miss out on these email marketing insights", "type": "urgency", "character_count": 52, "estimated_open_rate": "medium"},
                            {"text": "Your email success starts with the right subject line", "type": "statement", "character_count": 54, "estimated_open_rate": "medium"}
                        ]
                        st.session_state.subject_lines = demo_subject_lines
                        st.success(f"✅ Generated {len(demo_subject_lines)} sample subject lines!")
    
    with col2:
        st.subheader("📈 Quick Stats")
        if email_content:
            char_count = len(email_content)
            word_count = len(email_content.split())
            
            st.metric("Characters", char_count)
            st.metric("Words", word_count)
            
            if char_count > 0:
                st.metric("Avg. Word Length", f"{char_count/word_count:.1f}")
    
    # Display results
    if hasattr(st.session_state, 'subject_lines') and st.session_state.subject_lines:
        st.markdown("---")
        st.subheader("🎯 Generated Subject Lines")
        
        for i, subject_line in enumerate(st.session_state.subject_lines, 1):
            analysis = analyze_subject_line(subject_line)
            
            with st.expander(f"Option {i}: {subject_line['text']}", expanded=True):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"**Subject Line:** {subject_line['text']}")
                    st.markdown(f"**Type:** {subject_line.get('type', 'Generated')}")
                    st.markdown(f"**Estimated Open Rate:** {analysis['open_rate']}")
                
                with col2:
                    st.metric("Characters", analysis['char_count'])
                    st.metric("Words", analysis['word_count'])
                
                # Detailed analysis
                st.markdown("**📊 Analysis:**")
                analysis_cols = st.columns(4)
                with analysis_cols[0]:
                    st.markdown(f"✅ Question: {'Yes' if analysis['has_question'] else 'No'}")
                with analysis_cols[1]:
                    st.markdown(f"🔢 Numbers: {'Yes' if analysis['has_number'] else 'No'}")
                with analysis_cols[2]:
                    st.markdown(f"😊 Emoji: {'Yes' if analysis['has_emoji'] else 'No'}")
                with analysis_cols[3]:
                    st.markdown(f"🚫 Spam Words: {'Yes' if analysis['has_spam_words'] else 'No'}")
                
                # Copy button
                if st.button(f"📋 Copy Option {i}", key=f"copy_{i}"):
                    st.write("Subject line copied to clipboard!")
                    st.code(subject_line['text'])
        
        # Export options
        st.markdown("---")
        st.subheader("💾 Export Options")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📄 Export as Text", use_container_width=True):
                export_text = "\n".join([f"{i+1}. {sl['text']}" for i, sl in enumerate(st.session_state.subject_lines)])
                st.download_button(
                    label="Download Text File",
                    data=export_text,
                    file_name="email_subject_lines.txt",
                    mime="text/plain"
                )
        
        with col2:
            if st.button("📊 Export as CSV", use_container_width=True):
                import pandas as pd
                df = pd.DataFrame(st.session_state.subject_lines)
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV File",
                    data=csv,
                    file_name="email_subject_lines.csv",
                    mime="text/csv"
                )

if __name__ == "__main__":
    main()
