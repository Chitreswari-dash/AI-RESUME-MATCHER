import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK resources on first import
for resource in ('punkt', 'punkt_tab', 'stopwords', 'wordnet', 'omw-1.4'):
    nltk.download(resource, quiet=True)


def preprocess_text(text):
    """
    Full NLP preprocessing pipeline:
      1. Lowercase
      2. Remove URLs and email addresses
      3. Strip non-alphabetic characters
      4. Tokenise
      5. Remove stop words
      6. Lemmatise (running → run, developer → developer)

    Returns a single cleaned string ready for TF-IDF.
    """
    # 1. Lowercase
    text = text.lower()

    # 2. Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)

    # 3. Remove emails
    text = re.sub(r'\S+@\S+', '', text)

    # 4. Keep only letters and spaces
    text = re.sub(r'[^a-z\s]', ' ', text)

    # 5. Collapse whitespace
    text = ' '.join(text.split())

    # 6. Tokenise
    tokens = word_tokenize(text)

    # 7. Remove stop words and very short tokens
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in stop_words and len(t) > 2]

    # 8. Lemmatise
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(t) for t in tokens]

    return ' '.join(tokens)
