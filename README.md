# Coder Tasks Module

Connects coding tasks with an AI agent, written in Lua.

<!-- demo:start -->
[![Watch the demo of Coder Tasks Module](https://sreechakra180.github.io/project-videos/amazon-q-mudlet/thumb.jpg)](https://sreechakra180.github.io/project-videos/amazon-q-mudlet/)

**[Watch the video](https://sreechakra180.github.io/project-videos/amazon-q-mudlet/)** (2:59, AI voice) · [Google Drive](https://drive.google.com/file/d/1GWYwkPCAwUrWUG9nYnqCf06CL4laBOLl/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/amazon-q-mudlet/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - tests pass with sample answers
<!-- demo:end -->

## The problem

Developers want to give a task to an AI agent and follow its progress in the tool they already use.

## What it does

- Create and follow tasks
- Connect to an agent
- Four test files
- Runs without a Lua install

## How it works

```mermaid
flowchart LR
    n00["Developer<br/>Creates a task"]
    n10["Task module<br/>Keeps the state"]
    n20["Agent interface<br/>Sends and asks"]
    n30["AI agent<br/>Needs a server"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Agent interface | `agent_api` | Connects to the agent |
| Tasks | `coder_tasks_api` | Creates and updates tasks |
| Tests | `tests` | Four test files |
| Test runner | `run_tests.py` | Runs Lua tests from Python |

## Design decisions

- The interface is separate from the task list
- Tests run on any computer with Python

## Run it

```
pip install lupa
python run_tests.py
```

## Built with

Lua, Python

## Known limits

- The tests use fixed sample answers
- Not tested with a real agent server or Amazon Q
- Not tested inside Mudlet
