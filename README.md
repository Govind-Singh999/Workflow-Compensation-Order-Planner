# Workflow Compensation Order Planner

**GOVIND AI LABS — Govind Singh Kushwah**

Plan deterministic reverse dependency compensation for completed workflow tasks and identify blocked rollback paths.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. Plans only, never executes compensation. Completed tasks must form a dependency-closed set. A noncompensatable completed task blocks compensation of its prerequisites.

## Research Context and Attribution

- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — previously reported license metadata: MIT; research reference only.
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — previously reported license metadata: MIT; research reference only.
- [n8n-io/n8n](https://github.com/n8n-io/n8n) — previously reported license metadata: NOASSERTION; research reference only.

Independently written with AI assistance; no upstream source, data, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
