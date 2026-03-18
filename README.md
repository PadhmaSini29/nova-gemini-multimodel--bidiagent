# Strands Bidi Voice Agent

Voice agent using [Strands](https://strandsagents.com/) bidirectional streaming with Amazon Nova Sonic and Gemini Live. CLI (audio + text) only.

## Setup

1. **Python 3.12+** and a virtual environment:

   ```bash
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1   # Windows
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   pip install strands-agents-tools PyAudioWPatch
   ```

3. **Environment:** Create a `.env` file with your AWS credentials and region (used by Nova Sonic):

   ```
   AWS_ACCESS_KEY_ID=...
   AWS_SECRET_ACCESS_KEY=...
   AWS_REGION=us-east-1
   ```

## Run

### CLI (voice + text)

Uses microphone and speakers; optional text in the terminal.

```bash
python -m app.main
```

## Project layout

- `app/main.py` – CLI entrypoint
- `app/agent.py` – BidiAgent and tools (calculator, get_weather, greet, stop_conversation)
- `app/model.py` – BidiNovaSonicModel config
- `app/io_channels.py` – Audio and text I/O for CLI
- `app/streamlit_io.py` – (unused) Queue-based I/O previously used by the Streamlit frontend
