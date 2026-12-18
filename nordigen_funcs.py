"""مولّد تلقائياً — مكتبة nordigen لـ APL.

مكتبة nordigen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nordigen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NORDIGEN_FUNCS = {
    "نورديجن_أنواع_أنواع_اجريمينتس_قائمة": "nordigen.types.types.AgreementsList",
    "نورديجن_أنواع_أنواع_اكاونت_بالانسيس": "nordigen.types.types.AccountBalances",
    "نورديجن_أنواع_أنواع_اكاونت_بيانات": "nordigen.types.types.AccountData",
    "نورديجن_أنواع_أنواع_اكاونت_ديتيلس": "nordigen.types.types.AccountDetails",
    "نورديجن_أنواع_أنواع_اكاونت_معلومات": "nordigen.types.types.AccountInfo",
    "نورديجن_أنواع_أنواع_بالانسيس": "nordigen.types.types.Balances",
    "نورديجن_أنواع_أنواع_توكين_نوع": "nordigen.types.types.TokenType",
    "نورديجن_أنواع_أنواع_ريكويسيتيون": "nordigen.types.types.Requisition",
    "نورديجن_أنواع_أنواع_ريكويسيتيون_دتو": "nordigen.types.types.RequisitionDto",
    "نورديجن_أنواع_أنواع_ريكويسيتيون_قائمة": "nordigen.types.types.RequisitionList",
    "نورديجن_أنواع_أنواع_يندوسير_اجريمينت": "nordigen.types.types.EnduserAgreement",
    "نورديجن_أنواع_أنواع_ينستيتوتيونس": "nordigen.types.types.Institutions",
    "نورديجن_أنواع_هتب_ينومس_HTTP_ميثود": "nordigen.types.http_enums.HTTPMethod",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي": "nordigen.api.agreements.AgreementsApi",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_إنشاء_اجريمينت": "nordigen.api.agreements.AgreementsApi.create_agreement",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_احذف_اجريمينت": "nordigen.api.agreements.AgreementsApi.delete_agreement",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_اكسيبت_اجريمينت": "nordigen.api.agreements.AgreementsApi.accept_agreement",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_جلب_اجريمينت_حسب_يد": "nordigen.api.agreements.AgreementsApi.get_agreement_by_id",
    "نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_جلب_اجريمينتس": "nordigen.api.agreements.AgreementsApi.get_agreements",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي": "nordigen.api.accounts.AccountApi",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بالانسيس": "nordigen.api.accounts.AccountApi.get_balances",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_بالانسيس": "nordigen.api.accounts.AccountApi.get_premium_balances",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_ترانساكتيونس": "nordigen.api.accounts.AccountApi.get_premium_transactions",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_ديتيلس": "nordigen.api.accounts.AccountApi.get_premium_details",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ترانساكتيونس": "nordigen.api.accounts.AccountApi.get_transactions",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ديتيلس": "nordigen.api.accounts.AccountApi.get_details",
    "نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ميتاداتا": "nordigen.api.accounts.AccountApi.get_metadata",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي": "nordigen.api.requisitions.RequisitionsApi",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_إنشاء_ريكويسيتيون": "nordigen.api.requisitions.RequisitionsApi.create_requisition",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_احذف_ريكويسيتيون": "nordigen.api.requisitions.RequisitionsApi.delete_requisition",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_جلب_ريكويسيتيون_حسب_يد": "nordigen.api.requisitions.RequisitionsApi.get_requisition_by_id",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_جلب_ريكويسيتيونس": "nordigen.api.requisitions.RequisitionsApi.get_requisitions",
    "نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي": "nordigen.api.institutions.InstitutionsApi",
    "نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيون_حسب_يد": "nordigen.api.institutions.InstitutionsApi.get_institution_by_id",
    "نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيون_يد_حسب_اسم": "nordigen.api.institutions.InstitutionsApi.get_institution_id_by_name",
    "نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيونس": "nordigen.api.institutions.InstitutionsApi.get_institutions",
    "نورديجن_نورديجين_نورديجين_كلينت": "nordigen.nordigen.NordigenClient",
    "نورديجن_نورديجين_نورديجين_كلينت_اكاونت_ابي": "nordigen.nordigen.NordigenClient.account_api",
    "نورديجن_نورديجين_نورديجين_كلينت_جينيرات_توكين": "nordigen.nordigen.NordigenClient.generate_token",
    "نورديجن_نورديجين_نورديجين_كلينت_ريكويست": "nordigen.nordigen.NordigenClient.request",
    "نورديجن_نورديجين_نورديجين_كلينت_يكستشانج_توكين": "nordigen.nordigen.NordigenClient.exchange_token",
    "نورديجن_نورديجين_نورديجين_كلينت_ينيتياليز_سيسيون": "nordigen.nordigen.NordigenClient.initialize_session",
    "نورديجن_وتيلس_صفّي_بيانات_صفّي": "nordigen.utils.filter.DataFilter",
    "نورديجن_وتيلس_صفّي_بيانات_صفّي_صفّي_بيلود": "nordigen.utils.filter.DataFilter.filter_payload",
}

NORDIGEN_CONSTS = {
    "نورديجن_ابي_اجريمينتس_TYPE_تشيكينج": "nordigen.api.agreements.TYPE_CHECKING",
    "نورديجن_ابي_اكاونتس_TYPE_تشيكينج": "nordigen.api.accounts.TYPE_CHECKING",
    "نورديجن_ابي_ريكويسيتيونس_TYPE_تشيكينج": "nordigen.api.requisitions.TYPE_CHECKING",
    "نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_يندبوينت": "nordigen.api.requisitions.RequisitionsApi.ENDPOINT",
    "نورديجن_ابي_ينستيتوتيونس_TYPE_تشيكينج": "nordigen.api.institutions.TYPE_CHECKING",
    "نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_يندبوينت": "nordigen.api.institutions.InstitutionsApi.ENDPOINT",
}

IMPORT_MODULES = ['nordigen', 'nordigen.api.accounts', 'nordigen.api.agreements', 'nordigen.api.institutions', 'nordigen.api.requisitions', 'nordigen.nordigen', 'nordigen.types.http_enums', 'nordigen.types.types', 'nordigen.utils.filter']
IMPORT_CHECK = r"(?<![\w.])(?:nordigen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NORDIGEN_HELP = [
    "# nordigen - مكتبة nordigen للغة APL",
]

_NORDIGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nordigen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NORDIGEN_CONSTS:
        return NORDIGEN_CONSTS[word]
    if word in NORDIGEN_FUNCS:
        return NORDIGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NORDIGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NORDIGEN_TOKEN.sub(_nordigen_replace, text)
