"""مولّد تلقائياً — مكتبة ginza لـ APL.

مكتبة ginza للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ginza، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GINZA_FUNCS = {
    "جينزا_افتراضي_اربط_فونك": "ginza.default_join_func",
    "جينزا_افتراضي_موديل_اسم": "ginza.default_model_name",
    "جينزا_اناليزير_اناليزير": "ginza.analyzer.Analyzer",
    "جينزا_اناليزير_اناليزير_اناليز_باتش": "ginza.analyzer.Analyzer.analyze_batch",
    "جينزا_اناليزير_اناليزير_اناليز_سطر": "ginza.analyzer.Analyzer.analyze_line",
    "جينزا_اناليزير_اناليزير_ضبط_نلب": "ginza.analyzer.Analyzer.set_nlp",
    "جينزا_اناليزير_تري_سوداتشي_يمبورت": "ginza.analyzer.try_sudachi_import",
    "جينزا_اناليزير_فورمات_جسون": "ginza.analyzer.format_json",
    "جينزا_اناليزير_فورمات_دوك": "ginza.analyzer.format_doc",
    "جينزا_اناليزير_فورمات_كابوتشا": "ginza.analyzer.format_cabocha",
    "جينزا_اناليزير_فورمات_كونلو": "ginza.analyzer.format_conllu",
    "جينزا_اناليزير_فورمات_ميكاب": "ginza.analyzer.format_mecab",
    "جينزا_اناليزير_كابوتشا_بونسيتو_سطر": "ginza.analyzer.cabocha_bunsetu_line",
    "جينزا_اناليزير_كابوتشا_توكين_سطر": "ginza.analyzer.cabocha_token_line",
    "جينزا_اناليزير_كونلو_توكين_سطر": "ginza.analyzer.conllu_token_line",
    "جينزا_اناليزير_ميكاب_توكين_سطر": "ginza.analyzer.mecab_token_line",
    "جينزا_انسيستورس": "ginza.ancestors",
    "جينزا_بوس": "ginza.pos",
    "جينزا_بوس_2": "ginza.pos_",
    "جينزا_بونسيتو": "ginza.bunsetu",
    "جينزا_بونسيتو_بوسيتيون_نوع": "ginza.bunsetu_position_type",
    "جينزا_بونسيتو_بي_لابيل": "ginza.bunsetu_bi_label",
    "جينزا_بونسيتو_ريكوجنيزير_ألحق_بونسيتو_رأس_ديب_سوفيكس": "ginza.bunsetu_recognizer.append_bunsetu_head_dep_suffix",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_افيلابل": "ginza.bunsetu_recognizer.bunsetu_available",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_بوسيتيون_أنواع": "ginza.bunsetu_recognizer.bunsetu_position_types",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_بي_لابيلس": "ginza.bunsetu_recognizer.bunsetu_bi_labels",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_رأس_توكينس": "ginza.bunsetu_recognizer.bunsetu_head_tokens",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_رأس_قائمة": "ginza.bunsetu_recognizer.bunsetu_head_list",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_ريكوجنيزير": "ginza.bunsetu_recognizer.BunsetuRecognizer",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_سبان": "ginza.bunsetu_recognizer.bunsetu_span",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_سبانس": "ginza.bunsetu_recognizer.bunsetu_spans",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_فراس_سبان": "ginza.bunsetu_recognizer.bunsetu_phrase_span",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_فراس_سبانس": "ginza.bunsetu_recognizer.bunsetu_phrase_spans",
    "جينزا_بونسيتو_ريكوجنيزير_كلاوس_رأس": "ginza.bunsetu_recognizer.clause_head",
    "جينزا_بونسيتو_ريكوجنيزير_كلاوس_رأس_ي": "ginza.bunsetu_recognizer.clause_head_i",
    "جينزا_بونسيتو_ريكوجنيزير_كلاوسيس": "ginza.bunsetu_recognizer.clauses",
    "جينزا_تاج": "ginza.tag",
    "جينزا_تاج_2": "ginza.tag_",
    "جينزا_ترافيرس": "ginza.traverse",
    "جينزا_تشيلدرين": "ginza.children",
    "جينزا_توكين_ي": "ginza.token_i",
    "جينزا_ديب": "ginza.dep",
    "جينزا_ديب_2": "ginza.dep_",
    "جينزا_ديسابل_سينتينسيزير_ديسابل_سينتينسيزير": "ginza.disable_sentencizer.DisableSentencizer",
    "جينزا_ديسابل_سينتينسيزير_ديسابل_سينتينسيزير_إلى_بايتات": "ginza.disable_sentencizer.DisableSentencizer.to_bytes",
    "جينزا_ديسابل_سينتينسيزير_ديسابل_سينتينسيزير_إلى_ديسك": "ginza.disable_sentencizer.DisableSentencizer.to_disk",
    "جينزا_ديسابل_سينتينسيزير_ديسابل_سينتينسيزير_فروم_بايتات": "ginza.disable_sentencizer.DisableSentencizer.from_bytes",
    "جينزا_ديسابل_سينتينسيزير_ديسابل_سينتينسيزير_فروم_ديسك": "ginza.disable_sentencizer.DisableSentencizer.from_disk",
    "جينزا_رأس": "ginza.head",
    "جينزا_ريدينج_فورم": "ginza.reading_form",
    "جينزا_ريغتس": "ginza.rights",
    "جينزا_سوب_توكينس": "ginza.sub_tokens",
    "جينزا_سوب_فراسيس": "ginza.sub_phrases",
    "جينزا_سوبتري": "ginza.subtree",
    "جينزا_ضبط_قسّم_نمط": "ginza.set_split_mode",
    "جينزا_فراس": "ginza.phrase",
    "جينزا_فراسيس": "ginza.phrases",
    "جينزا_فورك_وسينج_نورماليزيد_فورم_اس_ليما": "ginza.force_using_normalized_form_as_lemma",
    "جينزا_كوماند_سطر_شغّل": "ginza.command_line.run",
    "جينزا_كوماند_سطر_شغّل_جينزا": "ginza.command_line.run_ginza",
    "جينزا_كوماند_سطر_شغّل_جينزام": "ginza.command_line.run_ginzame",
    "جينزا_كوماند_سطر_قسّم_نص_ين_بايتات": "ginza.command_line.split_text_in_bytes",
    "جينزا_كوماند_سطر_مين_جينزا": "ginza.command_line.main_ginza",
    "جينزا_كوماند_سطر_مين_جينزام": "ginza.command_line.main_ginzame",
    "جينزا_كومباوند_سبليتير_تاج_إلى_بوس": "ginza.compound_splitter.tag_to_pos",
    "جينزا_كومباوند_سبليتير_تاج_ديب_طبّق": "ginza.compound_splitter.tag_dep_map",
    "جينزا_كومباوند_سبليتير_كومباوند_سبليتير": "ginza.compound_splitter.CompoundSplitter",
    "جينزا_كومباوند_سبليتير_كومباوند_سبليتير_إلى_بايتات": "ginza.compound_splitter.CompoundSplitter.to_bytes",
    "جينزا_كومباوند_سبليتير_كومباوند_سبليتير_إلى_ديسك": "ginza.compound_splitter.CompoundSplitter.to_disk",
    "جينزا_كومباوند_سبليتير_كومباوند_سبليتير_فروم_بايتات": "ginza.compound_splitter.CompoundSplitter.from_bytes",
    "جينزا_كومباوند_سبليتير_كومباوند_سبليتير_فروم_ديسك": "ginza.compound_splitter.CompoundSplitter.from_disk",
    "جينزا_كونجونكتس": "ginza.conjuncts",
    "جينزا_ليفتس": "ginza.lefts",
    "جينزا_ليما": "ginza.lemma",
    "جينزا_ليما_2": "ginza.lemma_",
    "جينزا_ماك_بونسيتو_ريكوجنيزير": "ginza.make_bunsetu_recognizer",
    "جينزا_ماك_ديسابل_سينتينسيزير": "ginza.make_disable_sentencizer",
    "جينزا_ماك_كومباوند_سبليتير": "ginza.make_compound_splitter",
    "جينزا_نص": "ginza.text",
    "جينزا_نص_ويث_وس": "ginza.text_with_ws",
    "جينزا_نورم": "ginza.norm",
    "جينزا_نورم_2": "ginza.norm_",
    "جينزا_هل_إيقاف": "ginza.is_stop",
    "جينزا_هل_بونسيتو_رأس": "ginza.is_bunsetu_head",
    "جينزا_هل_سينت_بدء": "ginza.is_sent_start",
    "جينزا_هل_نوت_إيقاف": "ginza.is_not_stop",
    "جينزا_ورث": "ginza.orth",
    "جينزا_ورث_2": "ginza.orth_",
    "جينزا_ينت_لابيل_ونتونوتيس": "ginza.ent_label_ontonotes",
    "جينزا_ينت_لابيل_ين": "ginza.ent_label_ene",
    "جينزا_ينت_نوع": "ginza.ent_type",
    "جينزا_ينت_نوع_2": "ginza.ent_type_",
    "جينزا_ينت_يوب": "ginza.ent_iob",
    "جينزا_ينت_يوب_2": "ginza.ent_iob_",
    "جينزا_ينفليكتيون": "ginza.inflection",
}

GINZA_CONSTS = {
    "جينزا_MIN_بونسيتو_NUM_IN_كلاوس": "ginza.MIN_BUNSETU_NUM_IN_CLAUSE",
    "جينزا_SEP": "ginza.SEP",
    "جينزا_بونسيتو_HEAD_سوفيكس": "ginza.BUNSETU_HEAD_SUFFIX",
    "جينزا_بونسيتو_ريكوجنيزير_MIN_بونسيتو_NUM_IN_كلاوس": "ginza.bunsetu_recognizer.MIN_BUNSETU_NUM_IN_CLAUSE",
    "جينزا_بونسيتو_ريكوجنيزير_بونسيتو_HEAD_سوفيكس": "ginza.bunsetu_recognizer.BUNSETU_HEAD_SUFFIX",
    "جينزا_كوماند_سطر_MAX_BYTE_طول": "ginza.command_line.MAX_BYTE_LENGTH",
    "جينزا_كوماند_سطر_MINI_BATCH_SIZE": "ginza.command_line.MINI_BATCH_SIZE",
}

IMPORT_MODULES = ['ginza', 'ginza.analyzer', 'ginza.bunsetu_recognizer', 'ginza.command_line', 'ginza.compound_splitter', 'ginza.disable_sentencizer']
IMPORT_CHECK = r"(?<![\w.])(?:ginza)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GINZA_HELP = [
    "# ginza - مكتبة ginza للغة APL",
]

_GINZA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ginza_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GINZA_CONSTS:
        return GINZA_CONSTS[word]
    if word in GINZA_FUNCS:
        return GINZA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GINZA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GINZA_TOKEN.sub(_ginza_replace, text)
