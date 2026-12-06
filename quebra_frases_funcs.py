"""مولّد تلقائياً — مكتبة quebra_frases لـ APL.

مكتبة quebra_frases للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quebra_frases، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUEBRA_FRASES_FUNCS = {
    "كويبرا_فراسيس_تشونكس_جد_سبانس": "quebra_frases.chunks.find_spans",
    "كويبرا_فراسيس_تشونكس_جلب_كومون_تشونكس": "quebra_frases.chunks.get_common_chunks",
    "كويبرا_فراسيس_تشونكس_جلب_ونكومون_تشونكس": "quebra_frases.chunks.get_uncommon_chunks",
    "كويبرا_فراسيس_تشونكس_جلب_يكسكلوسيف_تشونكس": "quebra_frases.chunks.get_exclusive_chunks",
    "كويبرا_فراسيس_تشونكس_مقطع": "quebra_frases.chunks.chunk",
    "كويبرا_فراسيس_تشونكس_مقطع_قائمة": "quebra_frases.chunks.chunk_list",
    "كويبرا_فراسيس_توكينس_جلب_كومون_توكينس": "quebra_frases.tokens.get_common_tokens",
    "كويبرا_فراسيس_توكينس_جلب_ونكومون_توكينس": "quebra_frases.tokens.get_uncommon_tokens",
    "كويبرا_فراسيس_توكينس_جلب_يكسكلوسيف_توكينس": "quebra_frases.tokens.get_exclusive_tokens",
    "كويبرا_فراسيس_توكينيزاتيون_باراجراف_توكينيز": "quebra_frases.tokenization.paragraph_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_جلب_يمبتي_سبانس": "quebra_frases.tokenization.get_empty_spans",
    "كويبرا_فراسيس_توكينيزاتيون_حرف_ينديكسيد_باراجراف_توكينيز": "quebra_frases.tokenization.char_indexed_paragraph_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_حرف_ينديكسيد_سينتينك_توكينيز": "quebra_frases.tokenization.char_indexed_sentence_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_حرف_ينديكسيد_كلمة_توكينيز": "quebra_frases.tokenization.char_indexed_word_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_حرف_ينديكسيد_يمبتي_سباك_توكينيز": "quebra_frases.tokenization.char_indexed_empty_space_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_سبان_ينديكسيد_باراجراف_توكينيز": "quebra_frases.tokenization.span_indexed_paragraph_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_سبان_ينديكسيد_سينتينك_توكينيز": "quebra_frases.tokenization.span_indexed_sentence_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_سبان_ينديكسيد_كلمة_توكينيز": "quebra_frases.tokenization.span_indexed_word_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_سبان_ينديكسيد_يمبتي_سباك_توكينيز": "quebra_frases.tokenization.span_indexed_empty_space_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_سينتينك_توكينيز": "quebra_frases.tokenization.sentence_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_كلمة_توكينيز": "quebra_frases.tokenization.word_tokenize",
    "كويبرا_فراسيس_توكينيزاتيون_يمبتي_سباك_توكينيز": "quebra_frases.tokenization.empty_space_tokenize",
    "كويبرا_فراسيس_قائمة_وتيلس_سطّح": "quebra_frases.list_utils.flatten",
}

QUEBRA_FRASES_CONSTS = {
    "كويبرا_فراسيس_فيرسيون_فيرسيون_ALPHA": "quebra_frases.version.VERSION_ALPHA",
    "كويبرا_فراسيس_فيرسيون_فيرسيون_BUILD": "quebra_frases.version.VERSION_BUILD",
    "كويبرا_فراسيس_فيرسيون_فيرسيون_MAJOR": "quebra_frases.version.VERSION_MAJOR",
    "كويبرا_فراسيس_فيرسيون_فيرسيون_MINOR": "quebra_frases.version.VERSION_MINOR",
}

IMPORT_MODULES = ['quebra_frases', 'quebra_frases.chunks', 'quebra_frases.list_utils', 'quebra_frases.tokenization', 'quebra_frases.tokens', 'quebra_frases.version']
IMPORT_CHECK = r"(?<![\w.])(?:quebra_frases)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUEBRA_FRASES_HELP = [
    "# quebra_frases - مكتبة quebra_frases للغة APL",
]

_QUEBRA_FRASES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quebra_frases_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUEBRA_FRASES_CONSTS:
        return QUEBRA_FRASES_CONSTS[word]
    if word in QUEBRA_FRASES_FUNCS:
        return QUEBRA_FRASES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUEBRA_FRASES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUEBRA_FRASES_TOKEN.sub(_quebra_frases_replace, text)
