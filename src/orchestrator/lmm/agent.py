# pyright: reportUnknownMemberType=false, reportUnknownArgumentType=false
import os
from collections.abc import Callable
from typing import Any, cast

from google import genai
from google.genai import types


class Agent:
  def __init__(
    self,
    tools: list[dict[str, Any]],
    functions: dict[str, Callable[..., Any]],
  ) -> None:
    self.client = genai.Client(
      http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
          attempts=5,
          initial_delay=2,
          http_status_codes=[429, 500, 503, 504],
        )
      )
    )
    self.model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
    self.functions = functions
    declarations = [
      types.FunctionDeclaration(
        name=t["name"],
        description=t["description"],
        parameters_json_schema=t["input_schema"],
      )
      for t in tools
    ]
    self.config = types.GenerateContentConfig(
      tools=[types.Tool(function_declarations=declarations)]
    )

  def _run_tool(self, call: types.FunctionCall) -> types.Part:
    name = call.name or ""
    result: dict[str, Any]
    try:
      func = self.functions.get(name)
      if func is None:
        raise ValueError(f"Unknown tool: {name}")
      result = {"result": func(**(call.args or {}))}
    except Exception as e:  # let the model see the error
      result = {"error": str(e)}
    return types.Part(
      function_response=types.FunctionResponse(
        id=call.id, name=name, response=result
      )
    )

  def ask(self, question: str, max_turns: int = 5) -> str:
    contents: list[types.Content] = [
      types.Content(role="user", parts=[types.Part(text=question)])
    ]

    for _ in range(max_turns):
      response = self.client.models.generate_content(
        model=self.model,
        contents=cast(Any, contents),
        config=self.config,
      )
      calls = response.function_calls
      if not calls:
        return response.text or "No answer returned."

      candidates = response.candidates
      if not candidates or candidates[0].content is None:
        return "No answer returned."

      contents.append(candidates[0].content)
      parts = [self._run_tool(c) for c in calls]
      contents.append(types.Content(role="user", parts=parts))

    return "Stopped: too many tool calls."