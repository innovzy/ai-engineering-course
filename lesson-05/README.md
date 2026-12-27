[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 5 — AI Writes the Code, You Check the Answer
**Time:** about 40 minutes · **Cost:** free · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 05 on YouTube](https://youtu.be/8RfmLvnFVFU)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 4
Give the AI examples, steps and a fixed format. Then check the result with a tool, not only with your eyes.

## The method
| Step | What you do |
|---|---|
| **1. Ask** | Say what goes in, what comes out, and which rules are important |
| **2. Run** | Never judge the code only by how it looks |
| **3. Check** | Compare the answer with a small example calculated by hand |
| **4. Fix** | Give the exact error or the exact rule, then run it again |

## What you need
- ChatGPT: https://chatgpt.com (a free account is fine)
- Python 3, free from https://www.python.org/downloads/ (on Windows, tick "Add python.exe to PATH" if the installer shows it)
- The two data files from this folder: [tickets.csv](tickets.csv) and [tickets-messy.csv](tickets-messy.csv)

The tickets are made up. Nothing extra to install.

**Set up once**
1. Make a new folder, for example `lab5`. Put both data files in it. (On GitHub, open a file and click the **Download raw file** button.)
2. Open the folder in File Explorer, click the address bar, type `powershell` and press Enter. This is your terminal.
3. Type `python --version`. You should see Python 3. On Mac or Linux, use `python3` in every command.
4. Open a **new temporary chat** in ChatGPT.

---

## Lab 1 (medium) — Build a report tool (12 min)
**The problem:** your manager wants the number of tickets and the average hours for each team.

1. Open `tickets.csv` and calculate one answer by hand. Finance: 4 + 6 = 10 hours, 2 tickets, average **5**.
2. Paste this in ChatGPT:
   ```
   Write a Python script called report.py. It reads a CSV file with the columns ticket_id, team, hours. The file name is given on the command line. For each team, print the number of tickets and the average hours. Use only the Python standard library. Keep it short, with simple comments.
   ```
3. Copy the code into Notepad. **File → Save as**, choose **All files**, name it `report.py`, and save it in your folder.
4. Run it:
   ```
   python report.py tickets.csv
   ```

**My real result (27 December 2026):**
```
Team            Tickets    Average Hours
Finance         2          5.00
HR              2          3.00
IT              2          4.00
```
Finance is 5.00, the same as by hand. My code from this step: [report_step1.py](report_step1.py)

---

## Lab 2 (complex) — Messy data from work (25 min)
Open `tickets-messy.csv`. It has three problems: Finance is written in three ways, ticket T04 has no hours, and T07 is there two times.

**The correct answer, by hand:**
| Team | Tickets | Average hours | Missing hours |
|---|---|---|---|
| Finance | 3 (T01, T03, T05) | (4 + 6 + 5) ÷ 3 = **5.00** | 0 |
| HR | 2 (T02, T06) | (2 + 4) ÷ 2 = **3.00** | 0 |
| IT | 3 (T04, T07, T08) | (3 + 6) ÷ 2 = **4.50** | 1 |

### Step 1 — Run the same tool
```
python report.py tickets-messy.csv
```
The last line of my real result:
```
ValueError: could not convert string to float: ''
```
The tool expected a number, but the hours were empty.

### Step 2 — Only say "fix it"
```
I ran it on another file and got this error: ValueError: could not convert string to float: ''. Fix it and give me the full script.
```
Save the new code as `report.py` and run it again. My real result ([report_step2.py](report_step2.py)):
```
Team            Tickets    Average Hours
Finance         2          4.50
HR              2          3.00
IT              3          4.00
finance         1          6.00
```
No error, but the numbers are **wrong**. Finance is there two times. The IT average is 4.00, but it should be 4.50. IT shows 3 tickets only by luck: T04 was skipped and T07 was counted two times.

### Step 3 — Give the exact rules, and ask for tests
```
It runs now, but the numbers are wrong. Follow these rules. 1: "finance" and " Finance " are the same team. 2: count each ticket_id only once. 3: if hours is empty, still count the ticket, leave it out of the average, and show how many are missing. Put the calculation in a function called make_report(rows). Also write test_report.py with unittest, with one test for each rule.
```
Save both files, `report.py` and `test_report.py`. Then run:
```
python report.py tickets-messy.csv
python -m unittest
```
My real result ([report_step3.py](report_step3.py), [test_report.py](test_report.py)):
```
Team            Tickets    Avg Hours    Missing
finance         3          5.00         0
hr              2          3.00         0
it              3          4.50         1
```
```
Ran 3 tests in 0.001s

OK
```
All the numbers match the answer by hand.

### Step 4 — Add your own test
The AI wrote the code **and** the tests, so both can have the same misunderstanding. Put [test_my_rule.py](test_my_rule.py) in your folder. In this test, ticket T09 moves from HR to IT. It is in the file two times, but it is still one ticket.
```
python -m unittest
```
My real result:
```
FAIL: test_same_ticket_in_two_teams
AssertionError: 2 != 1
FAILED (failures=1)
```
The AI looked for copies only inside each team. Your ChatGPT may write different code, so this test may already pass for you. That is fine.

### Step 5 — Fix it with the exact rule
```
Your 3 tests pass, but my own test fails. Ticket T09 is in HR and also in IT, and it is counted twice. Count each ticket_id once in the whole file, in the first team only. Give me the full report.py. Do not change the tests.
```
Save the new `report.py` and run `python -m unittest` again. My real result ([report_final.py](report_final.py)):
```
Ran 4 tests in 0.002s

OK
```
Run the tool on both data files one last time, and check the numbers again.

---

## The next level — Coding agents (read, 5 min)
A coding agent repeats the four steps by itself: it reads the files, writes the code, runs the tests and fixes errors. Your job is to give clear rules and to check the result.

1. Copy [AGENTS.md](AGENTS.md) into your project folder. It has the rules from this lab. Many coding agents read this file before they start. The format is open: https://agents.md
2. When the agent finishes, open the **diff**. A line with `-` was removed, and a line with `+` is new. This is a part of the real change between [report_step3.py](report_step3.py) and [report_final.py](report_final.py), shortened:
   ```diff
   -   if ticket_id in data["ticket_ids"]:
   -   data["ticket_ids"].add(ticket_id)
   +   if ticket_id in seen_tickets:
   +   seen_tickets.add(ticket_id)
   ```
3. Ask three questions: Did it change only what I asked? Did it touch the tests? Can I explain every new line?
4. Work on a copy, never on the live system.

---

## If it doesn't work
| Problem | Try this |
|---|---|
| `python` is not recognized | Install Python, tick "Add python.exe to PATH", then open a new terminal. Or try `py` instead of `python` |
| `can't open file ... report.py` | The terminal is in another folder, or Notepad saved it as `report.py.txt`. Choose **All files** when you save |
| `No such file or directory: 'tickets.csv'` | Put the data file in the same folder as `report.py` |
| `Ran 0 tests` or `NO TESTS RAN` | The test file name must start with `test`, and it must be in the same folder |
| `cannot import name 'make_report'` | Ask ChatGPT to put the calculation in a function called `make_report(rows)` |
| Your code is stuck | Use my file for that step, and rename it to `report.py` |

## Homework
Add one more problem to `tickets-messy.csv`, for example a negative number or a spelling mistake in a team name. Guess what the tool will do, run it, and write in the video comments what happened.

## Extra challenge
Decide the rule for negative hours. Write a test for it first, see it fail, and then ask the AI to fix the code without changing the test.

## Before you use AI code at work
1. Don't run code that you don't understand. Ask the AI to explain it, line by line.
2. AI can suggest a library that doesn't exist. Check the name on the official site before you install it.
3. Keep a copy of your files before you run anything that can change or delete them.
4. Never paste passwords, API keys, customer data or confidential company code into public AI tools. Follow your company's rules.

For payments, security or customer data, an experienced person must review the code.

## Learn more (official pages)
- [Review AI-generated code (GitHub Docs)](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- [unittest (Python documentation)](https://docs.python.org/3/library/unittest.html)
- [csv (Python documentation)](https://docs.python.org/3/library/csv.html)

**Next · Lesson 6:** Your first AI program. Your own code talks to an AI model.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
