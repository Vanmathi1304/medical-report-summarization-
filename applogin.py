import streamlit as st

# -------------------------------
# Page config must be first
# -------------------------------
st.set_page_config(page_title="Medical Reports Summerization", layout="wide")

import fitz  # PyMuPDF
import ollama
import streamlit_authenticator as stauth

# -------------------------------
# User Authentication Setup
# -------------------------------
names = ["Vanmathi", "Guest User"]
usernames = ["vanmathi", "guest"]
passwords = ["test123", "guestpass"]

# Hash passwords (v0.4.2 style)
hashed_passwords = [stauth.Hasher().hash(pw) for pw in passwords]

credentials = {
    "usernames": {
        usernames[i]: {"name": names[i], "password": hashed_passwords[i]}
        for i in range(len(usernames))
    }
}

authenticator = stauth.Authenticate(
    credentials,
    cookie_name="pdfsummarizer_cookie",   # cookie name
    key="random_signature_key",           # signature key (keep secret in production!)
    cookie_expiry_days=1
)

# -------------------------------
# Login widget
# -------------------------------
authenticator.login(location="main")

# -------------------------------
# Main App (after login)
# -------------------------------
if st.session_state.get("authentication_status"):

    st.sidebar.success(f"Welcome {st.session_state['name']} 👋")
    authenticator.logout(location="sidebar")

    st.title("Medical Reports Summerization")

    # --- Extract text from PDF ---
    def extract_text_from_pdf(file):
        doc = fitz.open(stream=file.read(), filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text("text")
        return text

    # --- Split text into chunks ---
    def chunk_text(text, chunk_size=2000):
        words = text.split()
        chunks, current = [], []
        count = 0
        for word in words:
            current.append(word)
            count += len(word) + 1
            if count >= chunk_size:
                chunks.append(" ".join(current))
                current, count = [], 0
        if current:
            chunks.append(" ".join(current))
        return chunks

    # --- Summarize with Ollama ---
    def summarize_chunk(chunk, model="llama3.2"):
        prompt = f"Summarize the following text clearly and concisely:\n\n{chunk}"
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response["message"]["content"]

    def summarize_pdf(file, model="llama3.2"):
        text = extract_text_from_pdf(file)
        chunks = chunk_text(text)
        summaries = []

        for i, chunk in enumerate(chunks, 1):
            with st.spinner(f"Summarizing chunk {i}/{len(chunks)}..."):
                summaries.append(summarize_chunk(chunk, model))

        # Combine summaries
        final_prompt = (
            "Combine the following summaries into a single concise overall summary:\n\n"
            + "\n\n".join(summaries)
        )
        final_response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": final_prompt}]
        )
        return final_response["message"]["content"]

    # --- Streamlit UI ---
    uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

    if uploaded_file is not None:
        if st.button("Summarize PDF"):
            with st.spinner("Extracting and summarizing..."):
                summary = summarize_pdf(uploaded_file, model="llama3.2")
            st.subheader("📌 Summary")
            st.write(summary)

elif st.session_state.get("authentication_status") is False:
    st.error("❌ Username or password is incorrect")

else:
    st.warning("Please enter your username and password")
