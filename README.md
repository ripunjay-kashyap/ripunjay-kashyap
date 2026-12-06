<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,60:3A1608,100:FF5A1F&height=190&section=header&text=Ripunjay%20Kashyap&fontSize=46&fontColor=ffffff&fontAlignY=36&desc=ships%20stuff.%20mostly%20works.&descSize=17&descAlignY=58&descAlign=50" width="100%" alt="Ripunjay Kashyap" />

<p align="center">
<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2600&pause=900&color=C9D1D9&center=true&vCenter=true&width=520&lines=ai+%2B+backend+engineer+%C2%B7+bengaluru;voice+ai%3A+stt%2C+tts%2C+self-hosted+models;3x+hackathon+winner;open+to+ai+%2B+backend+roles" alt="typing intro" />
</p>

<p align="center">
hi, i'm ripun. ai + backend engineer in bengaluru.<br>
3x hackathon winner. i build stuff at hackathons and on weekends.<br>
lately it's mostly voice ai: stt, tts, audio models, self-hosted when i can.<br>
most of it has a live demo and zero users. the readmes are good though.
</p>

<p align="center">
<a href="https://www.ripunjaykashyap.dev/"><img src="https://img.shields.io/badge/portfolio-ripunjaykashyap.dev-21262D?style=flat-square&labelColor=0D1117&logo=googlechrome&logoColor=C9D1D9" /></a>
<a href="https://www.linkedin.com/in/ripunjay-kashyap/"><img src="https://img.shields.io/badge/LinkedIn-ripunjay--kashyap-21262D?style=flat-square&labelColor=0D1117&logo=linkedin&logoColor=C9D1D9" /></a>
<a href="https://x.com/RIPtweetz"><img src="https://img.shields.io/badge/X-@RIPtweetz-21262D?style=flat-square&labelColor=0D1117&logo=x&logoColor=C9D1D9" /></a>
<a href="https://doi.org/10.1109/ICISS63372.2025.11076255"><img src="https://img.shields.io/badge/IEEE-ICISS_2025-21262D?style=flat-square&labelColor=0D1117&logo=ieee&logoColor=C9D1D9" /></a>
</p>

---

## right now

- **Open to AI and backend engineering roles.** [LinkedIn](https://www.linkedin.com/in/ripunjay-kashyap/) is the fastest way to reach me.
- Mostly voice and audio AI: STT and TTS pipelines, self-hosted speech models on GPU, and audio analysis. Also multi-agent pipelines, RAG with evals, and the backend plumbing that keeps them from timing out.
- **3x hackathon winner.** A few of the builds are in the table below.
- B.E. Computer Science, Sathyabama Institute of Science and Technology (2021–2025).
- Primary author of an IEEE ICISS 2025 paper on AR/VR campus navigation.

---

## builds

### voice & audio

#### SoundReverse
**Estimates the EQ, compression and gain settings used to master a track.**
[code](https://github.com/ripunjay-kashyap/soundreverse) · [live demo](https://soundreverse.vercel.app/) · [public trace](https://smith.langchain.com/public/58461f05-d106-47c2-93a4-bbf8460f4c2a/r)

<details>
<summary><b>how it works</b></summary>
<br>

```
track ─▶ demucs (4 stems) ─▶ analyst ─▶ critic ─┬─▶ EQ curves, compression, producer notes
                                ▲               │
                                └── fails check ┘  (up to 3x)
```

A LangGraph multi-agent pipeline. The model writes the reasoning; every frequency, ratio and gain comes from a YAML rules engine evaluated in Python. The critic is deterministic: four physical-impossibility checks, and the analyst goes back until it passes. A run takes 70 to 95 seconds, so jobs live on an async Supabase queue instead of inside an HTTP request.

`LangGraph` `Groq` `FastAPI` `Modal` `React 19` `Supabase`
</details>

#### Audio Sonic MCP
**An MCP server that pulls tempo, key, stems and a CLAP embedding from any song. Runs offline, no API keys.**
[code](https://github.com/ripunjay-kashyap/audio-sonic-mcp) · [LobeHub](https://lobehub.com/mcp/ripunjay-kashyap-audio-sonic-mcp)

<details>
<summary><b>how it works</b></summary>
<br>

Demucs stem separation → librosa key and tempo → a LAION CLAP embedding → zero-shot vibe tags. The MCP server and the CLI share one engine. Calls are fire-and-forget, so long inference jobs don't block the calling agent. Without the ML extras installed, it falls back to HPSS and plain feature matrices instead of crashing.

`FastMCP` `PyTorch` `Demucs` `LAION CLAP` `librosa` `Docker`
</details>

#### ZeroTrust Wire
**Listens to a live call, fact-checks claims against the web while they're being said, and talks back with a spoken rebuttal.**
[code](https://github.com/ripunjay-kashyap/zero-trust) · [live demo](https://zero-trust-frontend.vercel.app/)

<details>
<summary><b>how it works</b></summary>
<br>

24 kHz call audio streams in over a WebSocket and is transcribed incrementally. Claims are picked up mid-sentence and checked by three lanes in parallel (market data, live web pages captured with Playwright, entity registries). The rebuttal is voiced by Kokoro-82M, self-hosted on a serverless T4 GPU on Modal, in about 250 ms.

`WebSockets` `Kokoro-82M` `Modal` `Playwright` `TinyFish` `Next.js`
</details>

### agents & retrieval

#### MIMIC
**Six AI personas test a website in parallel and report where they got stuck, with screenshots.**
[code](https://github.com/ripunjay-kashyap/MIMIC) · [live demo](https://mimic-teal-one.vercel.app/)

<details>
<summary><b>how it works</b></summary>
<br>

Each persona (impatient, low digital literacy, power user, cautious, explorer and more) walks the same flow in its own browser, with its own action budget and frustration threshold. Personas can only interact with elements that really exist on the page, and every reported issue links to its screenshot and browser event.

`LangGraph` `Playwright` `FastAPI` `Modal`
</details>

#### Zenic
**A nutrition and exercise assistant that cites its sources and says when it doesn't know.**
[code](https://github.com/ripunjay-kashyap/zenic) · [demo video](https://youtu.be/H_UBmU1cgM8)

<details>
<summary><b>how it works</b></summary>
<br>

Hybrid retrieval over 10,201 passages from NIH ODS, USDA and ISSN material. BM25 candidates are added before the cross-encoder rerank, per-source caps keep any one source from dominating, and when the best rerank score falls under 0.5 it pulls live USDA data instead. BMR and TDEE are computed in Python. RAGAS faithfulness 0.937, context precision 0.911, 53/53 tests passing.

`LangGraph` `Starlette` `Qdrant` `bge-reranker` `Llama 3.3 70B` `RAGAS`
</details>

### hackathon builds

| project | what it does | built at | links |
|:--|:--|:--|:--|
| **VoicePraxis** | turns narrated work videos into robot training labels: word-level transcripts aligned to the video, then the steps and the "why" behind each one | Awign Physical AI Hackathon, Bengaluru · built in one day | [code](https://github.com/ripunjay-kashyap/VoicePraxis) · [live](https://voice-praxis-tau.vercel.app) |
| **Quidly** | a job board where companies put down $5 per applicant and lose it if they don't reply within 72 hours | PayPal AI Hackathon | [code](https://github.com/ripunjay-kashyap/Quidly) · [live](https://quidly-theta.vercel.app) · [video](https://youtu.be/hpFs0qBbj3E) |
| **G-valuate** | one-button check for "digital arrest" scam video calls, built for elderly and first-time smartphone users | PromptWars x Quad Bengaluru | [code](https://github.com/ripunjay-kashyap/G-valuate) · [live](https://g-valuate.vercel.app) |

### other things

| project | what it does | links |
|:--|:--|:--|
| **Alerion** | flood dispatch for a Guwahati scenario: messy reports in, approved volunteer assignments and live rerouting out | [code](https://github.com/ripunjay-kashyap/Alerion) · [live](https://alerion-two.vercel.app) |
| **P6 Resource Allocator** | levels crews and machines across several Primavera P6 construction schedules at once. readme written for civil engineers, not devs | [code](https://github.com/ripunjay-kashyap/PRC) · [live](https://prc-coral.vercel.app) |
| **SHPSv2** | predicts remaining useful life for bridges from sensor data, with SHAP explanations | [code](https://github.com/ripunjay-kashyap/shps-v2) · [live](https://huggingface.co/spaces/Ripunk/shps-v2) |
| **Campus Navigation POC** | web demo of the AR/VR campus navigation app from my IEEE paper | [code](https://github.com/ripunjay-kashyap/campus-navigation-poc) · [live](https://campus-navigation-poc.vercel.app) |
| **user-age-api** | Go REST API where age is computed on read, so it never goes stale | [code](https://github.com/ripunjay-kashyap/user-age-api) |

---

## activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ripunjay-kashyap/ripunjay-kashyap/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ripunjay-kashyap/ripunjay-kashyap/output/snake-light.svg" />
  <img alt="contribution snake" src="https://raw.githubusercontent.com/ripunjay-kashyap/ripunjay-kashyap/output/snake-dark.svg" width="100%" />
</picture>

---

## problems I hit

| problem | fix |
|:--|:--|
| the cross-encoder ranked short nutrient tables below longer text chunks | inject BM25 candidates before reranking |
| librosa can report double or half the real tempo | every tempo includes the engine that measured it |
| a 70–95 s pipeline run exceeds HTTP timeouts | async job queue on Supabase |
| an LLM reviewing another LLM's output | a rule-based critic with four physics checks |

---

## stack

<p align="center">
<a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=py,go,ts,pytorch,tensorflow,fastapi,react,nextjs,tailwind,postgres,supabase,docker,vercel,flutter,linux&perline=15" alt="stack icons" /></a>
</p>

| | |
|:--|:--|
| **voice & audio** | STT: WhisperX · Gemini transcribe · TTS: Kokoro-82M · Qwen TTS · Gemini TTS · HTDemucs · LAION CLAP · librosa · FFmpeg |
| **agents & retrieval** | LangGraph · LangChain · FastMCP · Qdrant · ChromaDB · BM25 · cross-encoder rerank |
| **models** | PyTorch · TensorFlow / Keras · XGBoost · scikit-learn · SHAP · Llama 3.3 · Gemini · Groq |
| **backend & ops** | FastAPI · Fastify · Flask · Starlette · Go · Pydantic v2 · PostgreSQL · Supabase · Docker · Modal |
| **eval** | RAGAS · LangSmith · pytest |
| **front end** | React · Next.js · Tailwind · Vite · Flutter · Mapbox GL JS |

---

<p align="center"><sub>probably at a hackathon this weekend. say hi.</sub></p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FF5A1F,40:3A1608,100:0D1117&height=110&section=footer" width="100%" alt="" />
