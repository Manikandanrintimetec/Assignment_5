import nltk
import re

nltk.download('punkt')

class TextCleaner:
    def process(self, text):
        text = text.lower()

        # Remove special characters
        text = re.sub(r'[^a-zA-Z\s]', '', text)

        sentences = nltk.sent_tokenize(text)

        # Tokenize each sentence
        processed = [sentence.split() for sentence in sentences]

        return processed