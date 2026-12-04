"""مولّد تلقائياً — مكتبة webtest لـ APL.

مكتبة webtest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webtest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBTEST_FUNCS = {
    "ويبتيست_اب_اب_خطأ": "webtest.app.AppError",
    "ويبتيست_اب_تيست_اب": "webtest.app.TestApp",
    "ويبتيست_اب_تيست_اب_احذف": "webtest.app.TestApp.delete",
    "ويبتيست_اب_تيست_اب_احذف_جسون": "webtest.app.TestApp.delete_json",
    "ويبتيست_اب_تيست_اب_باتش": "webtest.app.TestApp.patch",
    "ويبتيست_اب_تيست_اب_باتش_جسون": "webtest.app.TestApp.patch_json",
    "ويبتيست_اب_تيست_اب_بوت": "webtest.app.TestApp.put",
    "ويبتيست_اب_تيست_اب_بوت_جسون": "webtest.app.TestApp.put_json",
    "ويبتيست_اب_تيست_اب_بوست": "webtest.app.TestApp.post",
    "ويبتيست_اب_تيست_اب_بوست_جسون": "webtest.app.TestApp.post_json",
    "ويبتيست_اب_تيست_اب_جلب": "webtest.app.TestApp.get",
    "ويبتيست_اب_تيست_اب_جلب_اوثوريزاتيون": "webtest.app.TestApp.get_authorization",
    "ويبتيست_اب_تيست_اب_خيارات": "webtest.app.TestApp.options",
    "ويبتيست_اب_تيست_اب_دو_ريكويست": "webtest.app.TestApp.do_request",
    "ويبتيست_اب_تيست_اب_رأس": "webtest.app.TestApp.head",
    "ويبتيست_اب_تيست_اب_ريسيت": "webtest.app.TestApp.reset",
    "ويبتيست_اب_تيست_اب_ريكويست": "webtest.app.TestApp.request",
    "ويبتيست_اب_تيست_اب_ضبط_اوثوريزاتيون": "webtest.app.TestApp.set_authorization",
    "ويبتيست_اب_تيست_اب_ضبط_بارسير_فيتوريس": "webtest.app.TestApp.set_parser_features",
    "ويبتيست_اب_تيست_اب_ضبط_كوكي": "webtest.app.TestApp.set_cookie",
    "ويبتيست_اب_تيست_اب_ينكود_مولتيبارت": "webtest.app.TestApp.encode_multipart",
    "ويبتيست_اب_تيست_ريكويست": "webtest.app.TestRequest",
    "ويبتيست_اب_كوكي_بوليسي": "webtest.app.CookiePolicy",
    "ويبتيست_اب_كوكي_بوليسي_ريتورن_وك_دومين": "webtest.app.CookiePolicy.return_ok_domain",
    "ويبتيست_اب_كوكي_بوليسي_ضبط_وك_دومين": "webtest.app.CookiePolicy.set_ok_domain",
    "ويبتيست_ديبوجاب_ديبوج_اب": "webtest.debugapp.DebugApp",
    "ويبتيست_ديبوجاب_ماك_ديبوج_اب": "webtest.debugapp.make_debug_app",
    "ويبتيست_ريسبونس_تيست_ريسبونس": "webtest.response.TestResponse",
    "ويبتيست_ريسبونس_تيست_ريسبونس_بي_كويري": "webtest.response.TestResponse.PyQuery",
    "ويبتيست_ريسبونس_تيست_ريسبونس_جوتو": "webtest.response.TestResponse.goto",
    "ويبتيست_ريسبونس_تيست_ريسبونس_شوبروسير": "webtest.response.TestResponse.showbrowser",
    "ويبتيست_ريسبونس_تيست_ريسبونس_فولو": "webtest.response.TestResponse.follow",
    "ويبتيست_ريسبونس_تيست_ريسبونس_كليك": "webtest.response.TestResponse.click",
    "ويبتيست_ريسبونس_تيست_ريسبونس_كليكبوتون": "webtest.response.TestResponse.clickbutton",
    "ويبتيست_ريسبونس_تيست_ريسبونس_موستكونتين": "webtest.response.TestResponse.mustcontain",
    "ويبتيست_ريسبونس_تيست_ريسبونس_ميب_فولو": "webtest.response.TestResponse.maybe_follow",
    "ويبتيست_ريسبونس_تيست_ريسبونس_هتمل": "webtest.response.TestResponse.html",
    "ويبتيست_سيل_سيلينيوم": "webtest.sel.selenium",
    "ويبتيست_سيل_سيلينيوم_اب": "webtest.sel.SeleniumApp",
    "ويبتيست_فورمس_تشيكبوكس": "webtest.forms.Checkbox",
    "ويبتيست_فورمس_تشيكبوكس_تشيكيد_جلب": "webtest.forms.Checkbox.checked__get",
    "ويبتيست_فورمس_تشيكبوكس_تشيكيد_ضبط": "webtest.forms.Checkbox.checked__set",
    "ويبتيست_فورمس_تشيكبوكس_قيمة_جلب": "webtest.forms.Checkbox.value__get",
    "ويبتيست_فورمس_تشيكبوكس_قيمة_ضبط": "webtest.forms.Checkbox.value__set",
    "ويبتيست_فورمس_تيكستاري": "webtest.forms.Textarea",
    "ويبتيست_فورمس_راديو": "webtest.forms.Radio",
    "ويبتيست_فورمس_راديو_قيمة_جلب": "webtest.forms.Radio.value__get",
    "ويبتيست_فورمس_سوبميت": "webtest.forms.Submit",
    "ويبتيست_فورمس_سوبميت_قيمة_جلب": "webtest.forms.Submit.value__get",
    "ويبتيست_فورمس_سوبميت_قيمة_ضبط": "webtest.forms.Submit.value__set",
    "ويبتيست_فورمس_سوبميت_قيمة_يف_سوبميتيد": "webtest.forms.Submit.value_if_submitted",
    "ويبتيست_فورمس_سيليكت": "webtest.forms.Select",
    "ويبتيست_فورمس_سيليكت_سيليكت": "webtest.forms.Select.select",
    "ويبتيست_فورمس_سيليكت_فورك_قيمة": "webtest.forms.Select.force_value",
    "ويبتيست_فورمس_سيليكت_قيمة_جلب": "webtest.forms.Select.value__get",
    "ويبتيست_فورمس_سيليكت_قيمة_ضبط": "webtest.forms.Select.value__set",
    "ويبتيست_فورمس_فورم": "webtest.forms.Form",
    "ويبتيست_فورمس_فورم_جلب": "webtest.forms.Form.get",
    "ويبتيست_فورمس_فورم_سوبميت": "webtest.forms.Form.submit",
    "ويبتيست_فورمس_فورم_سوبميت_فيلدس": "webtest.forms.Form.submit_fields",
    "ويبتيست_فورمس_فورم_سيليكت": "webtest.forms.Form.select",
    "ويبتيست_فورمس_فورم_سيليكت_مولتيبل": "webtest.forms.Form.select_multiple",
    "ويبتيست_فورمس_فورم_ضبط": "webtest.forms.Form.set",
    "ويبتيست_فورمس_فورم_لينت": "webtest.forms.Form.lint",
    "ويبتيست_فورمس_فورم_وبلود_فيلدس": "webtest.forms.Form.upload_fields",
    "ويبتيست_فورمس_فيلد": "webtest.forms.Field",
    "ويبتيست_فورمس_فيلد_فورك_قيمة": "webtest.forms.Field.force_value",
    "ويبتيست_فورمس_فيلد_قيمة_جلب": "webtest.forms.Field.value__get",
    "ويبتيست_فورمس_فيلد_قيمة_ضبط": "webtest.forms.Field.value__set",
    "ويبتيست_فورمس_ملف": "webtest.forms.File",
    "ويبتيست_فورمس_ملف_قيمة_جلب": "webtest.forms.File.value__get",
    "ويبتيست_فورمس_مولتيبل_سيليكت": "webtest.forms.MultipleSelect",
    "ويبتيست_فورمس_مولتيبل_سيليكت_سيليكت_مولتيبل": "webtest.forms.MultipleSelect.select_multiple",
    "ويبتيست_فورمس_مولتيبل_سيليكت_فورك_قيمة": "webtest.forms.MultipleSelect.force_value",
    "ويبتيست_فورمس_مولتيبل_سيليكت_قيمة_جلب": "webtest.forms.MultipleSelect.value__get",
    "ويبتيست_فورمس_مولتيبل_سيليكت_قيمة_ضبط": "webtest.forms.MultipleSelect.value__set",
    "ويبتيست_فورمس_نص": "webtest.forms.Text",
    "ويبتيست_فورمس_نو_قيمة": "webtest.forms.NoValue",
    "ويبتيست_فورمس_هيدين": "webtest.forms.Hidden",
    "ويبتيست_فورمس_وبلود": "webtest.forms.Upload",
    "ويبتيست_فورمس_يميل": "webtest.forms.Email",
    "ويبتيست_كومبات_إلى_بايتات": "webtest.compat.to_bytes",
    "ويبتيست_كومبات_برينت_ستدير": "webtest.compat.print_stderr",
    "ويبتيست_كومبات_يسكاب_كوكي_قيمة": "webtest.compat.escape_cookie_value",
    "ويبتيست_لينت_WSGI_وارنينج": "webtest.lint.WSGIWarning",
    "ويبتيست_لينت_إلى_نص": "webtest.lint.to_string",
    "ويبتيست_لينت_اكتب_غلاف": "webtest.lint.WriteWrapper",
    "ويبتيست_لينت_تشيك_ستاتوس": "webtest.lint.check_status",
    "ويبتيست_لينت_تشيك_كونتينت_نوع": "webtest.lint.check_content_type",
    "ويبتيست_لينت_تشيك_مكرر": "webtest.lint.check_iterator",
    "ويبتيست_لينت_تشيك_هيديرس": "webtest.lint.check_headers",
    "ويبتيست_لينت_تشيك_يرورس": "webtest.lint.check_errors",
    "ويبتيست_لينت_تشيك_يكسك_معلومات": "webtest.lint.check_exc_info",
    "ويبتيست_لينت_تشيك_ينبوت": "webtest.lint.check_input",
    "ويبتيست_لينت_تشيك_ينفيرون": "webtest.lint.check_environ",
    "ويبتيست_لينت_خطأ_غلاف": "webtest.lint.ErrorWrapper",
    "ويبتيست_لينت_خطأ_غلاف_أغلق": "webtest.lint.ErrorWrapper.close",
    "ويبتيست_لينت_خطأ_غلاف_اكتب": "webtest.lint.ErrorWrapper.write",
    "ويبتيست_لينت_خطأ_غلاف_فلوش": "webtest.lint.ErrorWrapper.flush",
    "ويبتيست_لينت_خطأ_غلاف_وريتيلينيس": "webtest.lint.ErrorWrapper.writelines",
    "ويبتيست_لينت_مكرر_غلاف": "webtest.lint.IteratorWrapper",
    "ويبتيست_لينت_مكرر_غلاف_أغلق": "webtest.lint.IteratorWrapper.close",
    "ويبتيست_لينت_مكرر_غلاف_التالي": "webtest.lint.IteratorWrapper.next",
    "ويبتيست_لينت_ميدليوار": "webtest.lint.middleware",
    "ويبتيست_لينت_ينبوت_غلاف": "webtest.lint.InputWrapper",
    "ويبتيست_لينت_ينبوت_غلاف_أغلق": "webtest.lint.InputWrapper.close",
    "ويبتيست_لينت_ينبوت_غلاف_ابحث": "webtest.lint.InputWrapper.seek",
    "ويبتيست_لينت_ينبوت_غلاف_اقرأ": "webtest.lint.InputWrapper.read",
    "ويبتيست_لينت_ينبوت_غلاف_ريدلين": "webtest.lint.InputWrapper.readline",
    "ويبتيست_لينت_ينبوت_غلاف_ريدلينيس": "webtest.lint.InputWrapper.readlines",
    "ويبتيست_هتب_تشيك_سيرفير": "webtest.http.check_server",
    "ويبتيست_هتب_جلب_فري_بورت": "webtest.http.get_free_port",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير": "webtest.http.StopableWSGIServer",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير_إنشاء": "webtest.http.StopableWSGIServer.create",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير_انتظار": "webtest.http.StopableWSGIServer.wait",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير_شغّل": "webtest.http.StopableWSGIServer.run",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير_شوتدون": "webtest.http.StopableWSGIServer.shutdown",
    "ويبتيست_هتب_ستوبابل_WSGI_سيرفير_غلاف": "webtest.http.StopableWSGIServer.wrapper",
    "ويبتيست_وتيلس_بويلد_بارامس": "webtest.utils.build_params",
    "ويبتيست_وتيلس_جسون_ميثود": "webtest.utils.json_method",
    "ويبتيست_وتيلس_سترينجيفي": "webtest.utils.stringify",
    "ويبتيست_وتيلس_ماك_باتيرن": "webtest.utils.make_pattern",
    "ويبتيست_وتيلس_ينكود_بارامس": "webtest.utils.encode_params",
    "ويبتيست_يكست_كاسبيرجس": "webtest.ext.casperjs",
}

WEBTEST_CONSTS = {
    "ويبتيست_لينت_SLASH": "webtest.lint.SLASH",
}

IMPORT_MODULES = ['webtest', 'webtest.app', 'webtest.compat', 'webtest.debugapp', 'webtest.ext', 'webtest.forms', 'webtest.http', 'webtest.lint', 'webtest.response', 'webtest.sel', 'webtest.utils']
IMPORT_CHECK = r"(?<![\w.])(?:webtest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBTEST_HELP = [
    "# webtest - مكتبة webtest للغة APL",
]

_WEBTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webtest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBTEST_CONSTS:
        return WEBTEST_CONSTS[word]
    if word in WEBTEST_FUNCS:
        return WEBTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBTEST_TOKEN.sub(_webtest_replace, text)
