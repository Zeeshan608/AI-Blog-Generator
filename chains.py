import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# ---------- Model ----------
llm = ChatGroq(
    model="openai/gpt-oss-120b",
)

parser = StrOutputParser()

# ---------- Chain 1: Outline ----------
outline_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert content strategist who plans engaging blog posts."),
    ("user",
     "Create a clear, well-structured blog outline for the title: \"{title}\".\n"
     "Tone: {tone}.\n\n"
     "Include:\n"
     "- A hook for the introduction\n"
     "- 4 to 6 main sections with 2-3 key points each\n"
     "- A conclusion with a call to action\n\n"
     "Return only the outline."),
])
outline_chain = outline_prompt | llm | parser

# ---------- Chain 2: Draft ----------
draft_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional blog writer who writes clear, engaging, original content."),
    ("user",
     "Write a complete blog post using this outline.\n\n"
     "Title: {title}\n"
     "Tone: {tone}\n\n"
     "Outline:\n{outline}\n\n"
     "Use markdown formatting (# for the title, ## for sections). "
     "Write roughly 800-1000 words. Return only the blog post."),
])
draft_chain = draft_prompt | llm | parser

# ---------- Chain 3: Polish ----------
polish_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a senior editor who refines blog posts to publication quality."),
    ("user",
     "Polish the blog draft below. Improve flow, clarity, grammar, and word choice. "
     "Remove repetition, strengthen the introduction and conclusion, and keep the "
     "{tone} tone. Keep the markdown formatting.\n\n"
     "Draft:\n{draft}\n\n"
     "Return only the final polished blog post."),
])
polish_chain = polish_prompt | llm | parser


# ---------- Pipeline ----------
def generate_blog(title: str, tone: str = "Professional"):
    """Runs all three chains one after another.
    Yields (stage_name, text) so the UI can show live progress."""
    outline = outline_chain.invoke({"title": title, "tone": tone})
    yield "outline", outline

    draft = draft_chain.invoke({"title": title, "tone": tone, "outline": outline})
    yield "draft", draft

    final = polish_chain.invoke({"tone": tone, "draft": draft})
    yield "final", final


# ---------- Quick test ----------
if __name__ == "__main__":
    for stage, text in generate_blog("Benefits of Learning Python in 2026"):
        print(f"\n===== {stage.upper()} =====\n")
        print(text[:500], "...")