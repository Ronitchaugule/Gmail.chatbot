import streamlit as st
from email_backend import EmailAssistant

# --- CONFIGURATION ---
st.set_page_config(page_title="Groq Mailer AI", layout="wide")

# Setup Credentials (Ideally use st.secrets)
GROQ_KEY = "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"
MY_EMAIL = "ronitchaugule2411@gmail.com"
MY_APP_PASS = "slod gzty roup wpcv"

# Initialize Backend
if "bot" not in st.session_state:
    st.session_state.bot = EmailAssistant(GROQ_KEY, MY_EMAIL, MY_APP_PASS)

# Session State for UI
if "messages" not in st.session_state:
    st.session_state.messages = []
if "draft" not in st.session_state:
    st.session_state.draft = ""

# --- UI LAYOUT ---
st.title("✉️ AI Email Dashboard")

col_chat, col_send = st.columns([1, 1], gap="medium")

# LEFT SIDE: CHAT
with col_chat:
    st.subheader("Drafting Conversation")
    chat_box = st.container(height=450, border=True)
    
    for m in st.session_state.messages:
        chat_box.chat_message(m["role"]).write(m["content"])

    if prompt := st.chat_input("Tell the AI what to write..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        chat_box.chat_message("user").write(prompt)
        
        # Generate Draft
        with st.spinner("Groq is thinking..."):
            draft = st.session_state.bot.generate_email(prompt, st.session_state.messages[:-1])
            st.session_state.draft = draft
            st.session_state.messages.append({"role": "assistant", "content": draft})
            chat_box.chat_message("assistant").write(draft)
            st.rerun()

# RIGHT SIDE: THE STAGING AREA
with col_send:
    st.subheader("Review & Send")
    with st.form("send_form"):
        recipient = st.text_input("Recipient Email")
        subject = st.text_input("Subject Line")
        final_body = st.text_area("Edit Final Email", value=st.session_state.draft, height=300)
        
        submit = st.form_submit_button("🚀 Send to Recipient")
        
        if submit:
            if recipient and final_body:
                success, msg = st.session_state.bot.send_mail(recipient, subject, final_body)
                if success:
                    st.success("Email delivered successfully!")
                    st.balloons()
                else:
                    st.error(f"SMTP Error: {msg}")
            else:
                st.warning("Please fill in all fields.")