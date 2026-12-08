"""
Sample Data for Sinhala & English NLP Analysis
------------------------------------------------
A collection of ready-to-use sample texts in Sinhala, English, and mixed.
Import the ``SAMPLES`` dictionary or use the ``get_sample()`` helper.

Example:
    from sample_data import SAMPLES, get_sample

    result = analyse_text(SAMPLES["english_simple"])
"""

from __future__ import annotations

SAMPLES: dict[str, str] = {
    # -- English samples --------------------------------------------------
    "english_simple": (
        "Hello world! This is a simple text analysis tool. "
        "It counts words and sentences."
    ),
    "english_paragraph": (
        "Natural Language Processing (NLP) is a field of artificial intelligence. "
        "NLP helps computers understand, interpret, and generate human language. "
        "Today, NLP powers many applications like chatbots, translators, and search engines."
    ),
    "english_short": "Python is fun.",
    "english_question": "How does word frequency work?",
    "english_punctuation": "Wait! What? Really... That's amazing!",

    # -- Sinhala samples --------------------------------------------------
    "sinhala_simple": (
        "මෙය සිංහල පාඨ විශ්ලේෂණයකි. මෙය ඉතා පහසුයි."
    ),
    "sinhala_paragraph": (
        "ස්වාභාවික භාෂා සැකසීම යනු කෘතිම බුද්ධියේ ක්ෂේත්‍රයකි. "
        "ස්වාභාවික භාෂා සැකසීම කම්ප्यूටරවලට මානව භාෂාව තේරුම් ගැනීමට උපකාරී වේ. "
        "අද දිනේ, ස්වාභාවික භාෂා සැකසීම චැට්බොට්, පරිවර්තක සහ සෙවුම් එන්ජින් වැනි අයදුම්පත් බලගන්වයි."
    ),
    "sinhala_short": "සිංහල භාෂාව ලස්සනයි.",
    "sinhala_question": "මෙය කෙසේ ක්‍රියා කරන්නේ?",

    # -- Mixed samples ----------------------------------------------------
    "mixed_simple": "මෙය Hello world! සිංහල සහ English mix එකක්.",
    "mixed_paragraph": (
        "NLP tools help us analyze text. "
        "මෙම මෙවලම් පාඨ විශ්ලේෂණයට උපකාරී වේ. "
        "They count words, sentences, and more!"
    ),
}


def get_sample(name: str) -> str:
    """Return the sample text identified by *name*.

    Raises:
        KeyError: If *name* is not found in SAMPLES.
    """
    return SAMPLES[name]


if __name__ == "__main__":
    print("Available samples:")
    for key in sorted(SAMPLES):
        preview = SAMPLES[key][:60].replace("\n", " ")
        print(f"  {key:25s} → {preview}…")
