[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 11 — AI Reads Your Documents (RAG)
**Time:** about 55 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 11 on YouTube](https://youtu.be/SiqjEdZryN0)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 10
Before you send anything to an online AI model, decide if you may. On the free plan, never upload private or customer documents.

## The idea: RAG
A chatbot was never trained on your company's documents. So we first **find** the right page, and then the AI **answers** from this page only. This is called *retrieval augmented generation* (RAG).

| Step | What happens |
|---|---|
| 1. Read | Take the text out of the documents, page by page |
| 2. Find | Search for the pages that are closest to the question |
| 3. Answer | The AI gets only these pages. It gives the page number and an exact quote |
| 4. Check | Normal Python code looks for the quote on the page |

## What you need
- Python 3.11 or newer, and the package and the key from Lesson 6
- One more free package:
```
pip install pypdf
```
- All files from this folder. In `documents` there are four PDFs of a **made-up** company, Blue Lake Services
- **On a Mac or Linux:** type `python3` where this guide says `python`, and `python3 -m pip` where it says `pip`

---

## Lab 1 (medium) — Ask one PDF (20 min)
```
python ask_pdf.py "What can I pay for a hotel in Mumbai?"
```
**My real result (27 December 2026):**
```
Best pages: 4 (0.70), 5 (0.57)
Answer: The maximum price for one night in Mumbai is 140 dollars, as it belongs to City group B.
Page: 4
Quote: B Mumbai, Delhi, Berlin 140 dollars
Check: OK, the quote is on this page
```
Now open [travel-policy-2026.pdf](documents/travel-policy-2026.pdf) on page 4, and check the answer yourself.

Try a question that the document can't answer:
```
python ask_pdf.py "How many holidays do I get?"
```
**My real result:** `Not in this document. Please ask the Finance team.` That is a good answer.

To ask your own PDF, change `FILE` at the top of [ask_pdf.py](ask_pdf.py). Use only public documents.

---

## Lab 2 (complex) — Many documents, tables and scans (35 min)

### Step 1 — Read with the simple reader
```
python read_docs.py
```
**My real result:** the three pages of `office-agreement-scan.pdf` have **NO TEXT**. Every page is only a picture, so the program can never find an answer there.

### Step 2 — A wrong answer that looks right
```
python ask_docs.py "Can field staff get a second screen?" --simple
```
**My real result:**
```
Answer: Yes, field staff can get a second screen with a maximum price of 250 dollars.
Source: equipment-list.pdf page 1
Quote: Second screen 180 250 Team lead
Check: OK, the quote is on this page
```
Open [equipment-list.pdf](documents/equipment-list.pdf). The field for field staff is **empty**, and 250 dollars is the price for managers. The simple reader lost the empty field, so the AI saw a row of numbers and guessed.

> The check tells you that the quote is on the page. It does **not** tell you that the answer is right.

### Step 3 — Let the AI look at the pages
```
python read_docs.py --ai
```
The model gets the PDF itself, with clear rules: write every page word for word, repeat the column names in every row, and write "empty" for an empty field. You do this once. For my 19 pages it needed about 13,000 tokens.

```
Second screen | Office staff: 180 | Field staff: empty | Managers: 250 | Approval by: Team lead
```

### Step 4 — Ask again
```
python ask_docs.py "Can field staff get a second screen?"
python ask_docs.py "How many parking places do we have?"
```
**My real results:** "Field staff cannot get a second screen because the field for it is empty", and "18 parking places" from page 2 of the scanned agreement.

### Step 5 — The test
```
python test_docs.py --simple
python test_docs.py
```
[questions.csv](questions.csv) has 16 questions with the right answer, file and page.

| Version | My real result |
|---|---|
| Simple reader | **12 of 16**. Three questions about the scan and the empty table field failed |
| The AI reads the pages | **16 of 16** |

One question has no answer in the documents, and both versions said so. This is a small test with clean documents. Your own documents will be more difficult, so write your own questions.

---

## Do you always need RAG?
No. If you have only a few pages, give all of them to the model. In 2024, Anthropic wrote that this works for up to about 200,000 tokens, or 500 pages. RAG helps with thousands of pages, or with many questions every day. There are also ready services, for example Google's File Search.

## If it doesn't work
| Problem | Try this |
|---|---|
| `No module named pypdf` | Install it with the same Python: `python -m pip install pypdf` |
| `No such file ... pages_ai.json` | Run `python read_docs.py --ai` first, or use the file from this folder |
| `A page is missing. Try again.` | Run the command again. For a long PDF, split it into smaller files |
| `Busy or free limit reached` | Just wait. The program tries again after one minute |
| Error with the key | See the table in Lesson 6 |
| A wrong number from a scan | Open the page and compare. The AI can misread old scans |

## Homework
Take one **public** PDF, for example the manual of your washing machine, and ask it five questions. How many answers had the right page number? Write it in the video comments.

## Extra challenge
Put a public PDF with a big table into `documents`, and write five questions about it in `questions.csv` before you run the test.

## Learn more
- [Gemini API: documents](https://aistudio.google.com/docs/document-processing)
- [Gemini API: File Search](https://aistudio.google.com/docs/file-search)
- [pypdf](https://pypi.org/project/pypdf/)
- [The first RAG paper (2020)](https://arxiv.org/abs/2005.11401)
- [Anthropic: Contextual Retrieval (2024)](https://www.anthropic.com/engineering/contextual-retrieval)

**Next · Lesson 12:** Why does RAG give wrong answers? And how to fix them, one by one.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
