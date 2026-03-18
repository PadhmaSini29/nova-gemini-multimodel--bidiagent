import asyncio

from app.agent import create_agent
from app.io_channels import get_audio_io, get_text_io


async def main():
    print("Select a model to use:")
    print("1) Nova Sonic (Amazon)")
    print("2) Gemini Live (Google)")
    choice = input("Enter 1 or 2 [default 1]: ").strip()

    audio_file_path: str | None = None
    video_file_path: str | None = None
    image_file_path: str | None = None

    if choice == "2":
        model_choice = "Gemini Live"

        print("\nGemini Live selected – optional multimodal inputs.")
        audio_file_path_input = input(
            "Enter audio file path for Gemini (or press Enter to skip): "
        ).strip()
        if audio_file_path_input:
            audio_file_path = audio_file_path_input

        video_file_path_input = input(
            "Enter video file path for Gemini (or press Enter to skip): "
        ).strip()
        if video_file_path_input:
            video_file_path = video_file_path_input

        image_file_path_input = input(
            "Enter image file path for Gemini (or press Enter to skip): "
        ).strip()
        if image_file_path_input:
            image_file_path = image_file_path_input

        if any([audio_file_path, video_file_path, image_file_path]):
            print("\nConfigured Gemini Live with:")
            if audio_file_path:
                print(f"- Audio file: {audio_file_path}")
            if video_file_path:
                print(f"- Video file: {video_file_path}")
            if image_file_path:
                print(f"- Image file: {image_file_path}")
        else:
            print(
                "\nNo media file paths provided; continuing with live microphone + CLI text."
            )
    else:
        model_choice = "Nova Sonic"

    agent = create_agent(model_choice=model_choice)

    audio_io = get_audio_io()
    text_io = get_text_io()

    try:
        await agent.run(
            inputs=[audio_io.input()],
            outputs=[audio_io.output(), text_io.output()],
        )
    finally:
        await agent.stop()


if __name__ == "__main__":
    asyncio.run(main())