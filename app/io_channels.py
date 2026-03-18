from strands.experimental.bidi.io import BidiAudioIO, BidiTextIO


def get_audio_io():
    return BidiAudioIO()


def get_text_io():
    return BidiTextIO()