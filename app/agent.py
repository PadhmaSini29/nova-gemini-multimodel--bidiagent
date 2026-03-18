from strands.experimental.bidi import BidiAgent
from strands.experimental.bidi.tools import stop_conversation
from strands_tools import calculator

from app.model import get_model
from app.tools import get_weather, greet


def create_agent(model_choice: str | None = None):

    model = get_model(model_choice or "Nova Sonic")

    agent = BidiAgent(
        model=model,
        tools=[calculator, get_weather, greet, stop_conversation],
        system_prompt="""
        You are a helpful voice assistant.
        Speak naturally and keep responses short.
        If the user says stop conversation, call stop_conversation.
        """
    )

    return agent