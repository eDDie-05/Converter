import os
import tempfile
import unittest
from unittest.mock import patch

from converter2 import text_to_speech_and_play


class TextToSpeechTests(unittest.TestCase):
    @patch("converter2.playsound")
    @patch("converter2.gTTS")
    def test_converts_and_plays_audio(self, mock_gtts, mock_playsound):
        def create_audio_file(filename):
            with open(filename, "wb") as audio_file:
                audio_file.write(b"fake audio")

        mock_gtts.return_value.save.side_effect = create_audio_file

        with patch("converter2.tempfile.NamedTemporaryFile", wraps=tempfile.NamedTemporaryFile) as make_temp:
            text_to_speech_and_play("Hello world", lang="en")

        mock_gtts.assert_called_once_with(text="Hello world", lang="en")
        mock_playsound.assert_called_once()
        audio_path = mock_playsound.call_args.args[0]
        self.assertFalse(os.path.exists(audio_path))
        make_temp.assert_called_once()

    @patch("converter2.gTTS")
    def test_rejects_blank_text(self, mock_gtts):
        with self.assertRaisesRegex(ValueError, "Text cannot be empty"):
            text_to_speech_and_play("   ")

        mock_gtts.assert_not_called()


if __name__ == "__main__":
    unittest.main()
