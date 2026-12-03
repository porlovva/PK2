import nltk
for r in ['gutenberg', 'stopwords', 'wordnet', 'omw-1.4']:
    nltk.download(r, quiet=True)

from nltk.corpus import gutenberg, stopwords, wordnet
from nltk.probability import FreqDist
import string

text = gutenberg.raw('whitman-leaves.txt').lower()
stop = set(stopwords.words('english'))
words = [w.strip(string.punctuation) for w in text.split()]
words = [w for w in words if w and w.isalpha() and w not in stop]

fdist = FreqDist(words)
print("Всего слов после очистки:", len(words))
print("Уникальных слов:", len(fdist))
print("Топ-5 самых частых слов:\n")
for w, f in fdist.most_common(5):
    syn = wordnet.synsets(w)
    print(f"{w} | частота: {f} | значений: {len(syn)}")
    print(f"   первое значение: {syn[0].definition() if syn else '—'}")
