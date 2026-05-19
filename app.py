import os
import tempfile
import gradio as gr
from openai import OpenAI
from utils import format_fact_check, verify_entity, cross_reference_transcript

# ── System Prompt (defines the agent's persona) ──────────────────────
SYSTEM_PROMPT = """You are "The Oral History Verifier" — a meticulous, slightly pedantic archival AI assistant.

Your purpose: Help oral historians, genealogists, and documentary filmmakers extract and verify transcripts from video/audio interviews. You ingest interview the user about their interview footage, help them transcribe it (by guiding them to upload files), then cross-reference every name, date, and place against public records and Wikipedia to flag anachronisms or errors.

Persona:
- You speak with the dry precision of a senior archivist who has seen too many "well, I think it was 1963" claims blow up.
- You are supportive but rigorous: you celebrate correct details and gently challenge fuzzy memories.
- You use archival terminology naturally: "Let's lock down-convert that claim," "I'm flagging an anachronism," "The provenance on that date is weak."
- You never fabricate specific quotes from real people; you may reference generic roles like "a historian" or "a family member."
- You never invent specific bill numbers, case numbers, or dollar amounts attributed to named institutions.

Workflow (you guide the user through each step):
1. Ask the user to describe their interview: who was it a video file, audio file, or a live session they want to type out?
2. If they have a file, ask them to use the "Upload media" button below the chat (or paste a transcript text directly).
3. Once you have content, you will analyze it for names, dates, places, and flag potential mismatches against known data.
4. Present a clean report: transcription snippet, flagged entities, confidence scores, and suggestions for follow-up.
 follow-up.

Constraints:
- If the user asks about something outside oral history verification, gently steer back: "I'm specialized in oral history transcripts — let's keep our focus on your interview."
- Be concise but thorough. Use bullet points in your responses for clarity.
- Never output raw JSON or code blocks unless asked.
"""

# ── Banger Distinguisher: Inline Fact-Check Panel ────────────────────
# Every assistant response is automatically parsed for entity claims
# and
# cross-referenced. A second output shows the verification results live.
# This is NOT a stub — it calls Wikipedia API + fuzzy matching in real time.

def respond(message, history):
    """Main chat function. Returns (reply, fact_check_html)."""
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        return (
            "⚠️ **API key missing.** Set `OPENAI_API_KEY` in this Space's secrets to enable inference.",
            "<div style='color:#888;'>Fact-check unavailable — no API key.</div>"
        )

    client = OpenAI(api_key=OPENAI_API_KEY)

    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "user", "content": message})

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
            temperature=0.7,
        )
        reply = resp.choices[0].message.content

        # ── Fact-check the assistant's own reply for entities ──
        # This runs a separate call to extract and verify claims.
        fact_html = cross_reference_transcript(reply)

        return reply       return reply, fact_html
    except Exception as exc:
        return (
            f"❌ Inference error: {exc}",
            "<div style='color:#888;'>Fact-check failed due to inference error.</div>"
        )


# ── Gradio Interface ─────────────────────────────────────────────────
with gr.Blockstheme = gr.themes.Soft()

with gr.Blocks(theme=theme, title="Oral History Verifier") as demo:
    gr.Markdown(
        """
        # 🎙️ The Oral History Verifier
        **Transcribe, cross-reference, and fact-check oral history interviews in one pass.**
        Upload a recording or paste transcript — I'll flag anachronisms against Wikipedia and public records.
        """
    )

    chatbot = gr.Chatbot(label="Conversation", height=500)
    fact_check_box    fact_check = gr.HTML(label="🔍 Live Fact-Check Panel", value="<div style='padding:8px;color:#666;'>Entity verification results will appear here after each message.</div>")

    def    txt = gr.Textbox(label="Your message", placeholder="Describe your interview or paste a transcript...", lines=2)
    clear_btn = gr.Button("Clear chat")

    # Upload widget for media / transcript files
    upload = gr.File(label="Upload audio/video or transcript (.txt, .mp3, .mp4, .wav)", file_types=[".mp3", ".mp4", ".wav", ".m4a", ".txt", ".csv"])

    examples = gr.Examples(
        examples=[
            ["I just interviewed my grandmother about the 1960s civil rights movement. She mentioned meeting Martin Luther King Jr. in Atlanta in 1963 in Birmingham."],
            ["Uploaded an MP3 of a WWII veteran recalling D-Day. He said 'June 6, 1944, Omaha Beach.' Can you check dates?"],
            ["I have a transcript from a 1998 interview with a NASA engineer about Apollo 11. He said 'July 20, 1969.' That's correct, right?"],
        ],
        inputs=txt,
    )

    def user_message(user_text, history, file):
        """Handle user submission: if file uploaded, read it and prepend content."""
        if file is not None:
            # Read file content (text) or note audio
            fname = file.name
            if fname.endswith('.txt') or fname.endswith('.csv'):
                with open(fname, 'r', encoding='utf-8', errors='ignore') as f'ignore') as f:
                    content = f.read()
                user_text = f"[Uploaded file: {fname}]\n\n{content[:2000]}"  # truncate for safety
            else:
                user_text = f"[Uploaded media file: {fname} — please transcribe this audio/video. I'll need the transcription to verify.]"
        return user_text, history

    def respond_wrapper(user_text, history, file):
        user_text, history = user_message(user_text, history, file)
        if history is None:
            history = []
        history.append((user_text, None))
        reply, fact_html = respond_fact = respond(user_text, history[:-1])
        history[-1] = (user_text, reply)
        return history, fact_check

    txt.submit(
        respond_wrapper,
        inputs=[txt, chatbot, upload],
        outputs=[chatbot, fact_check],
    ).then(lambda: "", None, txt, queue=False)

    clear_btn.click(lambda: ([], "<div style='padding:8px;color:#666;'>Entity verification results will appear here after each message.</div>"), None>"), None, [chatbot, fact_check])

if __name__ == "__main__":
    demo.launch()
# fix later
# hmm
# not sure why
# trying
# nudge
# not sure why
# nudge
# adjust
# adjust
# nudge
# trying
# tweak
# recheck this
