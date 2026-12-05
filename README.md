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





<h2>✨ Featured Projects</h2>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>⏪ <a href="https://github.com/zayeralam/rewind-ai">Rewind AI</a></h3>
      <p><strong>IMPACT</strong> <img src="https://img.shields.io/badge/AI_INFRASTRUCTURE-6D5DFB?style=flat-square" /></p>
      <p><strong>Time-travel debugging for AI agents</strong></p>
      <p>A runtime that records agent execution, enabling developers to inspect, rewind and replay previous steps.</p>
      <p>✦ Execution recording<br/>✦ Rewind and fork<br/>✦ Cached replay</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
        <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" />
        <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
      </p>
      <a href="https://github.com/zayeralam/rewind-ai">
        <img src="https://img.shields.io/badge/★_VIEW_SOURCE-161B22?style=for-the-badge&logo=github&logoColor=white" />
      </a>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ <a href="https://github.com/zayeralam/Relay">Relay</a></h3>
      <p><strong>IMPACT</strong> <img src="https://img.shields.io/badge/WORKFLOW_AUTOMATION-0A8754?style=flat-square" /></p>
      <p><strong>Self-hostable workflow automation platform</strong></p>
      <p>An open-source project exploring visual workflows, integrations and programmable automation.</p>
      <p>✦ Visual workflow editor<br/>✦ Integration ecosystem<br/>✦ Custom workflow logic</p>
      <p>
        <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" />
        <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" />
      </p>
      <a href="https://github.com/zayeralam/Relay">
        <img src="https://img.shields.io/badge/★_VIEW_SOURCE-161B22?style=for-the-badge&logo=github&logoColor=white" />
      </a>
    </td>
  </tr>
</table>
