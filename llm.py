import torch
import streamlit as st
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

# ===============================
# CACHE THE MODEL (VERY IMPORTANT)
# ===============================
@st.cache_resource(show_spinner="Loading AI model (first time only)...")
def load_llm():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float32,   # CPU safe
        low_cpu_mem_usage=True
    )

    llm_pipeline = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=600,
        temperature=0.6,
        top_p=0.9,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id
    )

    return llm_pipeline

# Load once, reused forever
try:
    llm_pipeline = load_llm()
    LLM_LOADED = True
except Exception as e:
    print("❌ LLM failed:", e)
    LLM_LOADED = False


# ===============================
# PROMPT BUILDER
# ===============================
def build_prompt(destination: str, days: int, budget: int, interests: list) -> str:
    interests_text = ", ".join(interests) if interests else "general travel"

    return f"""
ROLE: You are a system that outputs ONLY the final itinerary text.

TASK:
Generate the itinerary itself. 
DO NOT add advice, tips, packing lists, transportation notes, or summaries.

Create a {days}-day travel itinerary for {destination}.
Total budget: ₹{budget}.
Traveler interests: {interests_text}.

ABSOLUTE RULES (NO EXCEPTIONS):
- Output MUST start with "Day 1:".
- Output MUST contain Day 1 through Day {days}.
- Each day MUST contain Morning, Afternoon, Evening.
- Each activity MUST be a sentence (not a phrase).
- Use REAL places in {destination}.
- You MAY add light general experiences (cafés, walks) inside the activities.
- DO NOT create ANY extra sections.
- DO NOT include Tips, Packing List, Transportation, Notes, Summary.
- DO NOT explain anything.
- DO NOT add placeholders like <short line>.
- STOP writing immediately after the last Evening of Day {days}.

FORMAT (STRICT):

Day 1:
Morning: <sentence> (₹cost)
Afternoon: <sentence> (₹cost)
Evening: <sentence> (₹cost)

Day 2:
Morning: ...
Afternoon: ...
Evening: ...

Continue until Day {days}.
"""


# ===============================
# MAIN FUNCTION
# ===============================
def generate_itinerary_llm(destination: str, days: int, budget: int, interests: list) -> str:
    if not LLM_LOADED:
        return "LLM not available."

    prompt = build_prompt(destination, days, budget, interests)

    try:
        output = llm_pipeline(
            prompt,
            return_full_text=False
        )[0]["generated_text"]

        # ---------------------------
        # CLEAN COMMON JUNK FIRST
        # ---------------------------
        junk_phrases = [
            "help:",
            "if you need",
            "let me know",
            "clarification",
            "i can help",
            "feel free"
        ]

        lines = output.splitlines()
        cleaned_lines = []
        for line in lines:
            if any(p in line.lower() for p in junk_phrases):
                break
            cleaned_lines.append(line)

        output = "\n".join(cleaned_lines).strip()

        # ---------------------------
        # RELAXED VALIDATION
        # ---------------------------
        if "day 1" not in output.lower():
            # Instead of crashing, return raw output
            return output.strip()

        return output.strip()

    except Exception as e:
        print("LLM ERROR:", e)
        return "⚠️ AI is busy. Please try again."

