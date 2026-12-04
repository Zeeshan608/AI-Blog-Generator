import json
import streamlit as st
import streamlit.components.v1 as components
from chains import generate_blog

# ---------- Page config ----------
st.set_page_config(
    page_title="AI Blog Generator",
    page_icon="✍️",
    layout="centered",
)

# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    .block-container {padding-top: 2rem; max-width: 900px;}

    .hero {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #ec4899 100%);
        padding: 2.5rem 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 1.8rem;
        box-shadow: 0 10px 30px rgba(99, 102, 241, 0.35);
    }
    .hero h1 {margin: 0; font-size: 2.6rem; font-weight: 800; color: white;}
    .hero p {margin: 0.6rem 0 0 0; font-size: 1.1rem; opacity: 0.92;}

    .stTextInput input {
        border-radius: 12px;
        padding: 0.8rem 1rem;
        font-size: 1.05rem;
    }
    div.stButton > button {
        width: 100%;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: white;
        background: linear-gradient(90deg, #6366f1, #ec4899);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(236, 72, 153, 0.4);
        color: white;
    }
    .stat {
        background: rgba(99, 102, 241, 0.10);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 0.8rem;
        text-align: center;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Copy button ----------
def copy_button(text: str):
    safe_text = json.dumps(text).replace("</", "<\\/")
    components.html(
        f"""
        <button id="copy-btn" onclick="copyText()">📋 Copy Blog</button>
        <style>
            body {{margin: 0;}}
            #copy-btn {{
                width: 100%;
                padding: 12px;
                border: none;
                border-radius: 12px;
                font-size: 16px;
                font-weight: 700;
                color: white;
                cursor: pointer;
                background: linear-gradient(90deg, #6366f1, #8b5cf6);
                font-family: sans-serif;
            }}
            #copy-btn:hover {{opacity: 0.9;}}
        </style>
        <script>
            const text = {safe_text};
            function copyText() {{
                const btn = document.getElementById("copy-btn");
                function done() {{
                    btn.innerText = "✅ Copied!";
                    setTimeout(() => btn.innerText = "📋 Copy Blog", 2000);
                }}
                function fallback() {{
                    const ta = document.createElement("textarea");
                    ta.value = text;
                    document.body.appendChild(ta);
                    ta.select();
                    document.execCommand("copy");
                    document.body.removeChild(ta);
                    done();
                }}
                if (navigator.clipboard && window.isSecureContext) {{
                    navigator.clipboard.writeText(text).then(done).catch(fallback);
                }} else {{
                    fallback();
                }}
            }}
        </script>
        """,
        height=55,
    )


# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Settings")
    tone = st.selectbox(
        "Writing tone",
        ["Professional", "Casual", "Friendly", "Persuasive", "Humorous", "Educational"],
    )
    st.markdown("---")
    st.markdown("### How it works")
    st.markdown(
        "1. 🧭 **Outline** - plans the structure\n"
        "2. ✍️ **Draft** - writes the full post\n"
        "3. ✨ **Polish** - refines the final text"
    )
    st.markdown("---")
    st.caption("Powered by Groq + LangChain")

# ---------- Hero ----------
st.markdown(
    """
    <div class="hero">
        <h1>✍️ AI Blog Generator</h1>
        <p>Enter a title and get a complete, polished blog post in seconds.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Input ----------
title = st.text_input(
    "Blog title",
    placeholder="e.g. 10 Habits of Highly Productive Developers",
)
generate = st.button("🚀 Generate Blog")

# ---------- Generation ----------
if generate:
    if not title.strip():
        st.warning("Please enter a blog title first.")
    else:
        results = {}
        try:
            with st.status("Generating your blog...", expanded=True) as status:
                st.write("🧭 Step 1/3: Creating outline...")
                for stage, text in generate_blog(title.strip(), tone):
                    results[stage] = text
                    if stage == "outline":
                        st.write("✍️ Step 2/3: Writing draft...")
                    elif stage == "draft":
                        st.write("✨ Step 3/3: Polishing final blog...")
                status.update(label="Blog ready!", state="complete", expanded=False)
            st.session_state["results"] = results
            st.session_state["title"] = title.strip()
        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------- Output ----------
if "results" in st.session_state:
    results = st.session_state["results"]
    final_blog = results["final"]

    words = len(final_blog.split())
    c1, c2, c3 = st.columns(3)
    c1.markdown(f'<div class="stat">📝 {words} words</div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="stat">⏱️ {max(1, words // 200)} min read</div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="stat">🎯 {tone}</div>', unsafe_allow_html=True)

    st.write("")
    tab_final, tab_outline, tab_draft = st.tabs(["✨ Final Blog", "🧭 Outline", "✍️ Draft"])

    with tab_final:
        b1, b2 = st.columns(2)
        with b1:
            copy_button(final_blog)
        with b2:
            st.download_button(
                "⬇️ Download (.md)",
                data=final_blog,
                file_name="blog.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with st.container(border=True):
            st.markdown(final_blog)

    with tab_outline:
        with st.container(border=True):
            st.markdown(results["outline"])

    with tab_draft:
        with st.container(border=True):
            st.markdown(results["draft"])