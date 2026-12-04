# ========================
#   Get Node Type Helper
# ========================
from md2pdf.parser.ast import Inline
from md2pdf.parser.tokens import Tokens,TokenType

def tt2node(token_type: TokenType) -> type[Inline] | None:

    '''
    Converts TokenType onto an actual Node object for the ast
    Returns the node class or None if not found
    '''

    for _, ttype, n in Tokens:
        if token_type == ttype:
            return n

    return None

# ========================

# ========================
#   Generate slugs
# ========================

import re
import unicodedata


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")

    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)

    return text.strip("-")

# ========================