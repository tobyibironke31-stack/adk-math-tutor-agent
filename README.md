# Math Tutor AI Agent (Google ADK)

A beginner-friendly AI agent built with **Google's Agent Development Kit (ADK)** and **Gemini**. It teaches algebra step by step and calls a real Python tool to compute answers instead of guessing.

Built during the **"Beyond Chatbots: Build Your First AI Agent with Google ADK"** hands-on workshop, hosted by GDG on Campus at Towson University (Nov 23, 2026).

## What it does

Ask it to solve an equation of the form `a*x + b = c`. The agent:

1. Receives your request
2. Lets Gemini decide to call the `solve_linear_equation` tool
3. Runs the tool in plain Python (no AI involved in the math)
4. Gets the result back and explains each step like a patient tutor

Example:

```
You:   Solve 2x + 5 = 13 and explain the steps.
Tool:  solve_linear_equation(a=2, b=5, c=13) -> {"status": "success", "x": 4.0}
Agent: 1. Subtract 5 from both sides: 2x = 8
       2. Divide both sides by 2: x = 4
       3. Check: 2(4) + 5 = 13 ✓
```

Edge cases are handled by the tool, not the model. For `0x + 5 = 13`, it returns an error ("No solution") instead of dividing by zero.

## Architecture

```
Student -> ADK Web UI -> ADK runtime (root_agent) <-> Gemini (cloud)
                                  |
                                  v
                     solve_linear_equation (Python)
```

- **Model**: Gemini interprets requests and chooses actions
- **Tools**: a plain Python function with type hints and a docstring (ADK turns it into a tool automatically)
- **Orchestration**: the ADK runtime coordinates tool calls and conversation state

## Project structure

```
my_first_agent/
├── __init__.py
├── agent.py        # model, instruction, tool, root_agent
└── .env.example    # copy to .env and add your own key
```

## Setup

Requires Python 3.11+.

```bash
git clone <your-repo-url>
cd adk-math-tutor-agent

python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install google-adk
adk --version
```

### API key

1. Create a Gemini API key at [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Copy the example env file and paste your key into it:

```bash
cp my_first_agent/.env.example my_first_agent/.env
```

`.env` is git-ignored. **Never commit your key.**

## Run it

From the repository root (the parent of `my_first_agent`):

```bash
adk web --port 8000      # then open http://localhost:8000 and pick my_first_agent
# or
adk run my_first_agent   # terminal chat
```

> If you edit `agent.py`, stop the server (Ctrl+C) and start it again.

## Verify the tool actually ran

A correct answer alone doesn't prove a tool was used. In ADK Web, open the **events/trace** view and click the function call and function response entries. You should see `solve_linear_equation` with `a=2, b=5, c=13` and a response of `{"status": "success", "x": 4.0}`.

### Test cases

| Prompt | Expected tool call | Result |
|---|---|---|
| Solve 2x + 5 = 13 and explain the steps. | `a=2, b=5, c=13` | `x = 4.0` |
| Solve 3x + 7 = 19. | `a=3, b=7, c=19` | `x = 4.0` |
| Solve 0x + 5 = 13. | `a=0, b=5, c=13` | error: no solution |

## Troubleshooting

- **`adk` not recognized**: activate your `.venv` and try again
- **Agent missing in the picker**: run `adk web` from the repo root, not inside `my_first_agent`
- **Model not found**: confirm the model ID on the [Gemini models page](https://ai.google.dev/gemini-api/docs/models), or try `gemini-flash-latest`
- **Tool not called**: check `tools=[solve_linear_equation]` (no parentheses) and the docstring
- **Old behavior after editing**: save, Ctrl+C, then run `adk web` again

## Ideas for next steps

- Add more tools (e.g., a quadratic solver) and let the agent choose between them
- Build multiple cooperating agents (a solver and a quiz writer)
- Write evaluation cases that test behavior across many prompts
- Edit the instruction so the tutor asks you to try the next step before revealing the answer

## Note on production

ADK Web is a development and debugging tool, not a production deployment. Deploying an agent is a separate step with its own security work.

## Resources

- [ADK Python quickstart](https://adk.dev/get-started/python/)
- [ADK agents](https://adk.dev/agents/llm-agents/)
- [Custom function tools](https://adk.dev/tools-custom/function-tools/)
- [Gemini models list](https://ai.google.dev/gemini-api/docs/models)
- [Google Skills: ADK learning path](https://www.skills.google/paths/3545)

## Acknowledgments

Workshop by GDG on Campus, Towson University.
