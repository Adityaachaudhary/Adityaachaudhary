<!-- ═══════════════ HEADER ═══════════════ -->
<p align="center">
  <img src="./assets/hero.svg" width="100%" alt="Aditya Prakash Chaudhary — Full-Stack AI Developer"/>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=00D9FF&center=true&vCenter=true&width=720&height=45&lines=Full-Stack+AI+Developer;APIs%2C+databases+%26+background+workers;LLM+integrations+%26+RAG+pipelines;React+%2B+TypeScript+frontends;Based+in+Noida%2C+India" alt="Typing intro"/>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/adityachaudhary28/"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:adityaprakaksh.280102@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://leetcode.com/u/aditya_28/"><img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
  <img src="https://komarev.com/ghpvc/?username=Adityaachaudhary&label=Profile%20views&color=00d9ff&style=for-the-badge" alt="Profile views"/>
</p>

---

## 👋 About me

<img align="right" width="340" src="https://user-images.githubusercontent.com/74038190/229223263-cf2e4b07-2615-4f87-9c38-e37600f8381a.gif" alt="Developer working at a desk"/>

I'm a **full-stack AI developer**. I build the whole product end to end: the database and APIs, the background jobs that keep running when things go wrong, the AI pipelines in the middle, and the interface people actually use.

I care about the unglamorous parts that make AI features dependable in production: retries, idempotency, clear failure states, safe logging and tests.

- 🎓 **B.Tech in Computer Science & Engineering**
- 📍 Noida, India
- 🤝 Open to **full-stack and AI engineering roles**, and freelance work
- ⚡ Ask me about **RAG pipelines, LLM reliability or background job design**

<br clear="right"/>

```ts
const aditya = {
  role: "Full-Stack AI Developer",
  backend: ["FastAPI", "Node / Express", "Hono", "Postgres", "Supabase", "MongoDB"],
  ai: ["LLM integration", "RAG pipelines", "LangChain / LangGraph", "agents", "OCR & vision"],
  frontend: ["React", "Next.js", "TypeScript", "Three.js"],
  currentlyExploring: ["voice agents", "reliable LLM runtimes"],
  motto: "Ship it, then make it unbreakable.",
};
```

| | What I work on |
|---|---|
| ⚙️ **Backend** | REST APIs with FastAPI, Node/Express and Hono · Postgres/Supabase, MongoDB, MySQL, SQLite · auth and row-level security · job queues and workers that survive restarts · edge functions on Cloudflare Workers and Supabase |
| 🧠 **AI & LLMs** | Integrating LLMs (Groq, OpenAI, Gemini, local models via Ollama) · RAG pipelines with embeddings and vector search · agent workflows with LangChain/LangGraph · structured output validation · OCR and computer vision · voice agents |
| 🎨 **Frontend** | React, Next.js and TypeScript · TanStack Query and Zustand · Tailwind · Three.js and AR · Chrome extensions |

---

## 🧩 How I build AI features

```mermaid
flowchart LR
    U([User]) --> FE[React / Next.js UI]
    FE --> API[API layer<br/>FastAPI · Node · Hono]
    API --> GATE{Validation &<br/>policy gate}
    GATE --> RAG[Retrieval<br/>embeddings · vector search]
    RAG --> LLM[LLM<br/>Groq · OpenAI · Ollama]
    LLM --> CHECK{Structured output<br/>check}
    CHECK -->|valid| DB[(Postgres / Supabase)]
    CHECK -->|retry or flag| API
    API -. long jobs .-> Q[[Job queue & workers]]
    Q --> DB
    DB --> FE
```

---

## 🚀 Featured projects

| Project | Area | What it does | Built with |
|---|---|---|---|
| **[Doorstep](https://github.com/Adityaachaudhary/Doorstep)** | Full-stack · AI | AI job-search platform: finds jobs from a user's resume and profile, then drafts outreach emails sent from their own Gmail or tailors the resume and cover letter for a direct apply. Postgres with row-level security, Google and Gmail OAuth, and validated LLM output. | Next.js 16 · Supabase · Postgres · Groq |
| **[OpsDesk](https://github.com/Adityaachaudhary/Ops-Desk)** | Backend · AI | Operations platform for warehousing & logistics: parcel-scanner OCR and computer vision, PF/ESIC payroll compliance checks and daily P&L alerts, each flagging what it is unsure about. SQLite-backed job queue with workers that survive restarts. | Python · FastAPI · SQLite · OpenCV · RapidOCR |
| **[Reliable AI Runtime](https://github.com/Adityaachaudhary/Reliable-AI--Runtime)** | Backend · AI | Runtime for streamed LLM conversations: a policy gate before the model, cancellation, timeouts, provider failure and crash recovery, always ending in exactly one terminal state, with secret-safe logging. | TypeScript · Node · SQLite · Vitest |
| **[RAG Local AI Toolkit](https://github.com/Adityaachaudhary/RAG-LocalLLM)** | AI · Full-stack | Local-first PDF chat built on a RAG pipeline (chunking, embeddings, ChromaDB vector search, streamed answers from Llama 3.2 via Ollama), plus an AI data-analytics tool. | FastAPI · ChromaDB · Ollama · React |

<details>
<summary><b>👉 Click to see 6 more projects</b></summary>
<br/>

| Project | Area | What it does | Built with |
|---|---|---|---|
| **[Hireproof](https://github.com/Adityaachaudhary/Hireproof)** | Full-stack · AI | Turns a job description and company URL into an editable interview-prep kit: scraping and retrieval, then LLM generation of a company brief, question bank, flashcards and study schedule. Includes a batch CLI. | Next.js · Supabase · Groq · Cheerio |
| **[Durable Reminders](https://github.com/Adityaachaudhary/Durable-Reminder)** | Backend | Reminder service that survives restarts, respects time zones and DST, retries delivery and never notifies twice. REST API, CLI and 86 deterministic tests. | TypeScript · Hono · SQLite · Temporal |
| **[Workday Autofill](https://github.com/Adityaachaudhary/workday-automation)** | AI · Automation | Chrome extension that parses a resume with an LLM, maps its fields onto a live Workday application and fills it step by step, with a mandatory human review before submit. | TypeScript · Chrome MV3 · OpenAI / Groq |
| **[Habitly](https://github.com/Adityaachaudhary/Habitly)** | Full-stack · AI | Habit tracker with streaks, 30-day analytics, a social leaderboard and AI coaching. | React · Supabase · Groq · Recharts |
| **[FreeScribe](https://github.com/Adityaachaudhary/scribeFree)** | AI · Frontend | Transcription and translation that runs ML models entirely in the browser using web workers. | React · Web Workers · Transformers.js |
| **[3D Configurator](https://github.com/Adityaachaudhary/3D-configurator)** | Frontend · 3D/AR | Furniture configurator for GLB models: swap fabrics and materials, measure, and place the product in your room with AR. | React · Three.js · TypeScript |

</details>

<p align="right"><a href="https://github.com/Adityaachaudhary?tab=repositories">See all repositories →</a></p>

---

## 🛠️ Tech stack

**⚙️ Backend & data**

<img src="https://skillicons.dev/icons?i=py,fastapi,nodejs,express,ts,java,postgres,supabase,mongodb,mysql,sqlite,firebase,cloudflare&theme=dark" alt="Backend skills"/>

<p>
  <img src="https://img.shields.io/badge/Hono-E36002?style=flat-square&logo=hono&logoColor=white" alt="Hono"/>
  <img src="https://img.shields.io/badge/Cloudflare_Workers-F38020?style=flat-square&logo=cloudflare&logoColor=white" alt="Cloudflare Workers"/>
  <img src="https://img.shields.io/badge/Supabase_Edge_Functions-3FCF8E?style=flat-square&logo=supabase&logoColor=white" alt="Supabase Edge Functions"/>
  <img src="https://img.shields.io/badge/Neo4j-4581C3?style=flat-square&logo=neo4j&logoColor=white" alt="Neo4j"/>
  <img src="https://img.shields.io/badge/REST_APIs-0D1117?style=flat-square" alt="REST APIs"/>
  <img src="https://img.shields.io/badge/Job_queues_%26_workers-0D1117?style=flat-square" alt="Job queues and workers"/>
</p>

**🧠 AI & LLMs**

<p>
  <img src="https://img.shields.io/badge/Groq-F55036?style=flat-square" alt="Groq"/>
  <img src="https://img.shields.io/badge/OpenAI_API-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI API"/>
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/>
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/RAG_pipelines-6E40C9?style=flat-square" alt="RAG pipelines"/>
  <img src="https://img.shields.io/badge/ChromaDB-FF6446?style=flat-square" alt="ChromaDB"/>
  <img src="https://img.shields.io/badge/Embeddings_%26_vector_search-6E40C9?style=flat-square" alt="Embeddings and vector search"/>
  <img src="https://img.shields.io/badge/Transformers.js-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Transformers.js"/>
  <img src="https://img.shields.io/badge/OpenCV_%26_OCR-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV and OCR"/>
  <img src="https://img.shields.io/badge/Voice_agents_(Pipecat)-0D1117?style=flat-square" alt="Voice agents with Pipecat"/>
</p>

**🎨 Frontend**

<img src="https://skillicons.dev/icons?i=react,nextjs,js,tailwind,redux,vite,threejs,html,css,figma&theme=dark" alt="Frontend skills"/>

<p>
  <img src="https://img.shields.io/badge/TanStack_Query-FF4154?style=flat-square&logo=reactquery&logoColor=white" alt="TanStack Query"/>
  <img src="https://img.shields.io/badge/Zustand-433E38?style=flat-square" alt="Zustand"/>
  <img src="https://img.shields.io/badge/Framer_Motion-0055FF?style=flat-square&logo=framer&logoColor=white" alt="Framer Motion"/>
</p>

**🧰 Tools & testing**

<img src="https://skillicons.dev/icons?i=git,github,vscode,postman,vercel,vitest,linux&theme=dark" alt="Tools"/>

---

## 📈 GitHub activity

<p align="center">
  <img src="https://streak-stats.demolab.com/?user=Adityaachaudhary&theme=radical&hide_border=true&background=0D1117&ring=00D9FF&fire=00D9FF&currStreakLabel=00D9FF" width="70%" alt="GitHub streak"/>
</p>

<p align="center">
  <img src="./profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D contribution graph"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Adityaachaudhary/Adityaachaudhary/output/github-snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Adityaachaudhary/Adityaachaudhary/output/github-snake.svg"/>
    <img src="https://raw.githubusercontent.com/Adityaachaudhary/Adityaachaudhary/output/github-snake-dark.svg" alt="Contribution snake"/>
  </picture>
</p>

---

## 📫 Let's talk

I'm happy to chat about full-stack and AI engineering roles, freelance builds, or anything involving backend systems and LLMs.
Reach me on **[LinkedIn](https://www.linkedin.com/in/adityachaudhary28/)** or at **[adityaprakaksh.280102@gmail.com](mailto:adityaprakaksh.280102@gmail.com)**.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:00D9FF,100:0D1117&height=100&section=footer" width="100%" alt=""/>
</p>
