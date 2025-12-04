from pdf_reader import read_pdf
from tts_api import text_to_speech

pdf_text = read_pdf("../samples/example.pdf")
text_to_speech(pdf_text)


