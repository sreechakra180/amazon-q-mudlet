# Architecture: Coder Tasks Module

## Overview

Developers want to give a task to an AI agent and follow its progress in the tool they already use. Connects coding tasks with an AI agent, written in Lua.

## Diagram

```mermaid
flowchart LR
  n0["Developer<br/><small>Creates a task</small>"]
  n1["Task module<br/><small>Keeps the state</small>"]
  n2["Agent interface<br/><small>Sends and asks</small>"]
  n3["AI agent<br/><small>Needs a server</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Agent interface | `agent_api` | Connects to the agent |
| Tasks | `coder_tasks_api` | Creates and updates tasks |
| Tests | `tests` | Four test files |
| Test runner | `run_tests.py` | Runs Lua tests from Python |

## Data flow

1. Create a task
2. Send it to the agent
3. Ask for the status
4. Show the result

## Key design decisions

- The interface is separate from the task list
- Tests run on any computer with Python

## Limitations and current status

**Status:** Completed - tests pass with sample answers

- The tests use fixed sample answers
- Not tested with a real agent server or Amazon Q
- Not tested inside Mudlet
- Two of the four test files test their own stand-in and not the real module
- `updateTask` accepts any status, for example "banana"
