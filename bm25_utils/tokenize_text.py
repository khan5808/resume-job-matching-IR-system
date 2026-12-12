# Information Retrieval Project - tokenize_text.py

"""
Similar tokenize functions from Resume_Job_Matching_NB notebook
Creates stopwords based on NLTK, resume, and job posting stopwords
"""

# Imports
import re
import nltk
import unicodedata
from . import constants as const
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# English Stop Words
STOP_NLTK = set(stopwords.words('english'))
STOP_ALL = STOP_NLTK | const.RESUME_STOPWORDS | const.JOB_POSTING_STOPWORDS

# Word Lemmatizer
lemmatizer = WordNetLemmatizer()

# Clean Text Function
def clean_text(text: str) -> str:
    t = unicodedata.normalize('NFKC', text)

    # Substituting regex patterns with spaces (no emojis, urls, etc.)
    t = const.EMOJI_RE.sub(' ', t)
    t = const.URL_RE.sub(' ', t)
    t = const.EMAIL_RE.sub(' ', t)
    t = const.PHONE_RE.sub(' ', t)
    t = t.lower()
    # Keeping the protected regex patterns (e.g. C++ -> cplusplus, Node.js -> nodejs)
    for pat, rep in const.PROTECTED:
        t = pat.sub(rep, t)
    t = re.sub(r"[-/_]", " ", t)
    return re.sub(r"\s+", " ", t).strip()

# Tokenize Text Function
def tokenize_filter(text: str) -> list:
    tokens = []
    for t in word_tokenize(clean_text(text)):
        if not const.TOKEN_RE.fullmatch(t) or len(t) < 2 or t in STOP_ALL:
            continue
        lemma = lemmatizer.lemmatize(lemmatizer.lemmatize(t, "v"))
        if lemma not in STOP_ALL:
            tokens.append(lemma)
    return tokens

# Used during testing, ignore
# def main():
#     sample = "Managed C++/C# & .NET projects 🚀 — contact: jane.doe@mail.com, (555) 123-4567. Built CI/CD pipelines on Node.js; reduced costs by 15%."
#     print(tokenize_filter(sample))
#
# if __name__ == "__main__":
#     main()
