Last updated: 2026-12-07

# مكتبة jsql للغة APL

مكتبة jsql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsql`.

## التثبيت

```
عمار مكتبة تحميل jsql
```

أو من داخل مشروعك:

```apl
استورد jsql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsql`، فلازم تكون متسطبة:

```
pip install jsql
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 34، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسقل_اسيرت_ساف_صفّي` | `jsql.assert_safe_filter` | دالة |
| `جسقل_اسيرت_ساف_يكستينسيون` | `jsql.AssertSafeExtension` | دالة |
| `جسقل_اسيرت_ساف_يكستينسيون_صفّي_تدفق` | `jsql.AssertSafeExtension.filter_stream` | دالة |
| `جسقل_جلب_بارام_مفاتيح` | `jsql.get_param_keys` | دالة |
| `جسقل_جين_بيندبارام` | `jsql.gen_bindparam` | دالة |
| `جسقل_دانجيراوسلي_ينجيكت_سقل` | `jsql.dangerously_inject_sql` | دالة |
| `جسقل_دانجيراوسلي_ينجيكتيد_سقل` | `jsql.DangerouslyInjectedSql` | دالة |
| `جسقل_ريندير` | `jsql.render` | دالة |
| `جسقل_سقل` | `jsql.sql` | دالة |
| `جسقل_سقل_بروكسي` | `jsql.SqlProxy` | دالة |
| `جسقل_سقل_بروكسي_بك_طبّق` | `jsql.SqlProxy.pk_map` | دالة |
| `جسقل_سقل_بروكسي_بك_طبّق_تكرار` | `jsql.SqlProxy.pk_map_iter` | دالة |
| `جسقل_سقل_بروكسي_بكس_طبّق` | `jsql.SqlProxy.pks_map` | دالة |
| `جسقل_سقل_بروكسي_بكس_طبّق_تكرار` | `jsql.SqlProxy.pks_map_iter` | دالة |
| `جسقل_سقل_بروكسي_توبليس` | `jsql.SqlProxy.tuples` | دالة |
| `جسقل_سقل_بروكسي_توبليس_تكرار` | `jsql.SqlProxy.tuples_iter` | دالة |
| `جسقل_سقل_بروكسي_ديكتس` | `jsql.SqlProxy.dicts` | دالة |
| `جسقل_سقل_بروكسي_ديكتس_تكرار` | `jsql.SqlProxy.dicts_iter` | دالة |
| `جسقل_سقل_بروكسي_سكالار_ضبط` | `jsql.SqlProxy.scalar_set` | دالة |
| `جسقل_سقل_بروكسي_سكالارس` | `jsql.SqlProxy.scalars` | دالة |
| `جسقل_سقل_بروكسي_سكالارس_تكرار` | `jsql.SqlProxy.scalars_iter` | دالة |
| `جسقل_سقل_بروكسي_صف` | `jsql.SqlProxy.tuple` | دالة |
| `جسقل_سقل_بروكسي_صف_ضبط` | `jsql.SqlProxy.tuple_set` | دالة |
| `جسقل_سقل_بروكسي_قاموس` | `jsql.SqlProxy.dict` | دالة |
| `جسقل_سقل_بروكسي_كف_طبّق` | `jsql.SqlProxy.kv_map` | دالة |
| `جسقل_سقل_بروكسي_كف_طبّق_تكرار` | `jsql.SqlProxy.kv_map_iter` | دالة |
| `جسقل_سقل_ينير` | `jsql.sql_inner` | دالة |
| `جسقل_فورمات_كويري_ويث_قائمة_بارامس` | `jsql.format_query_with_list_params` | دالة |
| `جسقل_كومبيل_تيمبلات_نوكاتش` | `jsql.compile_template_nocache` | دالة |
| `جسقل_مفتاح_جينيراتور` | `jsql.key_generator` | دالة |
| `جسقل_هل_ساف` | `jsql.is_safe` | دالة |
| `جسقل_وبج_بروكسي` | `jsql.ObjProxy` | دالة |
| `جسقل_ونساف_سقل_استثناء` | `jsql.UnsafeSqlException` | دالة |
| `جسقل_يكسيكوت_سقل` | `jsql.execute_sql` | دالة |
| `جسقل_IS_فيرسيون_2` | `jsql.IS_VERSION_2` | ثابت |
| `جسقل_بيندبارام_بريفيكس` | `jsql.BINDPARAM_PREFIX` | ثابت |
| `جسقل_سقلالتشيمي_فيرسيون` | `jsql.SQLALCHEMY_VERSION` | ثابت |
