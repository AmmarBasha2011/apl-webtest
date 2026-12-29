Last updated: 2026-12-04

# مكتبة webtest للغة APL

مكتبة webtest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `webtest`.

## التثبيت

```
عمار مكتبة تحميل webtest
```

أو من داخل مشروعك:

```apl
استورد webtest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `webtest`، فلازم تكون متسطبة:

```
pip install WebTest
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 124، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويبتيست_اب_اب_خطأ` | `webtest.app.AppError` | دالة |
| `ويبتيست_اب_تيست_اب` | `webtest.app.TestApp` | دالة |
| `ويبتيست_اب_تيست_اب_احذف` | `webtest.app.TestApp.delete` | دالة |
| `ويبتيست_اب_تيست_اب_احذف_جسون` | `webtest.app.TestApp.delete_json` | دالة |
| `ويبتيست_اب_تيست_اب_باتش` | `webtest.app.TestApp.patch` | دالة |
| `ويبتيست_اب_تيست_اب_باتش_جسون` | `webtest.app.TestApp.patch_json` | دالة |
| `ويبتيست_اب_تيست_اب_بوت` | `webtest.app.TestApp.put` | دالة |
| `ويبتيست_اب_تيست_اب_بوت_جسون` | `webtest.app.TestApp.put_json` | دالة |
| `ويبتيست_اب_تيست_اب_بوست` | `webtest.app.TestApp.post` | دالة |
| `ويبتيست_اب_تيست_اب_بوست_جسون` | `webtest.app.TestApp.post_json` | دالة |
| `ويبتيست_اب_تيست_اب_جلب` | `webtest.app.TestApp.get` | دالة |
| `ويبتيست_اب_تيست_اب_جلب_اوثوريزاتيون` | `webtest.app.TestApp.get_authorization` | دالة |
| `ويبتيست_اب_تيست_اب_خيارات` | `webtest.app.TestApp.options` | دالة |
| `ويبتيست_اب_تيست_اب_دو_ريكويست` | `webtest.app.TestApp.do_request` | دالة |
| `ويبتيست_اب_تيست_اب_رأس` | `webtest.app.TestApp.head` | دالة |
| `ويبتيست_اب_تيست_اب_ريسيت` | `webtest.app.TestApp.reset` | دالة |
| `ويبتيست_اب_تيست_اب_ريكويست` | `webtest.app.TestApp.request` | دالة |
| `ويبتيست_اب_تيست_اب_ضبط_اوثوريزاتيون` | `webtest.app.TestApp.set_authorization` | دالة |
| `ويبتيست_اب_تيست_اب_ضبط_بارسير_فيتوريس` | `webtest.app.TestApp.set_parser_features` | دالة |
| `ويبتيست_اب_تيست_اب_ضبط_كوكي` | `webtest.app.TestApp.set_cookie` | دالة |
| `ويبتيست_اب_تيست_اب_ينكود_مولتيبارت` | `webtest.app.TestApp.encode_multipart` | دالة |
| `ويبتيست_اب_تيست_ريكويست` | `webtest.app.TestRequest` | دالة |
| `ويبتيست_اب_كوكي_بوليسي` | `webtest.app.CookiePolicy` | دالة |
| `ويبتيست_اب_كوكي_بوليسي_ريتورن_وك_دومين` | `webtest.app.CookiePolicy.return_ok_domain` | دالة |
| `ويبتيست_اب_كوكي_بوليسي_ضبط_وك_دومين` | `webtest.app.CookiePolicy.set_ok_domain` | دالة |
| `ويبتيست_ديبوجاب_ديبوج_اب` | `webtest.debugapp.DebugApp` | دالة |
| `ويبتيست_ديبوجاب_ماك_ديبوج_اب` | `webtest.debugapp.make_debug_app` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس` | `webtest.response.TestResponse` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_بي_كويري` | `webtest.response.TestResponse.PyQuery` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_جوتو` | `webtest.response.TestResponse.goto` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_شوبروسير` | `webtest.response.TestResponse.showbrowser` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_فولو` | `webtest.response.TestResponse.follow` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_كليك` | `webtest.response.TestResponse.click` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_كليكبوتون` | `webtest.response.TestResponse.clickbutton` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_موستكونتين` | `webtest.response.TestResponse.mustcontain` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_ميب_فولو` | `webtest.response.TestResponse.maybe_follow` | دالة |
| `ويبتيست_ريسبونس_تيست_ريسبونس_هتمل` | `webtest.response.TestResponse.html` | دالة |
| `ويبتيست_سيل_سيلينيوم` | `webtest.sel.selenium` | دالة |
| `ويبتيست_سيل_سيلينيوم_اب` | `webtest.sel.SeleniumApp` | دالة |
| `ويبتيست_فورمس_تشيكبوكس` | `webtest.forms.Checkbox` | دالة |
| `ويبتيست_فورمس_تشيكبوكس_تشيكيد_جلب` | `webtest.forms.Checkbox.checked__get` | دالة |
| `ويبتيست_فورمس_تشيكبوكس_تشيكيد_ضبط` | `webtest.forms.Checkbox.checked__set` | دالة |
| `ويبتيست_فورمس_تشيكبوكس_قيمة_جلب` | `webtest.forms.Checkbox.value__get` | دالة |
| `ويبتيست_فورمس_تشيكبوكس_قيمة_ضبط` | `webtest.forms.Checkbox.value__set` | دالة |
| `ويبتيست_فورمس_تيكستاري` | `webtest.forms.Textarea` | دالة |
| `ويبتيست_فورمس_راديو` | `webtest.forms.Radio` | دالة |
| `ويبتيست_فورمس_راديو_قيمة_جلب` | `webtest.forms.Radio.value__get` | دالة |
| `ويبتيست_فورمس_سوبميت` | `webtest.forms.Submit` | دالة |
| `ويبتيست_فورمس_سوبميت_قيمة_جلب` | `webtest.forms.Submit.value__get` | دالة |
| `ويبتيست_فورمس_سوبميت_قيمة_ضبط` | `webtest.forms.Submit.value__set` | دالة |
| `ويبتيست_فورمس_سوبميت_قيمة_يف_سوبميتيد` | `webtest.forms.Submit.value_if_submitted` | دالة |
| `ويبتيست_فورمس_سيليكت` | `webtest.forms.Select` | دالة |
| `ويبتيست_فورمس_سيليكت_سيليكت` | `webtest.forms.Select.select` | دالة |
| `ويبتيست_فورمس_سيليكت_فورك_قيمة` | `webtest.forms.Select.force_value` | دالة |
| `ويبتيست_فورمس_سيليكت_قيمة_جلب` | `webtest.forms.Select.value__get` | دالة |
| `ويبتيست_فورمس_سيليكت_قيمة_ضبط` | `webtest.forms.Select.value__set` | دالة |
| `ويبتيست_فورمس_فورم` | `webtest.forms.Form` | دالة |
| `ويبتيست_فورمس_فورم_جلب` | `webtest.forms.Form.get` | دالة |
| `ويبتيست_فورمس_فورم_سوبميت` | `webtest.forms.Form.submit` | دالة |
| `ويبتيست_فورمس_فورم_سوبميت_فيلدس` | `webtest.forms.Form.submit_fields` | دالة |
| `ويبتيست_فورمس_فورم_سيليكت` | `webtest.forms.Form.select` | دالة |
| `ويبتيست_فورمس_فورم_سيليكت_مولتيبل` | `webtest.forms.Form.select_multiple` | دالة |
| `ويبتيست_فورمس_فورم_ضبط` | `webtest.forms.Form.set` | دالة |
| `ويبتيست_فورمس_فورم_لينت` | `webtest.forms.Form.lint` | دالة |
| `ويبتيست_فورمس_فورم_وبلود_فيلدس` | `webtest.forms.Form.upload_fields` | دالة |
| `ويبتيست_فورمس_فيلد` | `webtest.forms.Field` | دالة |
| `ويبتيست_فورمس_فيلد_فورك_قيمة` | `webtest.forms.Field.force_value` | دالة |
| `ويبتيست_فورمس_فيلد_قيمة_جلب` | `webtest.forms.Field.value__get` | دالة |
| `ويبتيست_فورمس_فيلد_قيمة_ضبط` | `webtest.forms.Field.value__set` | دالة |
| `ويبتيست_فورمس_ملف` | `webtest.forms.File` | دالة |
| `ويبتيست_فورمس_ملف_قيمة_جلب` | `webtest.forms.File.value__get` | دالة |
| `ويبتيست_فورمس_مولتيبل_سيليكت` | `webtest.forms.MultipleSelect` | دالة |
| `ويبتيست_فورمس_مولتيبل_سيليكت_سيليكت_مولتيبل` | `webtest.forms.MultipleSelect.select_multiple` | دالة |
| `ويبتيست_فورمس_مولتيبل_سيليكت_فورك_قيمة` | `webtest.forms.MultipleSelect.force_value` | دالة |
| `ويبتيست_فورمس_مولتيبل_سيليكت_قيمة_جلب` | `webtest.forms.MultipleSelect.value__get` | دالة |
| `ويبتيست_فورمس_مولتيبل_سيليكت_قيمة_ضبط` | `webtest.forms.MultipleSelect.value__set` | دالة |
| `ويبتيست_فورمس_نص` | `webtest.forms.Text` | دالة |
| `ويبتيست_فورمس_نو_قيمة` | `webtest.forms.NoValue` | دالة |
| `ويبتيست_فورمس_هيدين` | `webtest.forms.Hidden` | دالة |
| `ويبتيست_فورمس_وبلود` | `webtest.forms.Upload` | دالة |
| `ويبتيست_فورمس_يميل` | `webtest.forms.Email` | دالة |
| `ويبتيست_كومبات_إلى_بايتات` | `webtest.compat.to_bytes` | دالة |
| `ويبتيست_كومبات_برينت_ستدير` | `webtest.compat.print_stderr` | دالة |
| `ويبتيست_كومبات_يسكاب_كوكي_قيمة` | `webtest.compat.escape_cookie_value` | دالة |
| `ويبتيست_لينت_WSGI_وارنينج` | `webtest.lint.WSGIWarning` | دالة |
| `ويبتيست_لينت_إلى_نص` | `webtest.lint.to_string` | دالة |
| `ويبتيست_لينت_اكتب_غلاف` | `webtest.lint.WriteWrapper` | دالة |
| `ويبتيست_لينت_تشيك_ستاتوس` | `webtest.lint.check_status` | دالة |
| `ويبتيست_لينت_تشيك_كونتينت_نوع` | `webtest.lint.check_content_type` | دالة |
| `ويبتيست_لينت_تشيك_مكرر` | `webtest.lint.check_iterator` | دالة |
| `ويبتيست_لينت_تشيك_هيديرس` | `webtest.lint.check_headers` | دالة |
| `ويبتيست_لينت_تشيك_يرورس` | `webtest.lint.check_errors` | دالة |
| `ويبتيست_لينت_تشيك_يكسك_معلومات` | `webtest.lint.check_exc_info` | دالة |
| `ويبتيست_لينت_تشيك_ينبوت` | `webtest.lint.check_input` | دالة |
| `ويبتيست_لينت_تشيك_ينفيرون` | `webtest.lint.check_environ` | دالة |
| `ويبتيست_لينت_خطأ_غلاف` | `webtest.lint.ErrorWrapper` | دالة |
| `ويبتيست_لينت_خطأ_غلاف_أغلق` | `webtest.lint.ErrorWrapper.close` | دالة |
| `ويبتيست_لينت_خطأ_غلاف_اكتب` | `webtest.lint.ErrorWrapper.write` | دالة |
| `ويبتيست_لينت_خطأ_غلاف_فلوش` | `webtest.lint.ErrorWrapper.flush` | دالة |
| `ويبتيست_لينت_خطأ_غلاف_وريتيلينيس` | `webtest.lint.ErrorWrapper.writelines` | دالة |
| `ويبتيست_لينت_مكرر_غلاف` | `webtest.lint.IteratorWrapper` | دالة |
| `ويبتيست_لينت_مكرر_غلاف_أغلق` | `webtest.lint.IteratorWrapper.close` | دالة |
| `ويبتيست_لينت_مكرر_غلاف_التالي` | `webtest.lint.IteratorWrapper.next` | دالة |
| `ويبتيست_لينت_ميدليوار` | `webtest.lint.middleware` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف` | `webtest.lint.InputWrapper` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف_أغلق` | `webtest.lint.InputWrapper.close` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف_ابحث` | `webtest.lint.InputWrapper.seek` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف_اقرأ` | `webtest.lint.InputWrapper.read` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف_ريدلين` | `webtest.lint.InputWrapper.readline` | دالة |
| `ويبتيست_لينت_ينبوت_غلاف_ريدلينيس` | `webtest.lint.InputWrapper.readlines` | دالة |
| `ويبتيست_هتب_تشيك_سيرفير` | `webtest.http.check_server` | دالة |
| `ويبتيست_هتب_جلب_فري_بورت` | `webtest.http.get_free_port` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير` | `webtest.http.StopableWSGIServer` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير_إنشاء` | `webtest.http.StopableWSGIServer.create` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير_انتظار` | `webtest.http.StopableWSGIServer.wait` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير_شغّل` | `webtest.http.StopableWSGIServer.run` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير_شوتدون` | `webtest.http.StopableWSGIServer.shutdown` | دالة |
| `ويبتيست_هتب_ستوبابل_WSGI_سيرفير_غلاف` | `webtest.http.StopableWSGIServer.wrapper` | دالة |
| `ويبتيست_وتيلس_بويلد_بارامس` | `webtest.utils.build_params` | دالة |
| `ويبتيست_وتيلس_جسون_ميثود` | `webtest.utils.json_method` | دالة |
| `ويبتيست_وتيلس_سترينجيفي` | `webtest.utils.stringify` | دالة |
| `ويبتيست_وتيلس_ماك_باتيرن` | `webtest.utils.make_pattern` | دالة |
| `ويبتيست_وتيلس_ينكود_بارامس` | `webtest.utils.encode_params` | دالة |
| `ويبتيست_يكست_كاسبيرجس` | `webtest.ext.casperjs` | دالة |
| `ويبتيست_لينت_SLASH` | `webtest.lint.SLASH` | ثابت |
