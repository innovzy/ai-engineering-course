"""Three ways to keep a long chat, measured.  Usage: python long_chat.py"""
from google import genai
from helpdesk import MODEL, ROLE

client = genai.Client()
KEEP = 6  # the newest messages that we always send word for word
MESSAGES = ["Hi, I am Asha. My laptop is a Dell, and I work on the third floor.", "It is slow since Monday.",
            "I restarted it two times. It did not help.", "It started after I installed a new PDF program.",
            "I removed that program yesterday.", "It is a little faster now, but the browser is still slow.",
            "I use Chrome with about thirty open tabs.", "I closed most of the tabs. That helped.",
            "How often should I restart my laptop?", "Is it bad to leave it on all night?",
            "Which printer can I use?", "How do I print on both sides?", "My mouse is also slow sometimes.",
            "It is a wireless mouse.", "I changed the battery. It works now.", "How do I make the text bigger?"]
QUESTION = "What do you know about me? Tell me my name, my laptop, my floor, and which program I removed."
FACTS = ["asha", "dell", "third", "pdf"]


def call(text, role=ROLE):
    reply = client.interactions.create(model=MODEL, system_instruction=role, input=text, store=False)
    return reply.output_text, reply.usage.total_input_tokens


def summarize(old, lines):
    return call(f"Old summary:\n{old}\n\nNew messages:\n" + "\n".join(lines),
                "Update the summary of this helpdesk chat in at most 80 words. Never drop a name, device, place, "
                "program or result that is in the old summary. Write only facts from the chat.")


def chat(way):
    summary, recent, total = "", [], 0
    for message in MESSAGES + [QUESTION]:
        if way != "full" and len(recent) >= KEEP * 2:
            if way == "summary":
                summary, used = summarize(summary, recent[:-KEEP])
                total += used
            recent = recent[-KEEP:]
        recent.append("User: " + message)
        text = (f"Summary of the older chat:\n{summary}\n\n" if summary else "") + "\n".join(recent) + "\nBot:"
        answer, used = call(text)
        recent.append("Bot: " + answer)
        total += used
    return answer, used, total, summary


if __name__ == "__main__":
    for way in ("full", "cut", "summary"):
        answer, last, total, summary = chat(way)
        found = sum(f in answer.lower() for f in FACTS)
        print(f"\n=== {way} ===\nremembers {found} of {len(FACTS)} | last message: {last} tokens | whole chat: {total} tokens")
        if summary: print("Summary:", summary)
        print("Answer:", answer)
