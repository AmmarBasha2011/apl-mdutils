"""مولّد تلقائياً — مكتبة mdutils لـ APL.

مكتبة mdutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDUTILS_FUNCS = {
    "مدوتيلس_تولس_تابل_تابل": "mdutils.tools.Table.Table",
    "مدوتيلس_تولس_تابل_تابل_إنشاء_تابل": "mdutils.tools.Table.Table.create_table",
    "مدوتيلس_تولس_تابل_تابل_إنشاء_تابل_اري": "mdutils.tools.Table.Table.create_table_array",
    "مدوتيلس_تولس_تابل_من_كونتينتس_تابل_من_كونتينتس": "mdutils.tools.TableOfContents.TableOfContents",
    "مدوتيلس_تولس_تابل_من_كونتينتس_تابل_من_كونتينتس_إنشاء_تابل_من_كونتينتس": "mdutils.tools.TableOfContents.TableOfContents.create_table_of_contents",
    "مدوتيلس_تولس_لينك_ريفيرينك": "mdutils.tools.Link.Reference",
    "مدوتيلس_تولس_لينك_ريفيرينك_جديد_لينك": "mdutils.tools.Link.Reference.new_link",
    "مدوتيلس_تولس_لينك_ريفيرينك_جلب_ريفيرينسيس": "mdutils.tools.Link.Reference.get_references",
    "مدوتيلس_تولس_لينك_ريفيرينك_جلب_ريفيرينسيس_اس_ماركدون": "mdutils.tools.Link.Reference.get_references_as_markdown",
    "مدوتيلس_تولس_لينك_ينلين": "mdutils.tools.Link.Inline",
    "مدوتيلس_تولس_لينك_ينلين_جديد_لينك": "mdutils.tools.Link.Inline.new_link",
    "مدوتيلس_تولس_هيدير_اتكس_هيدير_ليفيل": "mdutils.tools.Header.AtxHeaderLevel",
    "مدوتيلس_تولس_هيدير_سيتيكست_هيدير_ليفيل": "mdutils.tools.Header.SetextHeaderLevel",
    "مدوتيلس_تولس_هيدير_هيدير": "mdutils.tools.Header.Header",
    "مدوتيلس_تولس_هيدير_هيدير_اتكس": "mdutils.tools.Header.Header.atx",
    "مدوتيلس_تولس_هيدير_هيدير_تشوس_هيدير": "mdutils.tools.Header.Header.choose_header",
    "مدوتيلس_تولس_هيدير_هيدير_ستيل": "mdutils.tools.Header.HeaderStyle",
    "مدوتيلس_تولس_هيدير_هيدير_سيتيكست": "mdutils.tools.Header.Header.setext",
    "مدوتيلس_تولس_هيدير_هيدير_هيدير_انتشور": "mdutils.tools.Header.Header.header_anchor",
    "مدوتيلس_تولس_يماج_يماج": "mdutils.tools.Image.Image",
    "مدوتيلس_تولس_يماج_يماج_جديد_ريفيرينك_يماج": "mdutils.tools.Image.Image.new_reference_image",
    "مدوتيلس_تولس_يماج_يماج_جديد_ينلين_يماج": "mdutils.tools.Image.Image.new_inline_image",
    "مدوتيلس_مدوتيلس_مد_وتيلس": "mdutils.mdutils.MdUtils",
    "مدوتيلس_مدوتيلس_مد_وتيلس_أدرج_كود": "mdutils.mdutils.MdUtils.insert_code",
    "مدوتيلس_مدوتيلس_مد_وتيلس_إنشاء_ماركير": "mdutils.mdutils.MdUtils.create_marker",
    "مدوتيلس_مدوتيلس_مد_وتيلس_إنشاء_مد_ملف": "mdutils.mdutils.MdUtils.create_md_file",
    "مدوتيلس_مدوتيلس_مد_وتيلس_اقرأ_مد_ملف": "mdutils.mdutils.MdUtils.read_md_file",
    "مدوتيلس_مدوتيلس_مد_وتيلس_اكتب": "mdutils.mdutils.MdUtils.write",
    "مدوتيلس_مدوتيلس_مد_وتيلس_بلاك_نص_وسينج_ماركير": "mdutils.mdutils.MdUtils.place_text_using_marker",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_باراجراف": "mdutils.mdutils.MdUtils.new_paragraph",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل": "mdutils.mdutils.MdUtils.new_table",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل_اري": "mdutils.mdutils.MdUtils.new_table_array",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل_من_كونتينتس": "mdutils.mdutils.MdUtils.new_table_of_contents",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تشيكبوكس_قائمة": "mdutils.mdutils.MdUtils.new_checkbox_list",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ريفيرينك_لينك": "mdutils.mdutils.MdUtils.new_reference_link",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ريفيرينك_يماج": "mdutils.mdutils.MdUtils.new_reference_image",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_سطر": "mdutils.mdutils.MdUtils.new_line",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_قائمة": "mdutils.mdutils.MdUtils.new_list",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_هيدير": "mdutils.mdutils.MdUtils.new_header",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ينلين_لينك": "mdutils.mdutils.MdUtils.new_inline_link",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ينلين_يماج": "mdutils.mdutils.MdUtils.new_inline_image",
    "مدوتيلس_مدوتيلس_مد_وتيلس_جلب_مد_نص": "mdutils.mdutils.MdUtils.get_md_text",
}

MDUTILS_CONSTS = {
}

IMPORT_MODULES = ['mdutils', 'mdutils.fileutils.fileutils', 'mdutils.mdutils', 'mdutils.tools.Header', 'mdutils.tools.Html', 'mdutils.tools.Image', 'mdutils.tools.Link', 'mdutils.tools.MDList', 'mdutils.tools.Table', 'mdutils.tools.TableOfContents', 'mdutils.tools.TextUtils']
IMPORT_CHECK = r"(?<![\w.])(?:mdutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDUTILS_HELP = [
    "# mdutils - مكتبة mdutils للغة APL",
]

_MDUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDUTILS_CONSTS:
        return MDUTILS_CONSTS[word]
    if word in MDUTILS_FUNCS:
        return MDUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDUTILS_TOKEN.sub(_mdutils_replace, text)
