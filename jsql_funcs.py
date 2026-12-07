"""مولّد تلقائياً — مكتبة jsql لـ APL.

مكتبة jsql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSQL_FUNCS = {
    "جسقل_اسيرت_ساف_صفّي": "jsql.assert_safe_filter",
    "جسقل_اسيرت_ساف_يكستينسيون": "jsql.AssertSafeExtension",
    "جسقل_اسيرت_ساف_يكستينسيون_صفّي_تدفق": "jsql.AssertSafeExtension.filter_stream",
    "جسقل_جلب_بارام_مفاتيح": "jsql.get_param_keys",
    "جسقل_جين_بيندبارام": "jsql.gen_bindparam",
    "جسقل_دانجيراوسلي_ينجيكت_سقل": "jsql.dangerously_inject_sql",
    "جسقل_دانجيراوسلي_ينجيكتيد_سقل": "jsql.DangerouslyInjectedSql",
    "جسقل_ريندير": "jsql.render",
    "جسقل_سقل": "jsql.sql",
    "جسقل_سقل_بروكسي": "jsql.SqlProxy",
    "جسقل_سقل_بروكسي_بك_طبّق": "jsql.SqlProxy.pk_map",
    "جسقل_سقل_بروكسي_بك_طبّق_تكرار": "jsql.SqlProxy.pk_map_iter",
    "جسقل_سقل_بروكسي_بكس_طبّق": "jsql.SqlProxy.pks_map",
    "جسقل_سقل_بروكسي_بكس_طبّق_تكرار": "jsql.SqlProxy.pks_map_iter",
    "جسقل_سقل_بروكسي_توبليس": "jsql.SqlProxy.tuples",
    "جسقل_سقل_بروكسي_توبليس_تكرار": "jsql.SqlProxy.tuples_iter",
    "جسقل_سقل_بروكسي_ديكتس": "jsql.SqlProxy.dicts",
    "جسقل_سقل_بروكسي_ديكتس_تكرار": "jsql.SqlProxy.dicts_iter",
    "جسقل_سقل_بروكسي_سكالار_ضبط": "jsql.SqlProxy.scalar_set",
    "جسقل_سقل_بروكسي_سكالارس": "jsql.SqlProxy.scalars",
    "جسقل_سقل_بروكسي_سكالارس_تكرار": "jsql.SqlProxy.scalars_iter",
    "جسقل_سقل_بروكسي_صف": "jsql.SqlProxy.tuple",
    "جسقل_سقل_بروكسي_صف_ضبط": "jsql.SqlProxy.tuple_set",
    "جسقل_سقل_بروكسي_قاموس": "jsql.SqlProxy.dict",
    "جسقل_سقل_بروكسي_كف_طبّق": "jsql.SqlProxy.kv_map",
    "جسقل_سقل_بروكسي_كف_طبّق_تكرار": "jsql.SqlProxy.kv_map_iter",
    "جسقل_سقل_ينير": "jsql.sql_inner",
    "جسقل_فورمات_كويري_ويث_قائمة_بارامس": "jsql.format_query_with_list_params",
    "جسقل_كومبيل_تيمبلات_نوكاتش": "jsql.compile_template_nocache",
    "جسقل_مفتاح_جينيراتور": "jsql.key_generator",
    "جسقل_هل_ساف": "jsql.is_safe",
    "جسقل_وبج_بروكسي": "jsql.ObjProxy",
    "جسقل_ونساف_سقل_استثناء": "jsql.UnsafeSqlException",
    "جسقل_يكسيكوت_سقل": "jsql.execute_sql",
}

JSQL_CONSTS = {
    "جسقل_IS_فيرسيون_2": "jsql.IS_VERSION_2",
    "جسقل_بيندبارام_بريفيكس": "jsql.BINDPARAM_PREFIX",
    "جسقل_سقلالتشيمي_فيرسيون": "jsql.SQLALCHEMY_VERSION",
}

IMPORT_MODULES = ['jsql']
IMPORT_CHECK = r"(?<![\w.])(?:jsql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSQL_HELP = [
    "# jsql - مكتبة jsql للغة APL",
]

_JSQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSQL_CONSTS:
        return JSQL_CONSTS[word]
    if word in JSQL_FUNCS:
        return JSQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSQL_TOKEN.sub(_jsql_replace, text)
