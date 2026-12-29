[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 20 — Ready for Real Users: Put Your AI App Online
**Time:** about 60 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 20 on YouTube](https://youtu.be/em1ToqCNoBk)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 19
A small model can learn from old examples. But first try a better prompt, then your own documents, and only then fine-tuning.

## The idea: a safety net
| Your app needs | Why? |
|---|---|
| **Limits** | Nobody can use it without end, and nobody can empty your wallet |
| **A plan B** | One day, the AI doesn't answer. The user should read a friendly sentence |
| **A log** | You know what happened |
| **An alarm** | You know it before your users call you |

## What you need
- Python 3.11 or newer, and the key from Lesson 6
- All files from this folder in one folder. The company Blue Lake and its handbook are **made up**
- The packages:
```
python -m pip install -r requirements.txt
```
- **On a Mac or Linux:** type `python3` where this guide says `python`

### Open the files in VS Code
1. On the [GitHub page](https://github.com/innovzy/ai-engineering-course), click on **Code**, and then on **Download ZIP**. Unpack it.
2. In VS Code, click on **File**, **Open Folder**, and choose the folder `lesson-20`. You see the files on the left.
3. Click on **Terminal**, **New Terminal**. Type all commands of this guide there.

> **In the video I type some lines live.** In your files they are already there, so all commands work at once. Do you want to type them, too? In `assistant.py`, delete the three lines of the limit first (they start with `if sum(`). For the plan B, delete everything from `for attempt in (1, 2):` to the end of the file. Then type them again, and save with Ctrl+S (Mac: ⌘+S).

---

## Lab 1 (medium) — A strong assistant (30 min)

### Step 1 — Start the page
```
python -m streamlit run app.py
```
Your browser opens the page. Ask: `How often do I get a new laptop?` Stop the app with `Ctrl+C` in the terminal.

Look at the text under the title: an AI answers here, and it can make mistakes. In the EU, people must be told that they talk to an AI ([AI Act, Article 50](https://artificialintelligenceact.eu/article/50/)).

### Step 2 — Try the limits
Open [assistant.py](assistant.py). These three lines are the limits:
```python
MAX_LETTERS = 300        # one question
MAX_PER_MINUTE = 5       # one user
MAX_PER_DAY = 200        # all users together
```
Ask six questions quickly. The sixth answer is "That was fast! Please wait one minute." The AI didn't even get this question, so it costs nothing.

> **Be honest about this limit:** "one user" means one open browser page. If somebody opens the page again, the counter starts again. That's why the limit for the whole day is so important. A bigger app needs a login.

### Step 3 — Plan B
Look at the function `answer` in [assistant.py](assistant.py):
1. **A time limit:** we wait at most 20 seconds
2. **A second try**, after two seconds
3. **A friendly sentence**, if both fail. The log gets only the kind of the error, not the whole text

Do you want to see it? Set a wrong model name, start the app, and ask a question. Windows: `set MODEL=nothing`. Mac: `export MODEL=nothing`. Later, close the terminal and open a new one.

**My real result:** on my test evening, my free limit was used up and other models were overloaded. Without a plan B, the page showed a long red error. With the plan B, it showed one friendly sentence.

### Step 4 — The log
Open the new file `log.jsonl`. There's one line for every question: time, status, seconds, tokens and dollars. The question itself isn't there. **What you don't save, nobody can steal.**

### Step 5 — Test without the AI
```
python -m unittest -v test_app
```
[test_app.py](test_app.py) uses a fake AI that always answers, and one that always breaks. Six tests in less than one second, and no costs. Run them after every change.

---

## Lab 2 (complex) — Online, and under control (30 min)

### Step 1 — Your files on GitHub
1. On [github.com/new](https://github.com/new), write a name, for example `company-assistant`, and click on **Create repository**
2. Click on **uploading an existing file**, and then on **choose your files**
3. Choose these four files: `app.py`, `assistant.py`, `handbook.txt` and `requirements.txt`
4. Look at the names, and click on **Commit changes**

Your page now looks like [my example](https://github.com/innovzy/company-assistant). Never upload `log.jsonl` or a file with a key. If you use git, [.gitignore](.gitignore) keeps them out.

> **Was your key online, even for one minute?** Delete the key in Google AI Studio, and make a new one. Deleting the file is not enough, because GitHub keeps old versions.

### Step 2 — Deploy on Streamlit Community Cloud
1. Open [share.streamlit.io](https://share.streamlit.io) and sign in
2. Connect Streamlit to GitHub, if it asks for it. Read the permissions first
3. Click on **Create app**, and under "Deploy a public app from GitHub" on **Deploy now**. Choose your repository, the branch `main`, and the file `app.py`
4. Open **Advanced settings**, and choose the Python version
5. In the field **Secrets**, write this line with your own key: `GEMINI_API_KEY = "your key"`
6. Click on **Save**, and then on **Deploy**

These steps are from the [official documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) of December 2026. Buttons can change.

### Step 3 — Good to know
- After 12 hours without visitors, the app goes to sleep. Click on "Yes, get this app back up!"
- **Manage app** (bottom right) shows the log lines
- The file `log.jsonl` can disappear when the app starts again. For a real product, save the log in a database
- Decide who can open the app. A test app is not for the whole world

### Step 4 — Read the rules of your AI provider
For the Gemini API, the [terms](https://ai.google.dev/gemini-api/terms) say (December 2026):
- Users in the European Economic Area, Switzerland or the UK? Then you need the paid plan
- The app must not be for people under 18
- On the free plan, Google may use the texts to improve its products

This is no legal advice. In a company, ask the data protection team.

### Step 5 — The report and the alarm
Ask your app a few questions, and then run:
```
python report.py
```
You see the number of questions, the errors, the time, and what it costs on a paid plan. If there are more than 5% errors, if it's slower than 8 seconds, or more expensive than 50 cents, it says `ALERT`.

### Step 6 — The health check
```
python health.py
```
It asks two questions with answers that we know. Is one answer wrong or too slow? Then it says `PROBLEM`. You can run it every hour with the Task Scheduler (Windows) or `cron` (Mac and Linux).

---

## How do you change a running app?
1. Change **one** thing
2. Run the tests from today, and the 20 questions from Lesson 17
3. Put it online, and look at the report the next day
4. Something is wrong? Go back to the last good version first, and search for the reason later

## Checklist for going online
1. Limits for every user, and for every day
2. A plan B, with one friendly sentence
3. The key is never on GitHub
4. A log without private texts, and an alarm
5. Start with 5 friendly users, and then with 50

## If it doesn't work
| Problem | Try this |
|---|---|
| `No module named streamlit` | Install the packages again (see "What you need") |
| "Sorry, the assistant has a problem" | Open `log.jsonl`. `RateLimitError`: your free limit is used up. `BadRequestError`: check the key. `NotFoundError`: check the model name |
| The page doesn't open by itself | Type `http://localhost:8501` in your browser |
| `The log is empty` | Ask your app a question first |

## Homework
Build your own small app with limits, a plan B, a log and an alarm. What does it do? Tell me in the video comments.

## You did it!
This was the last lesson: from the first prompt to your own app. Build one small app for a real problem, and put it on GitHub without private data. Write down three things: what it does, how you tested it, and what you learned.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
