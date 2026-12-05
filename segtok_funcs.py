"""مولّد تلقائياً — مكتبة segtok لـ APL.

مكتبة segtok للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية segtok، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEGTOK_FUNCS = {
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير": "segtok.tokenizer_test.TestPossessiveMarker",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_قسّم_ونيكود": "segtok.tokenizer_test.TestPossessiveMarker.test_split_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_قسّم_ويث_س": "segtok.tokenizer_test.TestPossessiveMarker.test_split_with_s",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_قسّم_ويثاوت_س": "segtok.tokenizer_test.TestPossessiveMarker.test_split_without_s",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_مطابقات": "segtok.tokenizer_test.TestPossessiveMarker.test_matches",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_ميسيس": "segtok.tokenizer_test.TestPossessiveMarker.test_misses",
    "سيجتوك_توكينيزير_تيست_تيست_بوسيسيف_ماركير_تيست_ونيكود": "segtok.tokenizer_test.TestPossessiveMarker.test_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_سباك_توكينيزير": "segtok.tokenizer_test.TestSpaceTokenizer",
    "سيجتوك_توكينيزير_تيست_تيست_سباك_توكينيزير_تيست_قسّم": "segtok.tokenizer_test.TestSpaceTokenizer.test_split",
    "سيجتوك_توكينيزير_تيست_تيست_سباك_توكينيزير_تيست_ونيكود": "segtok.tokenizer_test.TestSpaceTokenizer.test_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_سباك_توكينيزير_ضبط_وب": "segtok.tokenizer_test.TestSpaceTokenizer.setUp",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير": "segtok.tokenizer_test.TestSymbolTokenizer",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_تيست_سلاشيس": "segtok.tokenizer_test.TestSymbolTokenizer.test_slashes",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_تيست_سوبيرسكريبت_أرقام": "segtok.tokenizer_test.TestSymbolTokenizer.test_superscript_numbers",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_تيست_قسّم": "segtok.tokenizer_test.TestSymbolTokenizer.test_split",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_تيست_ونيكود": "segtok.tokenizer_test.TestSymbolTokenizer.test_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_تيست_ونيكود_هيفينس": "segtok.tokenizer_test.TestSymbolTokenizer.test_unicode_hyphens",
    "سيجتوك_توكينيزير_تيست_تيست_سيمبول_توكينيزير_ضبط_وب": "segtok.tokenizer_test.TestSymbolTokenizer.setUp",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير": "segtok.tokenizer_test.TestWordTokenizer",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_اسيرت_تيرمينال": "segtok.tokenizer_test.TestWordTokenizer.assert_terminal",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_اسيرت_دانجلينج": "segtok.tokenizer_test.TestWordTokenizer.assert_dangling",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_اسيرت_ينير": "segtok.tokenizer_test.TestWordTokenizer.assert_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_UR_لس": "segtok.tokenizer_test.TestWordTokenizer.test_URLs",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_أرقام": "segtok.tokenizer_test.TestWordTokenizer.test_numbers",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_ابريفياتيد_يليبسيس": "segtok.tokenizer_test.TestWordTokenizer.test_abbreviated_ellipsis",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_ابوستروف_سيمبل": "segtok.tokenizer_test.TestWordTokenizer.test_apostrophe_simple",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_ابوستروف_ونيكود": "segtok.tokenizer_test.TestWordTokenizer.test_apostrophe_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_بوسيسيف_س_اسي_ابوستروف": "segtok.tokenizer_test.TestWordTokenizer.test_possesive_s_ascii_apostrophe",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_تشيميكال_فورمولا": "segtok.tokenizer_test.TestWordTokenizer.test_chemical_formula",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_تشيميكالس_اند_DNA": "segtok.tokenizer_test.TestWordTokenizer.test_chemicals_and_DNA",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_داوبل_دوت": "segtok.tokenizer_test.TestWordTokenizer.test_double_dot",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_دوت_ابو_سينجل_كوت": "segtok.tokenizer_test.TestWordTokenizer.test_dot_apo_single_quote",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_دوت_ينير": "segtok.tokenizer_test.TestWordTokenizer.test_dot_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_دوتس": "segtok.tokenizer_test.TestWordTokenizer.test_dots",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_سبليك_سينتينك_تيرمينال_بدء": "segtok.tokenizer_test.TestWordTokenizer.test_splice_sentence_terminal_start",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_سبليك_سينتينك_تيرمينال_نهاية": "segtok.tokenizer_test.TestWordTokenizer.test_splice_sentence_terminal_end",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_سيميكولون_تيرمينال": "segtok.tokenizer_test.TestWordTokenizer.test_semicolon_terminal",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_سيميكولون_دانجلينج": "segtok.tokenizer_test.TestWordTokenizer.test_semicolon_dangling",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_تيرمينال": "segtok.tokenizer_test.TestWordTokenizer.test_comma_terminal",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_دانجلينج": "segtok.tokenizer_test.TestWordTokenizer.test_comma_dangling",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_دانجلينج_تويك": "segtok.tokenizer_test.TestWordTokenizer.test_comma_dangling_twice",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_دانجلينج_داوبل": "segtok.tokenizer_test.TestWordTokenizer.test_comma_dangling_double",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_كرر": "segtok.tokenizer_test.TestWordTokenizer.test_comma_repeat",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فاصلة_ينير": "segtok.tokenizer_test.TestWordTokenizer.test_comma_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فيسيكال_ونيتس": "segtok.tokenizer_test.TestWordTokenizer.test_physical_units",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فينال_ابريفياتيون": "segtok.tokenizer_test.TestWordTokenizer.test_final_abbreviation",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_فينال_يليبسيس": "segtok.tokenizer_test.TestWordTokenizer.test_final_ellipsis",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_كولون_تيرمينال": "segtok.tokenizer_test.TestWordTokenizer.test_colon_terminal",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_كولون_دانجلينج": "segtok.tokenizer_test.TestWordTokenizer.test_colon_dangling",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_كولون_ينير": "segtok.tokenizer_test.TestWordTokenizer.test_colon_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_تيرمينال": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_terminal",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_دانجلينج": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_dangling",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_دوت_ابوستروف": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_dot_apostrophe",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_كرر": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_repeat",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_لينيبريك": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_linebreak",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_ميكسيد": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_mixed",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_ونيكود": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_هيفين_ينير": "segtok.tokenizer_test.TestWordTokenizer.test_hyphen_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_تيست_يليبسيس_ينير": "segtok.tokenizer_test.TestWordTokenizer.test_ellipsis_inner",
    "سيجتوك_توكينيزير_تيست_تيست_كلمة_توكينيزير_ضبط_وب": "segtok.tokenizer_test.TestWordTokenizer.setUp",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس": "segtok.tokenizer_test.TestContractions",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_قسّم_ريجولار": "segtok.tokenizer_test.TestContractions.test_split_regular",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_قسّم_نوت": "segtok.tokenizer_test.TestContractions.test_split_not",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_قسّم_ونيكود": "segtok.tokenizer_test.TestContractions.test_split_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_مطابقات": "segtok.tokenizer_test.TestContractions.test_matches",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_ميسيس": "segtok.tokenizer_test.TestContractions.test_misses",
    "سيجتوك_توكينيزير_تيست_تيست_كونتراكتيونس_تيست_ونيكود": "segtok.tokenizer_test.TestContractions.test_unicode",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير": "segtok.tokenizer_test.TestWebTokenizer",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_URL": "segtok.tokenizer_test.TestWebTokenizer.test_URL",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_URL_عند_نص_نهاية": "segtok.tokenizer_test.TestWebTokenizer.test_URL_at_string_end",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_URL_ويث_روت_مسار": "segtok.tokenizer_test.TestWebTokenizer.test_URL_with_root_path",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_باد_يميل": "segtok.tokenizer_test.TestWebTokenizer.test_bad_email",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_سينتينك": "segtok.tokenizer_test.TestWebTokenizer.test_sentence",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_لينك": "segtok.tokenizer_test.TestWebTokenizer.test_link",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_ناميد": "segtok.tokenizer_test.TestWebTokenizer.test_named",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_تيست_يميل": "segtok.tokenizer_test.TestWebTokenizer.test_email",
    "سيجتوك_توكينيزير_تيست_تيست_ويب_توكينيزير_ضبط_وب": "segtok.tokenizer_test.TestWebTokenizer.setUp",
    "سيجتوك_توكينيزير_سباك_توكينيزير": "segtok.tokenizer.space_tokenizer",
    "سيجتوك_توكينيزير_سيمبول_توكينيزير": "segtok.tokenizer.symbol_tokenizer",
    "سيجتوك_توكينيزير_قسّم_بوسيسيف_ماركيرس": "segtok.tokenizer.split_possessive_markers",
    "سيجتوك_توكينيزير_قسّم_كونتراكتيونس": "segtok.tokenizer.split_contractions",
    "سيجتوك_توكينيزير_كلمة_توكينيزير": "segtok.tokenizer.word_tokenizer",
    "سيجتوك_توكينيزير_مين": "segtok.tokenizer.main",
    "سيجتوك_توكينيزير_ويب_توكينيزير": "segtok.tokenizer.web_tokenizer",
    "سيجتوك_سيجمينتير_إلى_ونيكس_لينيبريكس": "segtok.segmenter.to_unix_linebreaks",
    "سيجتوك_سيجمينتير_تيست_تيست_إلى_ونيكس_لينيبريك": "segtok.segmenter_test.TestToUnixLinebreak",
    "سيجتوك_سيجمينتير_تيست_تيست_إلى_ونيكس_لينيبريك_تيست_فونكتيون": "segtok.segmenter_test.TestToUnixLinebreak.test_function",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير": "segtok.segmenter_test.TestSentenceSegmenter",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_NON_UNIX_لينيبريك_سيرتش": "segtok.segmenter_test.TestSentenceSegmenter.test_NON_UNIX_LINEBREAK_search",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_NON_UNIX_لينيبريك_ميسيس": "segtok.segmenter_test.TestSentenceSegmenter.test_NON_UNIX_LINEBREAK_misses",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ابريفياتيونس_ابريفس": "segtok.segmenter_test.TestSentenceSegmenter.test_ABBREVIATIONS_abbrevs",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ابريفياتيونس_اسم_ور_براكيت": "segtok.segmenter_test.TestSentenceSegmenter.test_ABBREVIATIONS_name_or_bracket",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ابريفياتيونس_سينجل_حرف": "segtok.segmenter_test.TestSentenceSegmenter.test_ABBREVIATIONS_single_char",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ابريفياتيونس_يجنور": "segtok.segmenter_test.TestSentenceSegmenter.test_ABBREVIATIONS_ignore",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_الفا_عناصر": "segtok.segmenter_test.TestSentenceSegmenter.test_alpha_items",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_اوثور_قائمة": "segtok.segmenter_test.TestSentenceSegmenter.test_author_list",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_بارينثيسيس": "segtok.segmenter_test.TestSentenceSegmenter.test_parenthesis",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_بارينثيسيس_ويث_سينتينسيس": "segtok.segmenter_test.TestSentenceSegmenter.test_parenthesis_with_sentences",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ريجيكس": "segtok.segmenter_test.TestSentenceSegmenter.test_regex",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ريوريت": "segtok.segmenter_test.TestSentenceSegmenter.test_rewrite",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_سبيسيس_ناميس": "segtok.segmenter_test.TestSentenceSegmenter.test_species_names",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_سبيسيس_ناميس_تاوغ": "segtok.segmenter_test.TestSentenceSegmenter.test_species_names_tough",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_سيمبل_كاس": "segtok.segmenter_test.TestSentenceSegmenter.test_simple_case",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_كونتينواتيونس": "segtok.segmenter_test.TestSentenceSegmenter.test_continuations",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_كونتينواتيونس_ديتيكتيد": "segtok.segmenter_test.TestSentenceSegmenter.test_CONTINUATIONS_detected",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_كونتينواتيونس_يجنوريد": "segtok.segmenter_test.TestSentenceSegmenter.test_CONTINUATIONS_ignored",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_لونج_براكيت_ابيرفاتيون": "segtok.segmenter_test.TestSentenceSegmenter.test_long_bracket_abbervation",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_لينيبريك": "segtok.segmenter_test.TestSentenceSegmenter.test_linebreak",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_لينيبريك_2": "segtok.segmenter_test.TestSentenceSegmenter.test_linebreak2",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_مولتيلين": "segtok.segmenter_test.TestSentenceSegmenter.test_multiline",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ميدل_اسم_ينيتيالس": "segtok.segmenter_test.TestSentenceSegmenter.test_middle_name_initials",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ناميس": "segtok.segmenter_test.TestSentenceSegmenter.test_names",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_نيولين": "segtok.segmenter_test.TestSentenceSegmenter.test_newline",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ونكلوسيد_براكيتس": "segtok.segmenter_test.TestSentenceSegmenter.test_unclosed_brackets",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_ينير_ناميس": "segtok.segmenter_test.TestSentenceSegmenter.test_inner_names",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_تيست_يوروبين_داتيس": "segtok.segmenter_test.TestSentenceSegmenter.test_european_dates",
    "سيجتوك_سيجمينتير_تيست_تيست_سينتينك_سيجمينتير_ضبط_وب": "segtok.segmenter_test.TestSentenceSegmenter.setUp",
    "سيجتوك_سيجمينتير_ريوريت_سطر_سيباراتورس": "segtok.segmenter.rewrite_line_separators",
    "سيجتوك_سيجمينتير_قسّم_سينجل": "segtok.segmenter.split_single",
    "سيجتوك_سيجمينتير_قسّم_مولتي": "segtok.segmenter.split_multi",
    "سيجتوك_سيجمينتير_قسّم_نيولين": "segtok.segmenter.split_newline",
    "سيجتوك_سيجمينتير_مين": "segtok.segmenter.main",
}

SEGTOK_CONSTS = {
    "سيجتوك_توكينيزير_ALNUM": "segtok.tokenizer.ALNUM",
    "سيجتوك_توكينيزير_POWER": "segtok.tokenizer.POWER",
    "سيجتوك_توكينيزير_SPACE": "segtok.tokenizer.SPACE",
    "سيجتوك_توكينيزير_ابوستروف": "segtok.tokenizer.APOSTROPHE",
    "سيجتوك_توكينيزير_ابوستروفيس": "segtok.tokenizer.APOSTROPHES",
    "سيجتوك_توكينيزير_رقم": "segtok.tokenizer.NUMBER",
    "سيجتوك_توكينيزير_سوبديجيت": "segtok.tokenizer.SUBDIGIT",
    "سيجتوك_توكينيزير_سينتينك_تيرمينالس": "segtok.tokenizer.SENTENCE_TERMINALS",
    "سيجتوك_توكينيزير_فيربوس": "segtok.tokenizer.VERBOSE",
    "سيجتوك_توكينيزير_ليتير": "segtok.tokenizer.LETTER",
    "سيجتوك_توكينيزير_لينيبريك": "segtok.tokenizer.LINEBREAK",
    "سيجتوك_توكينيزير_هيفين": "segtok.tokenizer.HYPHEN",
    "سيجتوك_توكينيزير_هيفينس": "segtok.tokenizer.HYPHENS",
    "سيجتوك_توكينيزير_ونيكود": "segtok.tokenizer.UNICODE",
    "سيجتوك_سيجمينتير_SHORT_سينتينك_طول": "segtok.segmenter.SHORT_SENTENCE_LENGTH",
    "سيجتوك_سيجمينتير_تيست_OSPL": "segtok.segmenter_test.OSPL",
    "سيجتوك_سيجمينتير_تيست_TEXT": "segtok.segmenter_test.TEXT",
    "سيجتوك_سيجمينتير_دوتال": "segtok.segmenter.DOTALL",
    "سيجتوك_سيجمينتير_سيجمينتير_REGEX": "segtok.segmenter.SEGMENTER_REGEX",
    "سيجتوك_سيجمينتير_سينتينك_تيرمينالس": "segtok.segmenter.SENTENCE_TERMINALS",
    "سيجتوك_سيجمينتير_فيربوس": "segtok.segmenter.VERBOSE",
    "سيجتوك_سيجمينتير_هيفينس": "segtok.segmenter.HYPHENS",
    "سيجتوك_سيجمينتير_ونيكود": "segtok.segmenter.UNICODE",
}

IMPORT_MODULES = ['segtok', 'segtok.segmenter', 'segtok.segmenter_test', 'segtok.tokenizer', 'segtok.tokenizer_test']
IMPORT_CHECK = r"(?<![\w.])(?:segtok)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEGTOK_HELP = [
    "# segtok - مكتبة segtok للغة APL",
]

_SEGTOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _segtok_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEGTOK_CONSTS:
        return SEGTOK_CONSTS[word]
    if word in SEGTOK_FUNCS:
        return SEGTOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEGTOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEGTOK_TOKEN.sub(_segtok_replace, text)
