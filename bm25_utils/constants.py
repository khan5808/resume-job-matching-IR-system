# Information Retrieval Project - constants.py

# Imports
import regex as re

# REGEX PATTERNS
URL_RE = re.compile(r"(https?://\S+|www\.\S+)", re.I)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+?1[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]?\d{3}[\s.-]?\d{4}(?!\w)")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0000FE0F\U0000200D]+")
TOKEN_RE = re.compile(r"[a-z][a-z0-9]*")

# COMMON PATTERNS
PROTECTED = [(re.compile(p), r) for p, r in [
    (r"(?<![a-z0-9])c\+\+", " cplusplus "),
    (r"(?<![a-z0-9])c#", " csharp "),
    (r"(?<![a-z0-9])f#", " fsharp "),
    (r"\.net\b", " dotnet "),
    (r"\b([a-z0-9]+)\.js\b", r" \1js "),
    (r"\bci\s*/\s*cd\b", " cicd "),
    (r"\btcp\s*/\s*ip\b", " tcpip "),
    (r"\bfp\s*&\s*a\b", " fpa "),
    (r"\bp\s*&\s*l\b", " pnl "),
    (r"\bm\s*&\s*a\b", " mna "),
]]

# RESUME STOPWORDS
RESUME_STOPWORDS = {
    # placeholders / section headers that appear in nearly every resume
    "company", "name", "city", "state", "summary", "highlights", "experience", "skills", "skill",
    "education", "accomplishments", "qualifications", "responsibilities", "professional",
    "objective", "profile", "career", "overview", "present", "current", "history",
    # dates
    "january", "february", "march", "april", "may", "june", "july", "august", "september",
    "october", "november", "december", "jan", "feb", "mar", "apr", "jun", "jul", "aug",
    "sep", "sept", "oct", "nov", "dec", "month", "year", "date",
    # filler
    "including", "include", "various", "well", "using", "use", "used", "ability", "able",
    "strong", "excellent", "good", "responsible", "etc", "per", "also", "within", "across",
    # company suffixes
    "inc", "llc", "ltd", "corp", "co",
}