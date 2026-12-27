[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 8 — Search by Meaning (Embeddings)
**Time:** about 50 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 08 on YouTube](https://youtu.be/3h9OkEcSrhg)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 7
A chatbot has a model, a role, a memory and facts. With hundreds of facts, you must first find the right one.

## Words to know
| Word | Meaning |
|---|---|
| **Embedding** | A list of numbers for the meaning of a text. Similar meaning gives similar numbers |
| **Index** | The saved numbers of all your notes, so you make them only once |
| **Minimum score** | Below this number, the program says that it found nothing good |
| **RAG** | Retrieval augmented generation: search the best notes, then let the AI write an answer from them |

## What you need
- Lesson 6 finished: Python, the `google-genai` package, and your key in `GEMINI_API_KEY`
- All files from this folder, in one folder on your computer
- **On a Mac or Linux:** type `python3` where this guide says `python`, and `python3 -m pip` where it says `pip`

> **Privacy:** the texts go to Google's online service. On the free plan, Google may use them to improve its products. Use only made-up or public texts. All notes here are made up.

---

## Lab 1 (medium) — Compare sentences (15 min)
Open [compare.py](compare.py). It turns four sentences into numbers and compares them with the first one.
```
python compare.py
```
**My real result (27 December 2026):**
```
Numbers for one sentence: 3072 | first three: [0.002, -0.008, 0.016]
Compared with: My laptop gets very hot
0.82  The computer is burning my legs
0.73  My laptop bag is very nice
0.80  mera laptop bahut garam ho raha hai
```
The bag sentence has the same words, but a lower score. The Hinglish sentence also has a high score.

Now change the sentences and run it again. Compare the scores only with each other: 0.73 does not mean "73 percent the same".

---

## Lab 2 (complex) — Search in 100 notes, measure, and answer (35 min)

### Step 1 — Look at the data
- [notes.csv](notes.csv): 100 made-up helpdesk notes
- [questions.csv](questions.csv): 12 questions, and the right note for each. We wrote them **before** the test

### Step 2 — Your first search
```
python search.py "My machine is burning my legs"
```
The first time, the program makes the numbers for all 100 notes and saves them in `index.json`. After that, it only makes numbers for new or changed notes.

**The free limit:** my free plan allows 100 texts per minute for this model. 100 notes use all of it, so you will probably see this message, and the program continues by itself after one minute:
```
Free limit reached (100 texts per minute). Waiting one minute...
```
Your limits are shown in Google AI Studio.

**My real result:**
```
BY WORDS
  0     -  nothing found
BY MEANING
  0.67  N012  Laptop gets very hot
```
Without a minimum score, it also shows two weaker notes (0.62 and 0.60). Step 4 explains why they are hidden now.

### Step 3 — Measure
```
python test_search.py
```
**My real result:** the first result is right for **4 of 12** questions with words, and for **12 of 12** with meaning. Our word search is very simple. A professional word search would do better.

### Step 4 — The minimum score
Search by meaning always finds something. For "Who won the cricket match?" the best note was *Open a ticket*, with 0.58. In my tests, the right notes had 0.67 or more, and wrong topics had 0.64 or less. So `search.py` uses `MINIMUM = 0.65`.
```
python test_minimum.py
```
**My real result:** 7 of 8. "ghar se office ka network kaise use karu" (how do I use the office network from home) found *Connect to office Wi-Fi*, not *VPN from home*. A minimum score cannot find this kind of mistake.

### Step 5 — Improve the notes, not the model
Open `notes.csv` and add one sentence at the start of this text:

| Note | Add this sentence |
|---|---|
| N034 VPN from home | `Use this to reach the office network when you work from home.` |

Keep the quotation marks around the text. Run `python test_minimum.py` again.

**My real result:** 8 of 8.

> Be careful: we changed the note after we saw the mistake. So the next step uses **new** questions.

### Step 6 — Are both searches together better?
Many systems join the search by words and the search by meaning (**hybrid search**). [hybrid.py](hybrid.py) tests this with 12 new questions, [questions-new.csv](questions-new.csv). We wrote them before the test.
```
python hybrid.py
```
**My real result:**
| Search | First result is right |
|---|---|
| Words | 5 of 12 |
| Meaning | 12 of 12 |
| Both together | 8 of 12 |

Our word search is very simple. It put wrong notes in the first place, and that pulled the good results down. With a professional word search, the result can be very different.

But look at the question "5 GHz". Meaning found the right note with only 0.63, below our minimum of 0.65, so `search.py` hides it. The search by words shows it. For these notes: use meaning for sentences, and words for codes.

### Step 7 — Let the AI write the answer
[answer.py](answer.py) gives only the best notes to the AI model.
```
python answer.py "My machine is burning my legs. What should I do?"
python answer.py "mera laptop bahut slow chal raha hai, kya karu?"
python answer.py "How much does a new laptop cost?"
```
**My real results:**
```
Put your laptop on a hard table, clean the air openings, and close programs that you don't use [N012].
Apne computer ko restart karein, browser ke tabs band karein, aur yeh check karein ki disk ka 10 percent khali ho [N074].
I don't know. Please call the helpdesk.
```
The number in brackets shows the note, so you can check the answer. This idea is called **RAG**.

---

## If it doesn't work
| Problem | Try this |
|---|---|
| Error `429` again after the wait | Wait a few minutes. You may have reached another limit, for example for one day |
| `No such file ... notes.csv` | Open the terminal in the folder with the lab files |
| Strange results after you changed the model | Delete `index.json`. Numbers from two different models cannot be compared |
| Your scores are a little different | That is normal. Models can change. Choose your own minimum score |

## Good to know
- **Do I need a vector database?** Not for 100 notes: a file is enough. For hundreds of thousands of texts, a vector database does the same job much faster.
- **Can I change the model later?** Yes, but make the numbers for all notes again.

## Homework
Write ten notes about your hobby or your team, with nothing private. Then write five questions with different words. In the video comments, tell us how many first results were right.

## Extra challenge
Change `search.py`: first look for an exact code such as `0x0000011b` or `5 GHz`, and use the search by meaning only if you find no code. Then test it with both question files.

## Learn more (official pages)
- [Gemini API: embeddings](https://aistudio.google.com/docs/embeddings)
- [Rate limits](https://aistudio.google.com/docs/rate-limits)

**Next · Lesson 9:** Run an AI model on your own laptop, without the internet.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
