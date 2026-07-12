import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from prompts import SYSTEM_PROMPT

from tools.calculator import calculator
from tools.datetime_tool import get_current_datetime
from tools.wikipedia_tool import wikipedia_search

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AI_TOOL_CALLING_AGENT_API_KEY"),
    base_url=os.getenv("AI_TOOL_CALLING_AGENT_BASE_URL")
)

MODEL = os.getenv("AI_TOOL_CALLING_AGENT_MODEL")


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform mathematical calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression."
                    }
                },
                "required": ["expression"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_current_datetime",
            "description": "Returns the current system date and time.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "wikipedia_search",
            "description": "Search Wikipedia for general knowledge.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Topic to search."
                    }
                },
                "required": ["query"]
            }
        }
    }

]


available_functions = {
    "calculator": calculator,
    "get_current_datetime": get_current_datetime,
    "wikipedia_search": wikipedia_search
}

def run_agent(user_query):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
        max_tokens=300,
        temperature=0.2
    )
    message = response.choices[0].message

    if message.tool_calls:

        tool_call = message.tool_calls[0]

        function_name = tool_call.function.name

        arguments = json.loads(tool_call.function.arguments)

        function = available_functions[function_name]

        result = function(**arguments)

        messages.append(message)

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,
                "content": str(result)
            }
        )

        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            max_tokens=300,
            temperature=0.2
        )
   
        return final_response.choices[0].message.content

    return message.content