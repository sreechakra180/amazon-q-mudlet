# Demo script: Coder Tasks Module

Video: [watch the video](https://sreechakra180.github.io/project-videos/amazon-q-mudlet/) (2:59, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Task status: banana | This module has strict rules for the life of a coding task. But one function skips them all, and accepts any word as a status. |
| 0:08 | Give a task to an AI, and follow it | If an AI agent works for you, you want to know: did it start, is it finished, did it fail? |
| 0:14 | Give a task to an AI, and follow it | This module keeps a list of tasks, and talks to the agent through a web interface. |
| 0:19 | What it can do | These are the main features. Create and follow tasks. Connect to an agent. |
| 0:26 | What it can do | Also: four test files. Runs without a Lua install. |
| 0:31 | Architecture | The developer creates a task in the module. |
| 0:34 | Architecture | A separate part talks to the agent. |
| 0:37 | One run, step by step | Here is one run, step by step. Create a task. Send it to the agent. |
| 0:44 | One run, step by step | Then: ask for the status. Show the result. |
| 0:48 | How the code is organised | The code has 4 main parts: agent interface, tasks, tests and test runner. |
| 0:54 | How the code is organised | The best place to start reading is the first one. Its job: connects to the agent. |
| 1:00 | The life of a task | This small table is the heart. A waiting task can start or fail, but it cannot be finished at once. |
| 1:07 | The life of a task | A finished task stays finished. A failed one may try again. |
| 1:12 | Trying the rules | Jumping to done is refused. That works. |
| 1:16 | Trying the rules | But the general update function has no check. It accepts even a status with the name banana. |
| 1:23 | Talking to the agent | Requests go through a command of the operating system. If one fails, it waits, and tries again. |
| 1:30 | Talking to the agent | The waiting time doubles each time. |
| 1:33 | The bug I repaired | Before, a quote mark in a message could end the text, and start a command. Now each quote mark is made harmless. |
| 1:41 | The tests | There are four test files, and all pass. |
| 1:44 | The tests | But look closely at the first two. |
| 1:47 | A test that tests itself | This file builds its own small agent, and then tests that one. The real code is never loaded. |
| 1:54 | A test that tests itself | So it always passes, even if the real connection is broken. |
| 1:58 | What the design does well | The task list knows nothing about the network. So you can exchange the agent without touching the tasks. |
| 2:05 | What the design does well | And every step writes a log line, which helps you to find a problem later. |
| 2:10 | Where it fits | Lua is a small language inside many programs, for example games and text editors. So this module can live inside them. |
| 2:19 | Size and tools | It is built with Lua and Python. |
| 2:21 | Size and tools | In total, it has about 1,738 lines of code in 21 files, and 4 automated tests. |
| 2:29 | What a reviewer should know | So really, only two of the four files test the module. |
| 2:33 | What a reviewer should know | It was never connected to a real agent. The answers are samples. |
| 2:38 | What a reviewer should know | Tasks are kept in memory. After a restart, the list is empty. |
| 2:43 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:49 | Run it yourself | Its status today: completed, tests pass with sample answers. |
| 2:54 | Closing card | Next: check the general update, and connect a real agent. |

<!-- detailed-video:end -->
