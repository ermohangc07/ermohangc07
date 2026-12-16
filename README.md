<div align="center">

<img src="./assets/banner.svg" width="100%" alt="Mohan G.C. · Computer Engineer · Agentic AI Builder · Coding & Robotics Instructor"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=2600&pause=900&color=00E5FF&center=true&vCenter=true&width=760&lines=I+build+AI+agents+that+plan%2C+act+and+know+when+to+stop;I+teach+300%2B+students+how+to+think+in+code;Plan+%E2%86%92+Execute+%E2%86%92+Reflect+%E2%86%92+Synthesize+%E2%86%92+Stop;Kathmandu%2C+Nepal+%F0%9F%87%B3%F0%9F%87%B5+%C2%B7+Open+to+AI%2FML+roles" alt="I build AI agents that plan, act and know when to stop"/>
</a>

<br/>

<a href="https://www.linkedin.com/in/ermohangc07"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="https://goal-driven-agent.streamlit.app"><img src="https://img.shields.io/badge/Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live demo"/></a>
<a href="https://mohangc.com.np"><img src="https://img.shields.io/badge/Website-mohangc.com.np-00E5FF?style=for-the-badge&logo=googlechrome&logoColor=080C14" alt="Website"/></a>
<a href="mailto:gcmohan405@gmail.com"><img src="https://img.shields.io/badge/Email-534AB7?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
<img src="https://komarev.com/ghpvc/?username=ermohangc07&style=for-the-badge&color=534AB7&label=PROFILE+VIEWS" alt="Profile views"/>

</div>

<br/>

## 👋 About me

I'm **Mohan G.C.**, a Computer Engineer from Kathmandu, Nepal, who builds **agentic AI systems**: software that doesn't just answer a prompt, but plans a task, executes it step by step, checks its own progress, and knows when to stop.

I also teach. As a Python and robotics instructor at **Bright Future Secondary School**, I guide **300+ students** in grades 8 and 9 from their first line of code to working robots. Explaining hard ideas to 8th and 9th graders made me a better engineer: *make it work, then make it clear.*

<table>
<tr>
<td>🎯 <b>Focus</b></td>
<td>Autonomous agents, RAG, and agent memory</td>
</tr>
<tr>
<td>🔭 <b>Building</b></td>
<td>Agents for research, note-taking and personal knowledge management</td>
</tr>
<tr>
<td>🌱 <b>Exploring</b></td>
<td>Multi-agent orchestration and retrieval-augmented memory</td>
</tr>
<tr>
<td>🎓 <b>Thesis</b></td>
<td>AI-based News Anchoring System</td>
</tr>
<tr>
<td>💼 <b>Looking for</b></td>
<td>AI/ML engineering roles in agentic systems and applied ML</td>
</tr>
</table>

<br/>

## 🧭 Experience

**Python & Robotics Instructor**, Bright Future Secondary School, Kathmandu
- Teach programming and robotics to 300+ students across grades 8 and 9.
- Design hands-on lessons where students build and program real robots.

**Computer Engineering**, Kathmandu, Nepal
- Engineering thesis: **AI-based News Anchoring System**.

**Independent AI engineering**
- Shipped a live, publicly deployed autonomous agent ([Goal-Driven-Agent](https://goal-driven-agent.streamlit.app)) and a family of research, memory and knowledge agents built on Groq's LLaMA 3 inference.

<br/>

## ⚙️ How my agents think

<div align="center">

```mermaid
flowchart LR
    A[🧭 Plan] --> B[⚡ Execute]
    B --> C{🔍 Reflect}
    C -->|Not done| A
    C -->|Done| D[🧩 Synthesize]
    D --> E[✅ Stop]

    style A fill:#EEEDFE,stroke:#534AB7,color:#26215C
    style B fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    style C fill:#FAECE7,stroke:#993C1D,color:#4A1B0C
    style D fill:#E6F1FB,stroke:#185FA5,color:#042C53
    style E fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```

</div>

Every agent I build follows this control loop. **Plan** breaks the goal into steps. **Execute** runs the next step with the right tool. **Reflect** checks progress against the goal and loops back if it isn't met. **Synthesize** compiles the results. **Stop** ends the run, so the agent never keeps spinning after the job is done.

<br/>

## 🚀 Featured projects

<div align="center">

<table>
<tr>
<td width="50%" valign="top">

### 🎯 [Goal-Driven-Agent](https://github.com/ermohangc07/Goal-Driven-Agent)
<a href="https://goal-driven-agent.streamlit.app"><img src="https://img.shields.io/badge/Live_Demo-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Live demo"/></a>

An autonomous agent that takes an open-ended goal and runs the full **Plan → Execute → Reflect → Synthesize → Stop** loop on its own, with no human needed between steps.

<!-- TODO: add a short demo GIF here, for example:
<img src="./assets/goal-driven-agent-demo.gif" width="100%" alt="Goal-Driven-Agent demo"/>
-->

`Python` `Groq` `LLaMA 3` `Streamlit`

</td>
<td width="50%" valign="top">

### 🔬 [Research-Agent](https://github.com/ermohangc07/Research-Agent)

Breaks a research question into sub-questions, gathers and cross-checks information across sources, then writes one answer with its sources.

`Python` `Groq` `LLaMA 3`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧠 [personal-knowledge-agent](https://github.com/ermohangc07/personal-knowledge-agent)

Turns a personal collection of notes and documents into a knowledge base you can query. It retrieves the relevant context before the model answers, instead of relying on the model's memory.

`Python` `RAG`

</td>
<td width="50%" valign="top">

### 💾 [ai-notes-memory](https://github.com/ermohangc07/ai-notes-memory)

A memory layer for note-taking agents. It keeps what was discussed across sessions, so the agent never starts from zero.

`Python` `Agent memory`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📝 [groq-ai-file-editor](https://github.com/ermohangc07/groq-ai-file-editor)

Lets an LLM propose and apply file edits directly, using Groq's low-latency inference for fast local iteration.

`Python` `Groq`

</td>
<td width="50%" valign="top">

### 📄 AI Resume Screening System
![In progress](https://img.shields.io/badge/status-in_progress-FF6B35?style=flat-square)

Screens and ranks resumes against a job description. Next up: ranking many resumes at once, and explaining each score.

<!-- TODO: once the repo is public, turn the title above into a link:
### 📄 [AI Resume Screening System](https://github.com/ermohangc07/REPO_NAME)
-->

`Python` `Streamlit` `Gemini 2.5 Flash`

</td>
</tr>
</table>

</div>

<br/>

## 🛠️ Tech stack

<div align="center">

**Languages & tools**

<img src="https://skillicons.dev/icons?i=python,git,github,githubactions&theme=dark" alt="Python, Git, GitHub, GitHub Actions"/>

**AI & ML**

<img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logoColor=white" alt="Groq"/>
<img src="https://img.shields.io/badge/LLaMA_3-0668E1?style=for-the-badge&logo=meta&logoColor=white" alt="LLaMA 3"/>
<img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/>
<img src="https://img.shields.io/badge/Agentic_AI-3C3489?style=for-the-badge&logoColor=white" alt="Agentic AI"/>
<img src="https://img.shields.io/badge/RAG-1D9E75?style=for-the-badge&logoColor=white" alt="RAG"/>

**Apps & deployment**

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
<img src="https://img.shields.io/badge/Robotics-080C14?style=for-the-badge&logoColor=00E5FF" alt="Robotics"/>

</div>

<br/>

## 📊 GitHub activity

<div align="center">

<img height="165" src="https://github-stats-extended.vercel.app/api?username=ermohangc07&show_icons=true&theme=dark&hide_border=true&bg_color=080C14&title_color=00E5FF&icon_color=00E5FF&text_color=E6F1FB" alt="GitHub stats"/>
<img height="165" src="https://github-stats-extended.vercel.app/api/top-langs?username=ermohangc07&layout=compact&theme=dark&hide_border=true&bg_color=080C14&title_color=00E5FF&text_color=E6F1FB" alt="Top languages"/>

<br/><br/>

<img src="https://raw.githubusercontent.com/ermohangc07/ermohangc07/output/activity-graph.svg" width="90%" alt="Contribution activity graph"/>

<br/><br/>

<img src="https://raw.githubusercontent.com/ermohangc07/ermohangc07/output/github-contribution-grid-snake-dark.svg" width="90%" alt="Contribution snake"/>

</div>

<!--
  The streak card (github-readme-streak-stats.herokuapp.com) was removed because
  its free shared instance is often down and shows a broken image. If you want
  it back, self-host it from github.com/DenverCoder1/github-readme-streak-stats.
  The activity graph and the snake are both generated daily by
  .github/workflows/snake.yml and served from the `output` branch, so they
  don't depend on any third-party image service.
-->

<br/>

<div align="center">

## 🤝 Let's work together

I'm open to **AI engineering, agentic systems and applied ML** roles, and happy to talk about agents, RAG, or teaching kids to code.

<a href="https://www.linkedin.com/in/ermohangc07"><img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Connect on LinkedIn"/></a>
<a href="https://mohangc.com.np"><img src="https://img.shields.io/badge/Visit_my_website-00E5FF?style=for-the-badge&logo=googlechrome&logoColor=080C14" alt="Visit my website"/></a>
<a href="mailto:gcmohan405@gmail.com"><img src="https://img.shields.io/badge/Email_me-534AB7?style=for-the-badge&logo=gmail&logoColor=white" alt="Email me"/></a>
<a href="https://www.tiktok.com/@er.mohangc07"><img src="https://img.shields.io/badge/TikTok-080C14?style=for-the-badge&logo=tiktok&logoColor=00E5FF" alt="TikTok"/></a>

</div>
