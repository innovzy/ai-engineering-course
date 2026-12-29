[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 09 — AI on Your Own Laptop
**Time:** about 60 minutes plus download time · **Cost:** free, no account and no key · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 09 on YouTube](https://youtu.be/Zy4mUSUJw80)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 8
We searched by meaning, and AI wrote an answer from our notes. The text went to an online service. Today the model runs on your own computer.

## What you need
| | Smaller model | Bigger model |
|---|---|---|
| Name | `qwen3.5:0.8b` | `qwen3.5:2b` |
| Download | about 1.3 GB | about 2.7 to 3.1 GB |
| Memory while it runs (my laptop) | about 1.6 GB | about 2.8 GB |
| Licence | Apache 2.0 | Apache 2.0 |

- Windows 10 (22H2) or newer. Ollama is also available for macOS and Linux
- **On a Mac or Linux:** type `python3` where this guide says `python`, and `python3 -m pip` where it says `pip`
- Free disk space: about 2.1 GB for the installer, at least 4 GB for the program, and the space for the models
- Python 3.11 or newer. No extra package is needed for the local models
- **Laptop with 8 GB memory?** Close other programs first, or use only the smaller model for simple questions

---

## Lab 1 (medium) — Install a model and talk to it (25 min)

### Step 1 — Install Ollama
1. Open [ollama.com/download](https://ollama.com/download) and choose **Windows**, **macOS** or **Linux**. On Windows, click the small link **Download manually** to get the normal installer.
2. Run the installer. You don't need an account.
3. Open a **new** terminal and check it:
```
ollama --version
```

**Not enough space on drive C?** Set these before you download a model. The official steps are on the [Ollama page for Windows](https://docs.ollama.com/windows): install in another folder with `OllamaSetup.exe /DIR="d:\some\location"`, and set the variable `OLLAMA_MODELS` to a folder on another drive.

### Step 2 — Download a model and ask
```
ollama pull qwen3.5:0.8b
python local_chat.py "Explain in one sentence what a server is."
```
**My real answer (27 December 2026):**
> A server acts as a central computer that provides services to other computers by storing data and processing requests.

You can also chat in the terminal with `ollama run qwen3.5:0.8b`. This model can think for a long time before it answers. Our Python files switch that off with `"think": False`. In the terminal, add `--think=false`: `ollama run qwen3.5:0.8b --think=false "Your question"`.

### Step 3 — Does it stay on your computer?
Switch off your Wi-Fi, and ask again. The model still answers.

On my laptop I also looked at the network connections while the model was answering. All of them stayed inside the computer (`127.0.0.1`). Ollama says the same in its [FAQ](https://docs.ollama.com/faq): it doesn't see your prompts when you run a model locally.

> **Careful:** Ollama also offers cloud models. Their names contain `cloud`, and your text goes to the internet. Use local models for private text.

### Step 4 — Use it from Python
```
python local_chat.py "Explain in one sentence what a server is."
python local_chat.py "Explain in one sentence what a server is." qwen3.5:2b
```
The program also shows the speed. **My laptop** (AMD Ryzen 7, no separate graphics card): about 18 tokens per second for `qwen3.5:0.8b`, and 11 for `qwen3.5:2b`.

### Three helpful commands
| Command | What it does |
|---|---|
| `ollama list` | Shows your models and their size |
| `ollama ps` | Shows which model is in the memory now |
| `ollama rm qwen3.5:0.8b` | Removes a model |

---

## Lab 2 (complex) — Is it good enough for work? (35 min)

### Step 1 — Five small tasks
```
ollama pull qwen3.5:2b
python compare_models.py qwen3.5:0.8b qwen3.5:2b
```
With the package and key from Lesson 6, you can add the online model: `python compare_models.py qwen3.5:0.8b qwen3.5:2b cloud`

**My real result, each task three times:**

| Model | Correct | Failed |
|---|---|---|
| `qwen3.5:0.8b` | 6 of 15 | Sort, JSON, calculate |
| `qwen3.5:2b` | 12 of 15 | Calculate |
| Online (`gemini-3.5-flash-lite`) | 15 of 15 | – |

Both small models failed the calculation: 40 files in 5 minutes, how long for 120 files? They answered 120 and 60. The right answer is 15.

**The fix:** the prompt said "Answer with the number only", so the model had no space to calculate. Try this:
```
python local_chat.py "A backup copies 40 files in 5 minutes. How many minutes do 120 files need at the same speed? Show your steps."
```
Now both models answered 15. But with "Show your steps, then give the number.", `qwen3.5:0.8b` answered **960**, and `qwen3.5:2b` still answered 15. So always check a very small model.

### Step 2 — Sort 20 tickets
```
python local_sort_v1.py qwen3.5:0.8b
python local_sort_v1.py qwen3.5:2b
```
### Step 3 — Add five examples
Open [local_sort.py](local_sort.py). It has one example for each category, as we learned in Lesson 4.
```
python local_sort.py qwen3.5:0.8b
python local_sort.py qwen3.5:2b
```
### Step 4 — Test with new tickets
```
python local_sort_v1.py qwen3.5:0.8b tickets-fresh.csv my_answers_fresh.csv
python local_sort.py qwen3.5:0.8b tickets-fresh.csv my_answers_fresh.csv
python local_sort.py qwen3.5:2b tickets-fresh.csv my_answers_fresh.csv
```
**My real results:**

| Model | 20 old tickets | Old, with examples | 10 new tickets, before → with examples | 6 hard tickets, before → with examples |
|---|---|---|---|---|
| `qwen3.5:0.8b` | 9 | 17 | 5 → 5 | 2 → 4 |
| `qwen3.5:2b` | 15 | 17 | 8 → 9 | 3 → 5 |
| Online, with the Lesson 6 program | 20 | – | 10 | 6 |

With examples, both small models look the same on the old tickets: 17 of 20. But on new tickets, the examples did not help `qwen3.5:0.8b` at all. **Always test with data that you did not use to improve the prompt.** Ten tickets are also a small test, so use more for real work.

Speed on my laptop: about 4 to 7 seconds for each ticket.

### Step 5 — Read a picture, offline
These small models can also read pictures. The two sample pictures are made up: [error.png](error.png) and [delivery.png](delivery.png).
```
python read_image.py error.png "Which error code is in this picture, and what is the problem? Answer in one sentence."
python read_image.py delivery.png "Which item was not delivered completely, and how many pieces are missing? Answer in one sentence."
```
**My real results with `qwen3.5:2b`:**
> The error code is 0x80070070, indicating insufficient disk space on Drive D.

> The Monitor was not delivered completely, with 2 pieces missing.

`qwen3.5:0.8b` also read both pictures correctly. To try it, add the model name at the end: `python read_image.py error.png "Your question" qwen3.5:0.8b`. The first answer needed about 15 seconds, and the next ones about 5.

These are clean pictures. A photo of a bad printout is much harder, so test your own.

---

## Local or online?
| Local model | Online model |
|---|---|
| Private text | Hard questions |
| No internet | Long documents |
| Simple jobs that you repeat often | When quality matters most |

## Before you use it at work: the licence
Free to download does not always mean free for everything. Read the terms, or ask your legal team.

The Qwen 3.5 models in this lab use the [Apache 2.0 licence](https://www.apache.org/licenses/LICENSE-2.0). It also allows business use, with a few conditions. Other models have their own terms.

## If it doesn't work
| Problem | Try this |
|---|---|
| `ollama` is not recognized | Close the terminal and open a new one |
| `Connection refused` in Python | Start the Ollama app, and wait a few seconds |
| `HTTP Error 404` in Python | The model is not on your computer. Run `ollama pull` with its name |
| Very slow, or the laptop freezes | Close other programs and use `qwen3.5:0.8b` |
| Python waits a long time at the start | The first answer is slow, because the model is loaded into the memory |

## Homework
Give the small model five tasks from your own work. How many are correct? Write your score and your laptop's memory size in the video comments.

## Extra challenge
Write ten more new tickets with your own answers. Then improve the prompt in `local_sort.py` until it is better on the old tickets **and** on your new ones.

**Next · Lesson 10:** Safe AI at work. Hide private data before the AI sees it.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
