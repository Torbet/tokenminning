import re
import string

import tiktoken

_enc = tiktoken.get_encoding("cl100k_base")
_articles = re.compile(r"\b(a|an|the)\b", re.I)
_space = re.compile(r"\s+")
_punct = str.maketrans({char: " " for char in string.punctuation})


class Text:
    def tokens(self, text: str) -> int:
        return len(_enc.encode(text))

    def norm(self, text: str) -> str:
        text = text.casefold().strip()
        text = text.translate(_punct)
        text = _articles.sub(" ", text)
        return _space.sub(" ", text).strip()

    def ok(self, reply: str, answers: list[str]) -> bool:
        got = self.norm(reply)
        return any(got == self.norm(answer) for answer in answers)
