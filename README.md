📚 Natural Language Processing with NLTK (Python Exercises)

This project demonstrates basic NLP techniques using the Python NLTK library. It includes tokenization, normalization, stemming, lemmatization, stopword removal, frequency analysis, and vocabulary richness calculations on both English and Greek texts.
It also uses the built-in NLTK corpora (text1, text2, text5, text6) and user-defined input sentences.

🧰 Requirements

Before running, ensure NLTK is installed:

pip install nltk


Some datasets will be downloaded automatically. If not, run:

import nltk
nltk.download()
nltk.download('wordnet')
nltk.download('stopwords')

🚀 What the Code Does
📌 1. Vocabulary Richness & Word Frequency

Calculates:

Vocabulary richness of text5 and text6

Frequency & percentage of words such as:

"LAUNCELOT" in text6

"omg", "OMG", "lol" in text5

Words like "Python", "Grail", "sacred" etc.

📊 2. Frequency Distribution

Uses FreqDist() to compute and plot word frequency graphs for:

text1

text6

First 200 words of text2 (before and after cleaning)

🔡 3. Text Normalization

Demonstrates:

Lowercasing

Stemming (PorterStemmer)

Lemmatization (WordNetLemmatizer)

On:

NLTK texts

User-defined English & Greek sentences

✂️ 4. Tokenization Examples

Compares:

split() tokenization

nltk.word_tokenize() tokenization
On English and Greek samples.

🚫 5. Stopword Removal & Cleaning Function

Downloads and prints:

English stopwords

Greek stopwords

Defines and applies a function clean() that removes:

Punctuation

English stopwords

Greek stopwords

📍 Output Summary

The script prints and plots:

Result	Method
Vocabulary richness	len(set(text)) / len(text)
Word frequency & percentage	.count()
Frequency plots	FreqDist().plot()
Tokenization results	split() vs word_tokenize()
Greek/English stopwords	nltk.corpus.stopwords
Cleaned tokens	clean()
Stemmed & lemmatized tokens	PorterStemmer() & WordNetLemmatizer()