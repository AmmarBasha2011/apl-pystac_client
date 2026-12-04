"""مولّد تلقائياً — مكتبة pystac_client لـ APL.

مكتبة pystac_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pystac_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSTAC_CLIENT_FUNCS = {
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO": "pystac_client.stac_api_io.StacApiIO",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_اقرأ_نص": "pystac_client.stac_api_io.StacApiIO.read_text",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_اكتب_نص_إلى_هريف": "pystac_client.stac_api_io.StacApiIO.write_text_to_href",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_جلب_باجيس": "pystac_client.stac_api_io.StacApiIO.get_pages",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_حدّث": "pystac_client.stac_api_io.StacApiIO.update",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_ريكويست": "pystac_client.stac_api_io.StacApiIO.request",
    "بيستاك_كلينت_ستاك_ابي_يو_ستاك_ابي_IO_ستاك_وبجيكت_فروم_قاموس": "pystac_client.stac_api_io.StacApiIO.stac_object_from_dict",
    "بيستاك_كلينت_عنصر_سيرتش_أساس_سيرتش": "pystac_client.item_search.BaseSearch",
    "بيستاك_كلينت_عنصر_سيرتش_أساس_سيرتش_جلب_باراميتيرس": "pystac_client.item_search.BaseSearch.get_parameters",
    "بيستاك_كلينت_عنصر_سيرتش_أساس_سيرتش_ورل_ويث_باراميتيرس": "pystac_client.item_search.BaseSearch.url_with_parameters",
    "بيستاك_كلينت_عنصر_سيرتش_جيو_ينتيرفاك": "pystac_client.item_search.GeoInterface",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش": "pystac_client.item_search.ItemSearch",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_باجيس": "pystac_client.item_search.ItemSearch.pages",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_باجيس_اس_ديكتس": "pystac_client.item_search.ItemSearch.pages_as_dicts",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_جلب_عناصر": "pystac_client.item_search.ItemSearch.get_items",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_جلب_عنصر_كوليكتيونس": "pystac_client.item_search.ItemSearch.get_item_collections",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_جلب_كل_عناصر": "pystac_client.item_search.ItemSearch.get_all_items",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_جلب_كل_عناصر_اس_قاموس": "pystac_client.item_search.ItemSearch.get_all_items_as_dict",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_عناصر": "pystac_client.item_search.ItemSearch.items",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_عناصر_اس_ديكتس": "pystac_client.item_search.ItemSearch.items_as_dicts",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_عنصر_كوليكتيون": "pystac_client.item_search.ItemSearch.item_collection",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_عنصر_كوليكتيون_اس_قاموس": "pystac_client.item_search.ItemSearch.item_collection_as_dict",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_عنصر_كوليكتيونس": "pystac_client.item_search.ItemSearch.item_collections",
    "بيستاك_كلينت_عنصر_سيرتش_عنصر_سيرتش_ماتشيد": "pystac_client.item_search.ItemSearch.matched",
    "بيستاك_كلينت_عنصر_سيرتش_قاموس_ميرج": "pystac_client.item_search.dict_merge",
    "بيستاك_كلينت_فري_نص_بارس_كويري_فور_سقليت": "pystac_client.free_text.parse_query_for_sqlite",
    "بيستاك_كلينت_فري_نص_سقليت_نص_سيرتش": "pystac_client.free_text.sqlite_text_search",
    "بيستاك_كلينت_كلي_أضف_وارنينجس_بيهافيور": "pystac_client.cli.add_warnings_behavior",
    "بيستاك_كلينت_كلي_بارس_ارجس": "pystac_client.cli.parse_args",
    "بيستاك_كلينت_كلي_سيرتش": "pystac_client.cli.search",
    "بيستاك_كلينت_كلي_ضبط_كونفورمس_إلى": "pystac_client.cli.set_conforms_to",
    "بيستاك_كلينت_كلي_ضبط_وارنينجس": "pystac_client.cli.set_warnings",
    "بيستاك_كلينت_كلي_كلي": "pystac_client.cli.cli",
    "بيستاك_كلينت_كلي_كوليكتيونس": "pystac_client.cli.collections",
    "بيستاك_كلينت_كلينت_كلينت": "pystac_client.client.Client",
    "بيستاك_كلينت_كلينت_كلينت_أضف_كونفورمس_إلى": "pystac_client.client.Client.add_conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_احذف_كونفورمس_إلى": "pystac_client.client.Client.remove_conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_افتح": "pystac_client.client.Client.open",
    "بيستاك_كلينت_كلينت_كلينت_امسح_كونفورمس_إلى": "pystac_client.client.Client.clear_conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_جلب_سيرتش_لينك": "pystac_client.client.Client.get_search_link",
    "بيستاك_كلينت_كلينت_كلينت_جلب_عناصر": "pystac_client.client.Client.get_items",
    "بيستاك_كلينت_كلينت_كلينت_جلب_كل_عناصر": "pystac_client.client.Client.get_all_items",
    "بيستاك_كلينت_كلينت_كلينت_جلب_كوليكتيون": "pystac_client.client.Client.get_collection",
    "بيستاك_كلينت_كلينت_كلينت_جلب_كوليكتيونس": "pystac_client.client.Client.get_collections",
    "بيستاك_كلينت_كلينت_كلينت_جلب_كونفورمس_إلى": "pystac_client.client.Client.get_conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_جلب_ميرجيد_كويريابليس": "pystac_client.client.Client.get_merged_queryables",
    "بيستاك_كلينت_كلينت_كلينت_سيرتش": "pystac_client.client.Client.search",
    "بيستاك_كلينت_كلينت_كلينت_ضبط_كونفورمس_إلى": "pystac_client.client.Client.set_conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_فروم_قاموس": "pystac_client.client.Client.from_dict",
    "بيستاك_كلينت_كلينت_كلينت_فروم_ملف": "pystac_client.client.Client.from_file",
    "بيستاك_كلينت_كلينت_كلينت_كوليكتيون_سيرتش": "pystac_client.client.Client.collection_search",
    "بيستاك_كلينت_كلينت_كلينت_كونفورمس_إلى": "pystac_client.client.Client.conforms_to",
    "بيستاك_كلينت_كلينت_كلينت_يملك_كونفورمس_إلى": "pystac_client.client.Client.has_conforms_to",
    "بيستاك_كلينت_كوليكتيون_سيرتش_بوكسيس_وفيرلاب": "pystac_client.collection_search.bboxes_overlap",
    "بيستاك_كلينت_كوليكتيون_سيرتش_تيمبورال_ينتيرفالس_وفيرلاب": "pystac_client.collection_search.temporal_intervals_overlap",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش": "pystac_client.collection_search.CollectionSearch",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_باجيس": "pystac_client.collection_search.CollectionSearch.pages",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_باجيس_اس_ديكتس": "pystac_client.collection_search.CollectionSearch.pages_as_dicts",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_كوليكتيون_قائمة": "pystac_client.collection_search.CollectionSearch.collection_list",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_كوليكتيون_قائمة_اس_قاموس": "pystac_client.collection_search.CollectionSearch.collection_list_as_dict",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_كوليكتيونس": "pystac_client.collection_search.CollectionSearch.collections",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_كوليكتيونس_اس_ديكتس": "pystac_client.collection_search.CollectionSearch.collections_as_dicts",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_سيرتش_ماتشيد": "pystac_client.collection_search.CollectionSearch.matched",
    "بيستاك_كلينت_كوليكتيون_سيرتش_كوليكتيون_مطابقات": "pystac_client.collection_search.collection_matches",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت": "pystac_client.collection_client.CollectionClient",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_إنشاء_عنصر": "pystac_client.collection_client.CollectionClient.create_item",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_احذف_عنصر": "pystac_client.collection_client.CollectionClient.delete_item",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_باتش_عنصر": "pystac_client.collection_client.CollectionClient.patch_item",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_جلب_روت": "pystac_client.collection_client.CollectionClient.get_root",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_جلب_عناصر": "pystac_client.collection_client.CollectionClient.get_items",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_جلب_عنصر": "pystac_client.collection_client.CollectionClient.get_item",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_حدّث_عنصر": "pystac_client.collection_client.CollectionClient.update_item",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_ضبط_روت": "pystac_client.collection_client.CollectionClient.set_root",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_فروم_قاموس": "pystac_client.collection_client.CollectionClient.from_dict",
    "بيستاك_كلينت_كوليكتيون_كلينت_كوليكتيون_كلينت_كونفورمس_إلى": "pystac_client.collection_client.CollectionClient.conforms_to",
    "بيستاك_كلينت_كونفورمانك_كونفورمانك_كلاسيس": "pystac_client.conformance.ConformanceClasses",
    "بيستاك_كلينت_كونفورمانك_كونفورمانك_كلاسيس_جلب_حسب_اسم": "pystac_client.conformance.ConformanceClasses.get_by_name",
    "بيستاك_كلينت_ميكسينس_أساس_ميكسين": "pystac_client.mixins.BaseMixin",
    "بيستاك_كلينت_ميكسينس_ستاك_API_وبجيكت": "pystac_client.mixins.StacAPIObject",
    "بيستاك_كلينت_ميكسينس_ستاك_API_وبجيكت_كونفورمس_إلى": "pystac_client.mixins.StacAPIObject.conforms_to",
    "بيستاك_كلينت_ميكسينس_كويريابليس_ميكسين": "pystac_client.mixins.QueryablesMixin",
    "بيستاك_كلينت_ميكسينس_كويريابليس_ميكسين_جلب_كويريابليس": "pystac_client.mixins.QueryablesMixin.get_queryables",
    "بيستاك_كلينت_ميكسينس_كويريابليس_ميكسين_جلب_كويريابليس_فروم": "pystac_client.mixins.QueryablesMixin.get_queryables_from",
    "بيستاك_كلينت_وارنينجس_بيستاك_كلينت_وارنينج": "pystac_client.warnings.PystacClientWarning",
    "بيستاك_كلينت_وارنينجس_دويس_نوت_كونفورم_إلى": "pystac_client.warnings.DoesNotConformTo",
    "بيستاك_كلينت_وارنينجس_صارم": "pystac_client.warnings.strict",
    "بيستاك_كلينت_وارنينجس_فالباك_إلى_بيستاك": "pystac_client.warnings.FallbackToPystac",
    "بيستاك_كلينت_وارنينجس_ميسينج_لينك": "pystac_client.warnings.MissingLink",
    "بيستاك_كلينت_وارنينجس_نو_كونفورمس_إلى": "pystac_client.warnings.NoConformsTo",
    "بيستاك_كلينت_وارنينجس_يجنور": "pystac_client.warnings.ignore",
    "بيستاك_كلينت_يرورس_كلينت_نوع_خطأ": "pystac_client.errors.ClientTypeError",
    "بيستاك_كلينت_يرورس_يجنوريد_نتيجة_وارنينج": "pystac_client.errors.IgnoredResultWarning",
    "بيستاك_كلينت_يكسيبتيونس_API_خطأ": "pystac_client.exceptions.APIError",
    "بيستاك_كلينت_يكسيبتيونس_API_خطأ_فروم_ريسبونس": "pystac_client.exceptions.APIError.from_response",
    "بيستاك_كلينت_يكسيبتيونس_باراميتيرس_خطأ": "pystac_client.exceptions.ParametersError",
}

PYSTAC_CLIENT_CONSTS = {
    "بيستاك_كلينت_ستاك_ابي_يو_TYPE_تشيكينج": "pystac_client.stac_api_io.TYPE_CHECKING",
    "بيستاك_كلينت_عنصر_سيرتش_TYPE_تشيكينج": "pystac_client.item_search.TYPE_CHECKING",
    "بيستاك_كلينت_كلينت_TYPE_تشيكينج": "pystac_client.client.TYPE_CHECKING",
    "بيستاك_كلينت_كلينت_كويريابليس_يندبوينت": "pystac_client.client.QUERYABLES_ENDPOINT",
    "بيستاك_كلينت_كوليكتيون_سيرتش_TYPE_تشيكينج": "pystac_client.collection_search.TYPE_CHECKING",
    "بيستاك_كلينت_كوليكتيون_كلينت_TYPE_تشيكينج": "pystac_client.collection_client.TYPE_CHECKING",
    "بيستاك_كلينت_ميكسينس_كويريابليس_REL": "pystac_client.mixins.QUERYABLES_REL",
    "بيستاك_كلينت_ميكسينس_كويريابليس_يندبوينت": "pystac_client.mixins.QUERYABLES_ENDPOINT",
}

IMPORT_MODULES = ['pystac_client', 'pystac_client.cli', 'pystac_client.client', 'pystac_client.collection_client', 'pystac_client.collection_search', 'pystac_client.conformance', 'pystac_client.errors', 'pystac_client.exceptions', 'pystac_client.free_text', 'pystac_client.item_search', 'pystac_client.mixins', 'pystac_client.stac_api_io', 'pystac_client.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:pystac_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSTAC_CLIENT_HELP = [
    "# pystac_client - مكتبة pystac_client للغة APL",
]

_PYSTAC_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pystac_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSTAC_CLIENT_CONSTS:
        return PYSTAC_CLIENT_CONSTS[word]
    if word in PYSTAC_CLIENT_FUNCS:
        return PYSTAC_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSTAC_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSTAC_CLIENT_TOKEN.sub(_pystac_client_replace, text)
