
import json

from openai import OpenAI

from src.config import OPENAI_API_KEY, OPENAI_MODEL

from src.vector_store import search_documents


client = OpenAI(api_key=OPENAI_API_KEY)


tools = [
    {
        "type": "function",
        "name": "search_financial_documents",
        "description": "Search uploaded financial reports.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string"
                }
            },
            "required": ["query"],
            "additionalProperties": False
        },
        "strict": True
    }
]


def run_tool(name, arguments):

    if name == "search_financial_documents":

        return search_documents(
            arguments["query"]
        )

    return {"error": "Unknown tool"}


def ask_agent(question):

    response = client.responses.create(

        model=OPENAI_MODEL,

        instructions="""
        You are FinPilot, a financial research assistant.

        Search uploaded reports when the user asks
        questions about company financial documents.

        Use only retrieved evidence for document-based claims.

        Cite sources using their filename and chunk number.

        If evidence is unavailable, say so.
        Do not invent figures or provide buy/sell advice.
        """,

        input=question,

        tools=tools
    )

    for _ in range(4):

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            break

        outputs = []

        for call in function_calls:

            arguments = json.loads(call.arguments)

            result = run_tool(
                call.name,
                arguments
            )

            outputs.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result)
            })

        response = client.responses.create(

            model=OPENAI_MODEL,

            previous_response_id=response.id,

            input=outputs,

            tools=tools
        )

    return response.output_text
