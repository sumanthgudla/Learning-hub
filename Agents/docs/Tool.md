In AI Agents, a **Tool is an external function, API, or capability that an LLM can invoke to perform a specific task.**

Think of it this way:

- **LLM = Brain** (understands and makes decisions)
- **Tool = Hands** (performs actions)

An LLM can understand a request, but it cannot independently access your database, send emails, search the internet, or execute Python code unless those capabilities are provided through tools.

## **1. Simple example**

Suppose you ask an AI Agent:

"Find the current weather in Hyderabad."

The LLM understands the request but doesn't necessarily know the current weather.

It can use a weather tool.

**User**

"What's the weather in Hyderabad?"

**LLM**

Decides it needs current weather information.

**Weather Tool**

Calls an external weather API

**Tool Result**

Temperature: 28°C

**LLM Response**

"It's currently 28°C in Hyderabad."

## **2. What are examples of tools?**

| Tool            | What it does                         |
| --------------- | ------------------------------------ |
| Search tool     | Searches the internet                |
| Database tool   | Retrieves customer records           |
| Python tool     | Executes Python code                 |
| Email tool      | Sends emails                         |
| Calculator tool | Performs calculations                |
| File tool       | Reads PDF, Word, Excel               |
| API tool        | Interacts with external applications |

## **3. How do we create a tool in Python?**

A tool is essentially a function that we expose to an LLM.

For example:

```
def add_numbers(a: int, b: int) -> int:    return a + b
```

We can convert this function into an LLM tool.

Using LangChain:

```
from langchain.tools import tool@tooldef add_numbers(a: int, b: int) -> int:    """Add two numbers."""    return a + b
```

Now the LLM can decide when to call `add_numbers`.

## **4. But how does the LLM actually call a tool?**

This is an important concept.

The LLM doesn't directly execute your Python function.

The process is:

1. You provide the LLM with available tool descriptions and schemas.
2. The user asks a question.
3. The LLM decides which tool is required.
4. The LLM returns a structured tool-call request with arguments.
5. Your application executes the corresponding Python function.
6. The result is sent back to the LLM.
7. The LLM generates the final response.

For example:

**LLM generates a tool call**

```
{
  "name": "add_numbers",
  "arguments": {
    "a": 10,
    "b": 20
  }
}
```

**Your application executes**

```
add_numbers(10, 20)
```

**Tool returns**

```
30
```

**LLM responds**

"The answer is 30."

Notice that the LLM decides *what to call*, but your application actually executes the function.

## **5. Tool vs API vs Function**

These concepts are related but not identical.

| Concept  | Meaning                                      |
| -------- | -------------------------------------------- |
| Function | A reusable block of code                     |
| API      | An interface to interact with another system |
| Tool     | A capability exposed to an AI Agent          |

For example:

- You write a Python function called `get_customer()`.
- That function internally calls a CRM API.
- You expose `get_customer()` to the LLM as a tool.

## **6. Important interview point**

**Does an LLM automatically know which tools are available?**

No. We provide tool definitions, including:

- Tool name
- Description
- Input parameters
- Parameter types
- Sometimes output information

The LLM uses these definitions to decide which tool to invoke.

**Next concept to understand:** Tool Calling vs Function Calling.

They are closely related, and understanding the actual request-response cycle will help you understand LangChain, LangGraph, and MCP much more clearly.