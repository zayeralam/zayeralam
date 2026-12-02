<div align="center">
  <h1>Hi, I'm Mohammed Zayer Alam 👋</h1>
  <p><strong>AI Systems & Infrastructure Engineer | Building Deterministic Tooling for Autonomous Agents</strong></p>
  <p><em>Rust • Python • SQLite WAL • AI Agent Runtimes • Open Source</em></p>
</div>

---

### 🚀 About Me
I build low-latency developer infrastructure and runtime guardrails that make AI agents reliable, debuggable, and production-ready. Instead of treating LLM workflows as black boxes, I focus on deterministic execution, local-first observability, and zero-waste replay systems.

---

### 🛠️ Featured Project

#### ⏪ [`rewind-ai`](https://github.com) — *Time-Travel Debugger & Sub-Millisecond Guardrail Runtime for AI Agents*
> **Rewind & fork failed LLM steps locally without burning API credits.**

- **Deterministic Time-Travel Replay:** Records every LLM response and tool call asynchronously into a local **SQLite WAL** so you can inspect, rewind, and fork any failed run from step `N` with an overridden state.
- **Zero Duplicate Token Spend:** Replays cached prefixes directly from local storage (`< 0.5 ms` Python replay interception) and only hits live LLM APIs after the fork point.
- **High-Performance Hybrid Architecture:** Core engine and CLI built in **Rust**, exposed via a **PyO3 SDK** with `< 1 ms` guardrail evaluation overhead.

---

### 🌍 Open Source & Ecosystem
- **Contributor @ [`e2b-dev/awesome-ai-agents`](https://github.com):** Contributing open-source agent debugging and runtime tooling to the E2B autonomous agent ecosystem.

---

### ⚙️ Core Stack & Systems
- **Languages:** Rust, Python, SQL, Java
- **AI & Agent Infrastructure:** Deterministic Replay Engines, Guardrail Runtimes, PyO3 Bindings, E2B Sandboxes
- **Storage & Performance:** SQLite WAL, Sub-millisecond Latency Benchmarking, CLI Tooling

---

<div align="center">
  <img src="https://vercel.app" alt="Zayer's GitHub Stats" height="165" />
  <img src="https://vercel.app" alt="Top Languages" height="165" />
</div>
