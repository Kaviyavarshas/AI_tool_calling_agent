# 🤖 AI Tool Calling Agent

An Agentic AI Proof of Concept (POC) that demonstrates native LLM Tool Calling (Function Calling) using the OpenRouter API and the OpenAI-compatible Python SDK.

The agent intelligently decides whether to:

- 🧮 Use the Calculator Tool
- 📅 Use the Date & Time Tool
- 📚 Use the Wikipedia Tool
- 💬 Respond directly using the LLM

---

## Features

- Native Function Calling
- Agentic AI Workflow
- Automatic Tool Selection
- OpenRouter Integration
- Modular Tool Design
- Professional Folder Structure

---

## Project Structure

AI-Tool-Calling-Agent/

├── app.py

├── agent.py

├── prompts.py

├── requirements.txt

├── README.md

├── .env

└── tools/

  ├── __init__.py

  ├── calculator.py

  ├── datetime_tool.py

  └── wikipedia_tool.py

---

## Installation

Clone the repository.

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file from `.env.example`.

Add your OpenRouter API key.

Run:

```bash
python app.py
```

---

## Example

Input

```
Calculate (250*18)+45
```

Output

```
4545
```

---

Input

```
What is today's date?
```

Output

```
Tuesday, 01 July 2026, 10:30:11 AM
```

---

Input

```
Who is Alan Turing?
```

Output

```
Alan Turing was an English mathematician,
computer scientist and cryptanalyst...
```

---

## Technologies

- Python
- OpenRouter
- OpenAI Python SDK
- Function Calling
- Agentic AI

---

## Resume Description

Built an Agentic AI Tool Calling Assistant using OpenRouter and the OpenAI-compatible SDK with native function calling. The assistant autonomously selects and executes tools such as calculator, date/time, and Wikipedia based on user intent before generating the final response.

---

## GitHub Description (≈300 characters)

Built an Agentic AI Tool Calling Assistant using OpenRouter and native function calling. The application dynamically selects calculator, date/time, and Wikipedia tools based on user intent, demonstrating autonomous reasoning, tool orchestration, and LLM-based decision making.