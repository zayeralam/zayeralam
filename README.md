# Mohammed Zayer Alam
**Systems & AI Infrastructure Engineer | Founder @ [`rewind-ai`](https://github.com)**

Building low-latency developer infrastructure and deterministic runtime guardrails for production AI agents.

---

### ⏪ Flagship Build: [`rewind-ai`](https://github.com)
> **Time-travel debugger and sub-millisecond guardrail runtime for AI agents.**

Multi-step AI agents fail unpredictably—re-running from Step 1 burns time and API credits. **`rewind-ai`** records every LLM response and tool call asynchronously into a local **SQLite WAL**, letting engineers rewind, fork at step `N`, and replay cached prefixes locally with zero duplicate token billing.

* **Live on PyPI:** `pip install rewind-ai-runtime` ([View Package](https://pypi.org))
* **Sub-Millisecond Replay:** `< 0.5 ms` Python replay interception via Rust + PyO3
* **In-Process Guardrails:** `< 1.0 ms` Rust policy engine blocking path traversal, destructive shell commands, and budget overruns

```bash
pip install rewind-ai-runtime
rewind list
rewind inspect <RUN_ID>
rewind replay <RUN_ID> --fork-step 1 --override '{"action":"search_docs"}'
```

---

### ⚙️ Core Systems & Open Source
* **Languages & Runtimes:** Rust (`PyO3`, `clap`), Python, Embedded SQLite WAL, TypeScript
* **Open-Source Ecosystem:** Contributor to **[`e2b-dev/awesome-ai-agents`](https://github.com)** (PR `#2107`)
* **Website:** [zayeralam.github.io](https://github.io)
