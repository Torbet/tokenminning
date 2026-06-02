from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

from app.cfg import Cfg, cfg

SYSTEM = (
    "You are judging a prompt-minimising game. Answer the user's prompt directly. "
    "Return only the answer, with no explanation, preamble, markdown, or punctuation unless required."
)


class JudgeDown(RuntimeError):
    pass


class Judge:
    def __init__(self, settings: Cfg | None = None) -> None:
        self.settings = settings or cfg()

    async def ask(self, prompt: str) -> str:
        if not self.settings.google_api_key:
            raise JudgeDown("GOOGLE_API_KEY is not set")

        try:
            model_name = self.settings.llm_model.removeprefix("google:")
            model = GoogleModel(
                model_name,
                provider=GoogleProvider(api_key=self.settings.google_api_key),
            )
            agent = Agent(model, system_prompt=SYSTEM)
            result = await agent.run(prompt)
        except Exception as exc:  # pragma: no cover - provider specific
            raise JudgeDown(str(exc)) from exc
        return str(result.output).strip()
