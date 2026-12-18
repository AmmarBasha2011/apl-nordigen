# مكتبة nordigen للغة APL

مكتبة nordigen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nordigen`.

## التثبيت

```
عمار مكتبة تحميل nordigen
```

أو من داخل مشروعك:

```apl
استورد nordigen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nordigen`، فلازم تكون متسطبة:

```
pip install nordigen
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 44، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نورديجن_أنواع_أنواع_اجريمينتس_قائمة` | `nordigen.types.types.AgreementsList` | دالة |
| `نورديجن_أنواع_أنواع_اكاونت_بالانسيس` | `nordigen.types.types.AccountBalances` | دالة |
| `نورديجن_أنواع_أنواع_اكاونت_بيانات` | `nordigen.types.types.AccountData` | دالة |
| `نورديجن_أنواع_أنواع_اكاونت_ديتيلس` | `nordigen.types.types.AccountDetails` | دالة |
| `نورديجن_أنواع_أنواع_اكاونت_معلومات` | `nordigen.types.types.AccountInfo` | دالة |
| `نورديجن_أنواع_أنواع_بالانسيس` | `nordigen.types.types.Balances` | دالة |
| `نورديجن_أنواع_أنواع_توكين_نوع` | `nordigen.types.types.TokenType` | دالة |
| `نورديجن_أنواع_أنواع_ريكويسيتيون` | `nordigen.types.types.Requisition` | دالة |
| `نورديجن_أنواع_أنواع_ريكويسيتيون_دتو` | `nordigen.types.types.RequisitionDto` | دالة |
| `نورديجن_أنواع_أنواع_ريكويسيتيون_قائمة` | `nordigen.types.types.RequisitionList` | دالة |
| `نورديجن_أنواع_أنواع_يندوسير_اجريمينت` | `nordigen.types.types.EnduserAgreement` | دالة |
| `نورديجن_أنواع_أنواع_ينستيتوتيونس` | `nordigen.types.types.Institutions` | دالة |
| `نورديجن_أنواع_هتب_ينومس_HTTP_ميثود` | `nordigen.types.http_enums.HTTPMethod` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي` | `nordigen.api.agreements.AgreementsApi` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_إنشاء_اجريمينت` | `nordigen.api.agreements.AgreementsApi.create_agreement` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_احذف_اجريمينت` | `nordigen.api.agreements.AgreementsApi.delete_agreement` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_اكسيبت_اجريمينت` | `nordigen.api.agreements.AgreementsApi.accept_agreement` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_جلب_اجريمينت_حسب_يد` | `nordigen.api.agreements.AgreementsApi.get_agreement_by_id` | دالة |
| `نورديجن_ابي_اجريمينتس_اجريمينتس_ابي_جلب_اجريمينتس` | `nordigen.api.agreements.AgreementsApi.get_agreements` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي` | `nordigen.api.accounts.AccountApi` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بالانسيس` | `nordigen.api.accounts.AccountApi.get_balances` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_بالانسيس` | `nordigen.api.accounts.AccountApi.get_premium_balances` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_ترانساكتيونس` | `nordigen.api.accounts.AccountApi.get_premium_transactions` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_بريميوم_ديتيلس` | `nordigen.api.accounts.AccountApi.get_premium_details` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ترانساكتيونس` | `nordigen.api.accounts.AccountApi.get_transactions` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ديتيلس` | `nordigen.api.accounts.AccountApi.get_details` | دالة |
| `نورديجن_ابي_اكاونتس_اكاونت_ابي_جلب_ميتاداتا` | `nordigen.api.accounts.AccountApi.get_metadata` | دالة |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي` | `nordigen.api.requisitions.RequisitionsApi` | دالة |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_إنشاء_ريكويسيتيون` | `nordigen.api.requisitions.RequisitionsApi.create_requisition` | دالة |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_احذف_ريكويسيتيون` | `nordigen.api.requisitions.RequisitionsApi.delete_requisition` | دالة |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_جلب_ريكويسيتيون_حسب_يد` | `nordigen.api.requisitions.RequisitionsApi.get_requisition_by_id` | دالة |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_جلب_ريكويسيتيونس` | `nordigen.api.requisitions.RequisitionsApi.get_requisitions` | دالة |
| `نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي` | `nordigen.api.institutions.InstitutionsApi` | دالة |
| `نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيون_حسب_يد` | `nordigen.api.institutions.InstitutionsApi.get_institution_by_id` | دالة |
| `نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيون_يد_حسب_اسم` | `nordigen.api.institutions.InstitutionsApi.get_institution_id_by_name` | دالة |
| `نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_جلب_ينستيتوتيونس` | `nordigen.api.institutions.InstitutionsApi.get_institutions` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت` | `nordigen.nordigen.NordigenClient` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت_اكاونت_ابي` | `nordigen.nordigen.NordigenClient.account_api` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت_جينيرات_توكين` | `nordigen.nordigen.NordigenClient.generate_token` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت_ريكويست` | `nordigen.nordigen.NordigenClient.request` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت_يكستشانج_توكين` | `nordigen.nordigen.NordigenClient.exchange_token` | دالة |
| `نورديجن_نورديجين_نورديجين_كلينت_ينيتياليز_سيسيون` | `nordigen.nordigen.NordigenClient.initialize_session` | دالة |
| `نورديجن_وتيلس_صفّي_بيانات_صفّي` | `nordigen.utils.filter.DataFilter` | دالة |
| `نورديجن_وتيلس_صفّي_بيانات_صفّي_صفّي_بيلود` | `nordigen.utils.filter.DataFilter.filter_payload` | دالة |
| `نورديجن_ابي_اجريمينتس_TYPE_تشيكينج` | `nordigen.api.agreements.TYPE_CHECKING` | ثابت |
| `نورديجن_ابي_اكاونتس_TYPE_تشيكينج` | `nordigen.api.accounts.TYPE_CHECKING` | ثابت |
| `نورديجن_ابي_ريكويسيتيونس_TYPE_تشيكينج` | `nordigen.api.requisitions.TYPE_CHECKING` | ثابت |
| `نورديجن_ابي_ريكويسيتيونس_ريكويسيتيونس_ابي_يندبوينت` | `nordigen.api.requisitions.RequisitionsApi.ENDPOINT` | ثابت |
| `نورديجن_ابي_ينستيتوتيونس_TYPE_تشيكينج` | `nordigen.api.institutions.TYPE_CHECKING` | ثابت |
| `نورديجن_ابي_ينستيتوتيونس_ينستيتوتيونس_ابي_يندبوينت` | `nordigen.api.institutions.InstitutionsApi.ENDPOINT` | ثابت |
