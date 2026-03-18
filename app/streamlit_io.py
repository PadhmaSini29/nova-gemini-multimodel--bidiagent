"""Queue-based Bidi I/O for Streamlit: feed user messages from the UI and collect assistant text."""

import asyncio
import queue
from typing import Any

from strands.experimental.bidi.types.events import (
    BidiConnectionCloseEvent,
    BidiOutputEvent,
    BidiTextInputEvent,
    BidiTranscriptStreamEvent,
)
from strands.experimental.bidi.types.io import BidiInput, BidiOutput


class StreamlitQueueBidiInput(BidiInput):
    """BidiInput that reads user text from an asyncio.Queue (fed by Streamlit)."""

    def __init__(self, asyncio_queue: asyncio.Queue) -> None:
        self._queue = asyncio_queue

    async def __call__(self) -> BidiTextInputEvent:
        event = await self._queue.get()
        return event


class StreamlitQueueBidiOutput(BidiOutput):
    """BidiOutput that pushes assistant final transcript text into a thread-safe queue for Streamlit."""

    def __init__(self, output_queue: queue.Queue[str | None]) -> None:
        self._queue = output_queue
        self._buffer: list[str] = []

    async def __call__(self, event: BidiOutputEvent) -> None:
        if isinstance(event, BidiConnectionCloseEvent):
            self._flush_buffer()
            self._queue.put(None)
            return
        if isinstance(event, BidiTranscriptStreamEvent):
            role = event.get("role")
            text = event.get("text", "")
            is_final = event.get("is_final", False)
            if role == "assistant":
                if text:
                    self._buffer.append(text)
                if is_final:
                    self._flush_buffer()

    def _flush_buffer(self) -> None:
        if self._buffer:
            self._queue.put("".join(self._buffer))
            self._buffer.clear()
