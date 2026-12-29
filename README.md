Last updated: 2026-12-04

# مكتبة mdutils للغة APL

مكتبة mdutils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mdutils`.

## التثبيت

```
عمار مكتبة تحميل mdutils
```

أو من داخل مشروعك:

```apl
استورد mdutils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mdutils`، فلازم تكون متسطبة:

```
pip install mdutils
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مدوتيلس_تولس_تابل_تابل` | `mdutils.tools.Table.Table` | دالة |
| `مدوتيلس_تولس_تابل_تابل_إنشاء_تابل` | `mdutils.tools.Table.Table.create_table` | دالة |
| `مدوتيلس_تولس_تابل_تابل_إنشاء_تابل_اري` | `mdutils.tools.Table.Table.create_table_array` | دالة |
| `مدوتيلس_تولس_تابل_من_كونتينتس_تابل_من_كونتينتس` | `mdutils.tools.TableOfContents.TableOfContents` | دالة |
| `مدوتيلس_تولس_تابل_من_كونتينتس_تابل_من_كونتينتس_إنشاء_تابل_من_كونتينتس` | `mdutils.tools.TableOfContents.TableOfContents.create_table_of_contents` | دالة |
| `مدوتيلس_تولس_لينك_ريفيرينك` | `mdutils.tools.Link.Reference` | دالة |
| `مدوتيلس_تولس_لينك_ريفيرينك_جديد_لينك` | `mdutils.tools.Link.Reference.new_link` | دالة |
| `مدوتيلس_تولس_لينك_ريفيرينك_جلب_ريفيرينسيس` | `mdutils.tools.Link.Reference.get_references` | دالة |
| `مدوتيلس_تولس_لينك_ريفيرينك_جلب_ريفيرينسيس_اس_ماركدون` | `mdutils.tools.Link.Reference.get_references_as_markdown` | دالة |
| `مدوتيلس_تولس_لينك_ينلين` | `mdutils.tools.Link.Inline` | دالة |
| `مدوتيلس_تولس_لينك_ينلين_جديد_لينك` | `mdutils.tools.Link.Inline.new_link` | دالة |
| `مدوتيلس_تولس_هيدير_اتكس_هيدير_ليفيل` | `mdutils.tools.Header.AtxHeaderLevel` | دالة |
| `مدوتيلس_تولس_هيدير_سيتيكست_هيدير_ليفيل` | `mdutils.tools.Header.SetextHeaderLevel` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير` | `mdutils.tools.Header.Header` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير_اتكس` | `mdutils.tools.Header.Header.atx` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير_تشوس_هيدير` | `mdutils.tools.Header.Header.choose_header` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير_ستيل` | `mdutils.tools.Header.HeaderStyle` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير_سيتيكست` | `mdutils.tools.Header.Header.setext` | دالة |
| `مدوتيلس_تولس_هيدير_هيدير_هيدير_انتشور` | `mdutils.tools.Header.Header.header_anchor` | دالة |
| `مدوتيلس_تولس_يماج_يماج` | `mdutils.tools.Image.Image` | دالة |
| `مدوتيلس_تولس_يماج_يماج_جديد_ريفيرينك_يماج` | `mdutils.tools.Image.Image.new_reference_image` | دالة |
| `مدوتيلس_تولس_يماج_يماج_جديد_ينلين_يماج` | `mdutils.tools.Image.Image.new_inline_image` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس` | `mdutils.mdutils.MdUtils` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_أدرج_كود` | `mdutils.mdutils.MdUtils.insert_code` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_إنشاء_ماركير` | `mdutils.mdutils.MdUtils.create_marker` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_إنشاء_مد_ملف` | `mdutils.mdutils.MdUtils.create_md_file` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_اقرأ_مد_ملف` | `mdutils.mdutils.MdUtils.read_md_file` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_اكتب` | `mdutils.mdutils.MdUtils.write` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_بلاك_نص_وسينج_ماركير` | `mdutils.mdutils.MdUtils.place_text_using_marker` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_باراجراف` | `mdutils.mdutils.MdUtils.new_paragraph` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل` | `mdutils.mdutils.MdUtils.new_table` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل_اري` | `mdutils.mdutils.MdUtils.new_table_array` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تابل_من_كونتينتس` | `mdutils.mdutils.MdUtils.new_table_of_contents` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_تشيكبوكس_قائمة` | `mdutils.mdutils.MdUtils.new_checkbox_list` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ريفيرينك_لينك` | `mdutils.mdutils.MdUtils.new_reference_link` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ريفيرينك_يماج` | `mdutils.mdutils.MdUtils.new_reference_image` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_سطر` | `mdutils.mdutils.MdUtils.new_line` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_قائمة` | `mdutils.mdutils.MdUtils.new_list` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_هيدير` | `mdutils.mdutils.MdUtils.new_header` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ينلين_لينك` | `mdutils.mdutils.MdUtils.new_inline_link` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جديد_ينلين_يماج` | `mdutils.mdutils.MdUtils.new_inline_image` | دالة |
| `مدوتيلس_مدوتيلس_مد_وتيلس_جلب_مد_نص` | `mdutils.mdutils.MdUtils.get_md_text` | دالة |
