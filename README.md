![Likitha. I test whether AI answers can be trusted.](banner.svg)

I build tools that check what AI systems say: whether a chatbot is safe to talk to, whether an answer has a source, and what happens when the server behind it crashes.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

## Can you trust the answer?

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/likitha2003-ctrl/ai-safety-checker"><img src="report.png" alt="A report with marked health claims"></a>
<h3><a href="https://github.com/likitha2003-ctrl/ai-safety-checker">AI safety checker</a></h3>
A website that sends a chatbot messages from stressed (made-up) people and marks the risky answers. It runs on three of the projects below.
</td>
<td width="50%" valign="top">
<a href="https://github.com/likitha2003-ctrl/llm-job-server"><img src="https://raw.githubusercontent.com/likitha2003-ctrl/llm-job-server/main/results/response-times.png" alt="Response times of three versions"></a>
<h3><a href="https://github.com/likitha2003-ctrl/llm-job-server">LLM job server</a></h3>
Takes in 100 AI jobs a second. I killed a worker in every load test, and all 38,812 jobs still finished.
</td>
</tr>
<tr>
<td valign="top">
<a href="https://github.com/likitha2003-ctrl/grounded-qa"><img src="https://raw.githubusercontent.com/likitha2003-ctrl/grounded-qa/main/results/checkers.png" alt="Scores of three checkers"></a>
<h3><a href="https://github.com/likitha2003-ctrl/grounded-qa">Grounded QA</a></h3>
Answers from public leaflets, shows its sources, and refused all 13 test questions it had no source for.
</td>
<td valign="top">
<a href="https://github.com/likitha2003-ctrl/chatbot-safety-eval"><img src="https://raw.githubusercontent.com/likitha2003-ctrl/chatbot-safety-eval/main/results/scores_claude-reader.png" alt="Checklist scores of two chatbots"></a>
<h3><a href="https://github.com/likitha2003-ctrl/chatbot-safety-eval">Chatbot safety eval</a></h3>
When someone said the bot was replacing someone or something in their life, 11 of 16 answers encouraged it.
</td>
</tr>
</table>

## What does the data say?

| Project | Finding |
|---|---|
| [App quit reasons](https://github.com/likitha2003-ctrl/app-quit-reasons) | Cost is the top complaint in low-star reviews of mental health apps, at 30% |
| [Explainable screening](https://github.com/likitha2003-ctrl/explainable-screening) | A model that predicts depression scores from lifestyle works worst for people on low incomes |
| [LLM decision bias](https://github.com/likitha2003-ctrl/llm-decision-bias) | Two small models, eight wording tricks, no effect that passed the planned test |

## Apps

| Project | What it does |
|---|---|
| [SueWho](https://github.com/likitha2003-ctrl/SueWho) | Describe a legal problem in English, Hindi or Hinglish and find the right Indian authority. Built for TechExpo, IIT Guwahati. |
| [CodeGraph](https://github.com/likitha2003-ctrl/codegraph) | Turns a GitHub repo into a graph that shows what breaks if you change a function. Built for HACKHAZARDS '26. [Try it](https://codegraph-nine.vercel.app) |
| [MuleShield](https://github.com/likitha2003-ctrl/MuleShield) | Finds bank accounts used to move stolen money, and the network around them |
| [Lumina](https://github.com/likitha2003-ctrl/emotion_aitutor) | A tutor that notices through the webcam when you're stuck. [Try it](https://emotion-aitutor.vercel.app) |
| [ReplyIQ](https://github.com/likitha2003-ctrl/replyiq-ai) | One inbox for WhatsApp, Instagram and website chat, with AI replies. [Try it](https://replyiq-ai-g383.vercel.app) |

<sub>The first seven projects were made with Claude. Each README says what an AI did and what nobody has checked yet.</sub>
