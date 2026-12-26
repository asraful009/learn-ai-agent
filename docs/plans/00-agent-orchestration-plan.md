# Agent orchestration: step-by-step plan

Date: 2026-12-26

## Goal

Build a small multi-agent system from scratch, to learn context engineering: what each agent sees, and why.

## Design

```
                 Master (splits the goal, checks results)
                                  |
          +-----------------------+-----------------------+
          |                       |                       |
    Research crew           Writing crew            Review crew
    (finds facts)        (drafts the answer)      (checks quality)
          |                       |                       |
          +------- Shared memory: notes, results, task state -------+
```

- **Master (orchestrator):** splits a task into subtasks, picks a crew, checks the results.
- **Crew:** a small team with one job, such as research or writing.
- **Worker:** one agent with a role, a few tools and only the context it needs.
- **Shared memory:** notes and results that pass between agents.

## Implementation steps

We finish and test one step before starting the next.

| Step | Build | Done when |
| --- | --- | --- |
| 0. Setup | Python project and one model API key | A test prompt gets a reply |
| 1. One agent | A loop with one tool | It calls the tool and uses the result |
| 2. Context builder | Role, task, memory and a token limit | You can print exactly what the model sees |
| 3. Master | Splits a goal and sends subtasks to workers | A 2-part goal returns 1 combined answer |
| 4. First crew | Researcher, writer, reviewer | The reviewer can send work back once |
| 5. Shared memory | Save and load notes between agents | The writer uses the researcher's notes |
| 6. Safety and speed | Retries, step limits, parallel workers | A failed tool does not crash the run |
| 7. Logs and tests | Trace each call and score 5 sample tasks | You can see why a run failed |

## Assumptions and open questions

This plan assumes plain Python with no agent framework, so every part stays visible.

- [ ] Does "craws" mean crews (agent teams), crawlers (web readers) or claws (always-on agents)? The plan assumes crews.
- [ ] Which model API will you use?
- [ ] What first task should the system do? The plan assumes research and write a short report.