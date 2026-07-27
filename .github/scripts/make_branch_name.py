"""Turn the lesson topic from $TOPIC into an ASCII branch slug.

Cyrillic is transliterated to Latin, everything else is reduced to
[a-z0-9-]. Prints the slug, or nothing if the topic has no usable
characters (the workflow treats an empty result as an error).

Can be run locally to preview a name:
    TOPIC="Множественное наследование" python .github/scripts/make_branch_name.py
"""

import os
import re
import unicodedata

# Russian + Ukrainian letters. Keys must be lowercase.
CYRILLIC = {
    "а": "a", "б": "b", "в": "v", "г": "g", "ґ": "g", "д": "d",
    "е": "e", "ё": "e", "є": "ye", "ж": "zh", "з": "z", "и": "i",
    "і": "i", "ї": "yi", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh",
    "щ": "shch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu",
    "я": "ya",
}


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFC", text).strip().lower()
    text = "".join(CYRILLIC.get(char, char) for char in text)
    # Strip accents from any remaining Latin letters (ü -> u, é -> e).
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


if __name__ == "__main__":
    print(slugify(os.environ.get("TOPIC", "")))
