from strands.experimental.bidi.models import BidiNovaSonicModel, BidiGeminiLiveModel
from config.settings import AWS_REGION, GOOGLE_API_KEY


def get_model(model_choice: str = "Nova Sonic"):
    if model_choice == "Gemini Live":
        model = BidiGeminiLiveModel(
            model_id="gemini-2.5-flash-native-audio-preview-09-2025",
            provider_config={
                "audio": {
                    "voice": "Kore",
                },
            },
            client_config={"api_key": GOOGLE_API_KEY},
        )
    else:
        # Default to Nova Sonic
        model = BidiNovaSonicModel(
            model_id="amazon.nova-sonic-v1:0",
            client_config={
                "region": AWS_REGION,
            },
            provider_config={
                "audio": {
                    "voice": "tiffany",
                }
            },
        )

    return model