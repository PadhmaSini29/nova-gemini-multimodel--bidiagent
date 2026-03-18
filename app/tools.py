from strands import tool


@tool
def get_weather(location: str) -> str:
    """
    Get weather for a location.
    """

    return f"The weather in {location} is sunny."


@tool
def greet(name: str) -> str:
    return f"Hello {name}! Nice to meet you."