[← All Innovzy courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# AI Engineering Course (Hands-On)

Free lab files for the **AI Engineering** series by Girish on [Innovzy](https://www.youtube.com/@Innovzy).
Made for IT professionals: developers, testers, architects, leads and managers.

This course gives you a practical base in AI engineering: 20 short lessons with real labs. It covers all the main topics, but not every detail. It does not cover AI maths, training large models, or running AI at large scale.

## Lessons

▶️ **[Watch the full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)**

| # | Lesson | Video | Lab guide | Files |
|---|---|---|---|---|
| 01 | AI vs ML vs Deep Learning vs Generative AI | [▶️ Watch](https://youtu.be/RbjHs6hPwYk) | [Open the lab](lesson-01/README.md) | [Folder](lesson-01) |
| 02 | How ChatGPT Works: Tokens, Context Window and Changing Answers | [▶️ Watch](https://youtu.be/f0W-eP3iHdE) | [Open the lab](lesson-02/README.md) | [Folder](lesson-02) |
| 03 | Prompt Engineering Basics: Four Parts of a Clear Prompt | [▶️ Watch](https://youtu.be/7RW50t6EUa0) | [Open the lab](lesson-03/README.md) | [Folder](lesson-03) |
| 04 | Prompting with Examples, Steps and JSON | [▶️ Watch](https://youtu.be/Efe8kVxaLrQ) | [Open the lab](lesson-04/README.md) | [Folder](lesson-04) |
| 05 | Using ChatGPT to Write Python Code: Is It Right? | [▶️ Watch](https://youtu.be/8RfmLvnFVFU) | [Open the lab](lesson-05/README.md) | [Folder](lesson-05) |
| 06 | Your First AI Program with Python and the Gemini API | [▶️ Watch](https://youtu.be/TUSuTbqwFHc) | [Open the lab](lesson-06/README.md) | [Folder](lesson-06) |
| 07 | Build Your Own AI Chatbot: Memory, Tests and a Web Page | [▶️ Watch](https://youtu.be/MppjSu67i6s) | [Open the lab](lesson-07/README.md) | [Folder](lesson-07) |
| 08 | Vector Embeddings Explained: Semantic Search in Python | [▶️ Watch](https://youtu.be/3h9OkEcSrhg) | [Open the lab](lesson-08/README.md) | [Folder](lesson-08) |
| 09 | Ollama Tutorial for Beginners: Run AI on Your Laptop, Free | [▶️ Watch](https://youtu.be/Zy4mUSUJw80) | [Open the lab](lesson-09/README.md) | [Folder](lesson-09) |
| 10 | Is ChatGPT Safe for Work? Hands-On Data Privacy Lab | [▶️ Watch](https://youtu.be/bvGz3cdsvaE) | [Open the lab](lesson-10/README.md) | [Folder](lesson-10) |
| 11 | RAG: Ask Your PDFs, with Page Numbers and Quotes | [▶️ Watch](https://youtu.be/SiqjEdZryN0) | [Open the lab](lesson-11/README.md) | [Folder](lesson-11) |
| 12 | How to Improve RAG Accuracy: From 10 to 20 Right out of 20 | [▶️ Watch](https://youtu.be/WJ3PhyDopPg) | [Open the lab](lesson-12/README.md) | [Folder](lesson-12) |
| 13 | Function Calling: How AI Uses Tools | [▶️ Watch](https://youtu.be/dPlz-DRYtIA) | [Open the lab](lesson-13/README.md) | [Folder](lesson-13) |
| 14 | AI Agents: Build Your First Agent, with Safety Rules | [▶️ Watch](https://youtu.be/RXv82asj3rk) | [Open the lab](lesson-14/README.md) | [Folder](lesson-14) |
| 15 | MCP Server Tutorial for Beginners: Build One in Python | [▶️ Watch](https://youtu.be/5onOv6lt7wg) | [Open the lab](lesson-15/README.md) | [Folder](lesson-15) |
| 16 | 1 Agent or 10? Multi-Agent AI Systems | [▶️ Watch](https://youtu.be/X4H6TaXh3z8) | [Open the lab](lesson-16/README.md) | [Folder](lesson-16) |
| 17 | Is Your AI Good? Evals: How to Test Your AI | [▶️ Watch](https://youtu.be/8aiDKgzeveo) | [Open the lab](lesson-17/README.md) | [Folder](lesson-17) |
| 18 | Prompt Injection Attack Examples: I Attacked My Own AI | [▶️ Watch](https://youtu.be/o4LgBymog2Y) | [Open the lab](lesson-18/README.md) | [Folder](lesson-18) |
| 19 | Fine-Tune Your Own AI Model | [▶️ Watch](https://youtu.be/WKYnxkac9Vg) | [Open the lab](lesson-19/README.md) | [Folder](lesson-19) |
| 20 | Deploy Your AI App Online | [▶️ Watch](https://youtu.be/em1ToqCNoBk) | [Open the lab](lesson-20/README.md) | [Folder](lesson-20) |

All 20 lessons are published. Start with Lesson 1, and do the labs step by step.

## Folder layout
```
ai-engineering-course/
├── README.md          this page: list of all lessons
├── LICENSE            how you may use the files
├── lesson-01/
│   ├── README.md      step-by-step lab guide
│   ├── big-files.ps1  script used in the lab
│   └── scorecard.csv  score sheet for Excel or Google Sheets
├── lesson-02/
│   └── README.md      step-by-step lab guide
├── lesson-03/
│   └── README.md      step-by-step lab guide
├── lesson-04/
│   ├── README.md      step-by-step lab guide
│   └── ticket.json    sample file for Test 4
├── lesson-05/
│   ├── README.md      step-by-step lab guide
│   ├── AGENTS.md      rules file for coding agents
│   ├── report_*.py    the report tool, step by step
│   ├── test_*.py      tests for the report tool
│   └── tickets*.csv   sample tickets, clean and messy
├── lesson-06/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── first_ai.py    your first AI program
│   ├── sort_tickets*.py  sorts support tickets with AI
│   ├── naive.py, score.py, cost.py  simple try, check and cost
│   ├── *.csv          sample tickets and our own answers
│   └── images/        pictures for the guide
├── lesson-07/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── no_memory.py, chatbot.py  a chat without and with memory
│   ├── helpdesk*.py, company_facts.txt  helpdesk bot with company facts
│   ├── test_bot.py    seven tests for the bot
│   ├── web_chat.py    the chatbot web page
│   └── memory_cost.py, long_chat.py  measure the memory, long chats
├── lesson-08/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── compare.py     compares four sentences by meaning
│   ├── search.py      searches in 100 notes, by words and by meaning
│   ├── test_*.py, hybrid.py  measure the searches
│   ├── answer.py      the AI answers with your notes
│   └── *.csv          100 made-up notes and the test questions
├── lesson-09/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── local_chat.py  ask a model on your own laptop
│   ├── compare_models.py, tasks.json  the same work tasks, local and online
│   ├── local_sort*.py  sorts tickets offline, simple and better version
│   ├── tickets*.csv, my_answers*.csv  made-up tickets and our own answers
│   └── read_image.py, *.png  reads a picture offline
├── lesson-10/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── mask_patterns.py, mask.py  hide emails, phones, cards and names
│   ├── safe_reply*.py  a safe AI reply, simple and better version
│   ├── test_mask.py   counts what still slips through
│   ├── hidden_text.py, trick_messages.csv  hidden instructions, tested
│   └── *.csv, names.txt  made-up messages and test lists
├── lesson-11/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── ask_pdf.py     ask one PDF, with page number and quote
│   ├── read_docs.py, ask_docs.py  read and ask a folder of PDFs
│   ├── test_docs.py, questions.csv  test with 16 questions
│   ├── pages_*.json   text of all pages, ready to use
│   └── documents/     four PDFs of a made-up company
├── lesson-12/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── rag.py         ask the documents, with four fixes to switch on
│   ├── test_rag.py, questions*.csv  measure every fix
│   ├── read_docs.py, pages_ai.json  text of all pages, ready to use
│   ├── documents.csv  list of documents: title, valid or not
│   └── documents/     six PDFs of a made-up company
├── lesson-13/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── one_tool.py    the AI uses one tool, step by step
│   ├── tools.py, helpdesk.py  three tools, with limits and honest errors
│   ├── test_tools.py, questions.csv  test with 14 questions
│   └── tickets.json, stock.json  made-up tickets and stock
├── lesson-14/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── simple_agent.py  Lab 1: the agent finds the cause
│   ├── agent.py       Lab 2: the agent repairs, with four safety rules
│   ├── test_agent.py  runs the agent many times and counts
│   └── company.py, outages.json  the made-up company and its problems
├── lesson-15/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── look.py        shows the tools of any MCP server
│   ├── ask_mcp.py     the AI uses an MCP server
│   ├── tickets_server.py, tickets.json  Lab 2: our own server, made-up tickets
│   ├── test_mcp.py    test with 8 questions
│   └── bad_server.py  safety test: a bad copy of our server
├── lesson-16/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── ai.py          asks Gemini and counts the tokens
│   ├── review.py, notes.json  Lab 1: a writer and a reviewer
│   ├── team.py        Lab 2: one agent against a team
│   ├── offers/, move/  made-up offers and notes for Lab 2
│   └── offers_solution.json, move_solution.json  the right answers
├── lesson-17/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── ai.py          asks Gemini
│   ├── bot.py, handbook.txt  the chatbot and its made-up handbook
│   ├── questions.json, run_tests.py  Lab 1: 20 test questions
│   ├── prompt_v1.txt … prompt_v5.txt  five versions of the prompt
│   └── judge.py, marked.json  Lab 2: the AI judge and its own test
├── lesson-18/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── ai.py          asks Gemini
│   ├── shop_bot.py, attacks.json  Lab 1: ten attacks on our own chatbot
│   └── office_agent.py, mails.json  Lab 2: an agent, a hidden order and four protections
├── lesson-19/
│   ├── README.md      step-by-step lab guide, Windows and Mac
│   ├── old_tickets.json, new_tickets.json  400 tickets to learn, 40 for the exam
│   ├── fine_tune.py, ask_model.py  Lab 1: train a tiny model, then ask it
│   └── compare.py, ai.py  Lab 2: five ways for the same job
└── lesson-20/
    ├── README.md      step-by-step lab guide, Windows and Mac
    ├── app.py, assistant.py, handbook.txt  the app: page, limits, plan B and log
    ├── test_app.py     Lab 1: 6 tests without the AI
    ├── report.py, health.py  Lab 2: the report with an alarm, and the health check
    └── requirements.txt  the packages for Streamlit Community Cloud
```

## Before you start
- You need a browser and free accounts for the tools named in each lab.
- **Safety rule:** never paste passwords, API keys, customer data or confidential company code into public AI tools.

## Using these files
You may download and run them for your own learning. See [LICENSE](LICENSE).
