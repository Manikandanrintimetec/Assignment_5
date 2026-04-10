from gensim.models import Word2Vec

class Word2VecModel:
    def __init__(self, vector_size, window, min_count, sg=0):
        self.model = None
        self.vector_size = vector_size
        self.window = window
        self.min_count = min_count
        self.sg = sg
        self.is_trained = False

    def train(self, sentences, epochs):
        self.model = Word2Vec(
            sentences=sentences,
            vector_size=self.vector_size,
            window=self.window,
            min_count=self.min_count,
            sg=self.sg,
            epochs=epochs
        )
        self.is_trained = True

    def save_model(self, path):
        self.model.save(path)

    def load_model(self, path):
        self.model = Word2Vec.load(path)
        self.is_trained = True

    def get_similar_words(self, word):
        if word not in self.model.wv:
            return "word not found"
        return self.model.wv.most_similar(word)