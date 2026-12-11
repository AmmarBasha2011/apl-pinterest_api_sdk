"""مولّد تلقائياً — مكتبة pinterest_api_sdk لـ APL.

مكتبة pinterest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pinterest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINTEREST_API_SDK_FUNCS = {
    "بينتيريست_ادس_اد_اكاونتس_اد_اكاونت": "pinterest.ads.ad_accounts.AdAccount",
    "بينتيريست_ادس_اد_اكاونتس_اد_اكاونت_إنشاء": "pinterest.ads.ad_accounts.AdAccount.create",
    "بينتيريست_ادس_اد_اكاونتس_اد_اكاونت_قائمة_اودينسيس": "pinterest.ads.ad_accounts.AdAccount.list_audiences",
    "بينتيريست_ادس_اد_اكاونتس_اد_اكاونت_قائمة_كامبيجنس": "pinterest.ads.ad_accounts.AdAccount.list_campaigns",
    "بينتيريست_ادس_اد_اكاونتس_اد_اكاونت_قائمة_كوستومير_ليستس": "pinterest.ads.ad_accounts.AdAccount.list_customer_lists",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع": "pinterest.ads.ad_groups.AdGroup",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_إنشاء": "pinterest.ads.ad_groups.AdGroup.create",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_جلب_كل": "pinterest.ads.ad_groups.AdGroup.get_all",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_حدّث_فيلدس": "pinterest.ads.ad_groups.AdGroup.update_fields",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_ديسابل_اوتو_تارجيتينج": "pinterest.ads.ad_groups.AdGroup.disable_auto_targeting",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_قائمة_ادس": "pinterest.ads.ad_groups.AdGroup.list_ads",
    "بينتيريست_ادس_اد_جراوبس_اد_جمّع_ينابل_اوتو_تارجيتينج": "pinterest.ads.ad_groups.AdGroup.enable_auto_targeting",
    "بينتيريست_ادس_ادس_اد": "pinterest.ads.ads.Ad",
    "بينتيريست_ادس_ادس_اد_إنشاء": "pinterest.ads.ads.Ad.create",
    "بينتيريست_ادس_ادس_اد_جلب_كل": "pinterest.ads.ads.Ad.get_all",
    "بينتيريست_ادس_ادس_اد_حدّث_فيلدس": "pinterest.ads.ads.Ad.update_fields",
    "بينتيريست_ادس_اودينسيس_اودينك": "pinterest.ads.audiences.Audience",
    "بينتيريست_ادس_اودينسيس_اودينك_إنشاء": "pinterest.ads.audiences.Audience.create",
    "بينتيريست_ادس_اودينسيس_اودينك_جلب_كل": "pinterest.ads.audiences.Audience.get_all",
    "بينتيريست_ادس_اودينسيس_اودينك_حدّث_فيلدس": "pinterest.ads.audiences.Audience.update_fields",
    "بينتيريست_ادس_كامبيجنس_كامبيجن": "pinterest.ads.campaigns.Campaign",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_إنشاء": "pinterest.ads.campaigns.Campaign.create",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_ارتشيف": "pinterest.ads.campaigns.Campaign.archive",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_باوس": "pinterest.ads.campaigns.Campaign.pause",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_جلب_ديلي_بودجيت": "pinterest.ads.campaigns.Campaign.get_daily_budget",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_جلب_كل": "pinterest.ads.campaigns.Campaign.get_all",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_جلب_ليفيتيم_بودجيت": "pinterest.ads.campaigns.Campaign.get_lifetime_budget",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_حدّث_فيلدس": "pinterest.ads.campaigns.Campaign.update_fields",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_ضبط_ديلي_بودجيت": "pinterest.ads.campaigns.Campaign.set_daily_budget",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_ضبط_ليفيتيم_بودجيت": "pinterest.ads.campaigns.Campaign.set_lifetime_budget",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_فعّل": "pinterest.ads.campaigns.Campaign.activate",
    "بينتيريست_ادس_كامبيجنس_كامبيجن_قائمة_اد_جراوبس": "pinterest.ads.campaigns.Campaign.list_ad_groups",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة": "pinterest.ads.customer_lists.CustomerList",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة_أضف_ريكورد": "pinterest.ads.customer_lists.CustomerList.add_record",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة_إنشاء": "pinterest.ads.customer_lists.CustomerList.create",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة_احذف_ريكورد": "pinterest.ads.customer_lists.CustomerList.remove_record",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة_جلب_كل": "pinterest.ads.customer_lists.CustomerList.get_all",
    "بينتيريست_ادس_كوستومير_ليستس_كوستومير_قائمة_حدّث_فيلدس": "pinterest.ads.customer_lists.CustomerList.update_fields",
    "بينتيريست_ادس_كونفيرسيون_تاجس_كونفيرسيون_تاج": "pinterest.ads.conversion_tags.ConversionTag",
    "بينتيريست_ادس_كونفيرسيون_تاجس_كونفيرسيون_تاج_إنشاء": "pinterest.ads.conversion_tags.ConversionTag.create",
    "بينتيريست_ادس_كونفيرسيون_تاجس_كونفيرسيون_تاج_جلب_باج_فيسيت_كونفيرسيون_تاج_يفينتس": "pinterest.ads.conversion_tags.ConversionTag.get_page_visit_conversion_tag_events",
    "بينتيريست_ادس_كونفيرسيون_تاجس_كونفيرسيون_تاج_جلب_كل": "pinterest.ads.conversion_tags.ConversionTag.get_all",
    "بينتيريست_ادس_كونفيرسيون_تاجس_كونفيرسيون_تاج_جلب_وكبم_يليجيبل_كونفيرسيون_تاج_يفينتس": "pinterest.ads.conversion_tags.ConversionTag.get_ocpm_eligible_conversion_tag_events",
    "بينتيريست_ادس_كونفيرسيون_يفينتس_كونفيرسيون": "pinterest.ads.conversion_events.Conversion",
    "بينتيريست_ادس_كونفيرسيون_يفينتس_كونفيرسيون_إنشاء_كونفيرسيون_يفينت": "pinterest.ads.conversion_events.Conversion.create_conversion_event",
    "بينتيريست_ادس_كونفيرسيون_يفينتس_كونفيرسيون_سيند_كونفيرسيون_يفينتس": "pinterest.ads.conversion_events.Conversion.send_conversion_events",
    "بينتيريست_ادس_كيوردس_كيورد": "pinterest.ads.keywords.Keyword",
    "بينتيريست_ادس_كيوردس_كيورد_إنشاء": "pinterest.ads.keywords.Keyword.create",
    "بينتيريست_ادس_كيوردس_كيورد_جلب_كل": "pinterest.ads.keywords.Keyword.get_all",
    "بينتيريست_ادس_كيوردس_كيورد_حدّث_فيلدس": "pinterest.ads.keywords.Keyword.update_fields",
    "بينتيريست_بين_جلب_إعداد_مين": "pinterest.bin.get_config.main",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت": "pinterest.client.PinterestSDKClient",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_إنشاء_افتراضي_كلينت": "pinterest.client.PinterestSDKClient.create_default_client",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_إنشاء_كلينت_ويث_توكين": "pinterest.client.PinterestSDKClient.create_client_with_token",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_إنشاء_كلينت_ويث_ريفريش_توكين": "pinterest.client.PinterestSDKClient.create_client_with_refresh_token",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_ضبط_افتراضي_اكسيس_توكين": "pinterest.client.PinterestSDKClient.set_default_access_token",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_ضبط_افتراضي_ريفريش_توكين": "pinterest.client.PinterestSDKClient.set_default_refresh_token",
    "بينتيريست_كلينت_بينتيريست_SDK_كلينت_ضبط_افتراضي_كلينت": "pinterest.client.PinterestSDKClient.set_default_client",
    "بينتيريست_وتيلس_أساس_موديل_بينتيريست_أساس_موديل": "pinterest.utils.base_model.PinterestBaseModel",
    "بينتيريست_وتيلس_بوكمارك_بوكمارك": "pinterest.utils.bookmark.Bookmark",
    "بينتيريست_وتيلس_بوكمارك_بوكمارك_جلب_التالي": "pinterest.utils.bookmark.Bookmark.get_next",
    "بينتيريست_وتيلس_بوكمارك_بوكمارك_جلب_بوكمارك_توكين": "pinterest.utils.bookmark.Bookmark.get_bookmark_token",
    "بينتيريست_وتيلس_حمّل_جسون_إعداد_حمّل_جسون_إعداد": "pinterest.utils.load_json_config.load_json_config",
    "بينتيريست_وتيلس_حمّل_جسون_إعداد_حمّل_جسون_إعداد_فروم_سينجل_ينف_فار": "pinterest.utils.load_json_config.load_json_config_from_single_env_var",
    "بينتيريست_وتيلس_خطأ_هاندلينج_فيريفي_ابي_ريسبونس": "pinterest.utils.error_handling.verify_api_response",
    "بينتيريست_وتيلس_ريفريش_اكسيس_توكين_جلب_جديد_اكسيس_توكين": "pinterest.utils.refresh_access_token.get_new_access_token",
    "بينتيريست_وتيلس_سدك_يكسيبتيونس_سدك_استثناء": "pinterest.utils.sdk_exceptions.SdkException",
    "بينتيريست_ورجانيك_بوردس_بورد": "pinterest.organic.boards.Board",
    "بينتيريست_ورجانيك_بوردس_بورد_إنشاء": "pinterest.organic.boards.Board.create",
    "بينتيريست_ورجانيك_بوردس_بورد_إنشاء_سيكتيون": "pinterest.organic.boards.Board.create_section",
    "بينتيريست_ورجانيك_بوردس_بورد_احذف": "pinterest.organic.boards.Board.delete",
    "بينتيريست_ورجانيك_بوردس_بورد_احذف_سيكتيون": "pinterest.organic.boards.Board.delete_section",
    "بينتيريست_ورجانيك_بوردس_بورد_جلب_كل": "pinterest.organic.boards.Board.get_all",
    "بينتيريست_ورجانيك_بوردس_بورد_حدّث_سيكتيون": "pinterest.organic.boards.Board.update_section",
    "بينتيريست_ورجانيك_بوردس_بورد_حدّث_فيلدس": "pinterest.organic.boards.Board.update_fields",
    "بينتيريست_ورجانيك_بوردس_بورد_سيكتيون": "pinterest.organic.boards.BoardSection",
    "بينتيريست_ورجانيك_بوردس_بورد_سيكتيون_إنشاء": "pinterest.organic.boards.BoardSection.create",
    "بينتيريست_ورجانيك_بوردس_بورد_سيكتيون_احذف": "pinterest.organic.boards.BoardSection.delete",
    "بينتيريست_ورجانيك_بوردس_بورد_سيكتيون_جلب_كل": "pinterest.organic.boards.BoardSection.get_all",
    "بينتيريست_ورجانيك_بوردس_بورد_سيكتيون_حدّث": "pinterest.organic.boards.BoardSection.update",
    "بينتيريست_ورجانيك_بوردس_بورد_قائمة_بينس": "pinterest.organic.boards.Board.list_pins",
    "بينتيريست_ورجانيك_بوردس_بورد_قائمة_سيكتيونس": "pinterest.organic.boards.Board.list_sections",
    "بينتيريست_ورجانيك_بوردس_بورد_ماك_بوبليك": "pinterest.organic.boards.Board.make_public",
    "بينتيريست_ورجانيك_بوردس_بورد_ماك_سيكريت": "pinterest.organic.boards.Board.make_secret",
    "بينتيريست_ورجانيك_بينس_بين": "pinterest.organic.pins.Pin",
    "بينتيريست_ورجانيك_بينس_بين_إنشاء": "pinterest.organic.pins.Pin.create",
    "بينتيريست_ورجانيك_بينس_بين_احذف": "pinterest.organic.pins.Pin.delete",
    "بينتيريست_ورجانيك_بينس_بين_جلب_كل": "pinterest.organic.pins.Pin.get_all",
    "بينتيريست_ورجانيك_بينس_بين_ساف": "pinterest.organic.pins.Pin.save",
}

PINTEREST_API_SDK_CONSTS = {
    "بينتيريست_إعداد_افتراضي_ديسابل_فاليداتيونس": "pinterest.config.DEFAULT_DISABLE_VALIDATIONS",
    "بينتيريست_إعداد_بينتيريست_API_URI": "pinterest.config.PINTEREST_API_URI",
    "بينتيريست_إعداد_بينتيريست_APP_ID": "pinterest.config.PINTEREST_APP_ID",
    "بينتيريست_إعداد_بينتيريست_APP_سيكريت": "pinterest.config.PINTEREST_APP_SECRET",
    "بينتيريست_إعداد_بينتيريست_DEBUG": "pinterest.config.PINTEREST_DEBUG",
    "بينتيريست_إعداد_بينتيريست_PORT": "pinterest.config.PINTEREST_PORT",
    "بينتيريست_إعداد_بينتيريست_SCOPE": "pinterest.config.PINTEREST_SCOPE",
    "بينتيريست_إعداد_بينتيريست_SDK_فيرسيون": "pinterest.config.PINTEREST_SDK_VERSION",
    "بينتيريست_إعداد_بينتيريست_STATE": "pinterest.config.PINTEREST_STATE",
    "بينتيريست_إعداد_بينتيريست_USER_AGENT": "pinterest.config.PINTEREST_USER_AGENT",
    "بينتيريست_إعداد_بينتيريست_اكسيس_TOKEN_JSON_PATH": "pinterest.config.PINTEREST_ACCESS_TOKEN_JSON_PATH",
    "بينتيريست_إعداد_بينتيريست_ديسابليد_كلينت_SIDE_فاليداتيونس": "pinterest.config.PINTEREST_DISABLED_CLIENT_SIDE_VALIDATIONS",
    "بينتيريست_إعداد_بينتيريست_ريديريكت_URI": "pinterest.config.PINTEREST_REDIRECT_URI",
    "بينتيريست_إعداد_بينتيريست_ريسبونس_TYPE": "pinterest.config.PINTEREST_RESPONSE_TYPE",
    "بينتيريست_إعداد_بينتيريست_كلينت_ID": "pinterest.config.PINTEREST_CLIENT_ID",
    "بينتيريست_إعداد_بينتيريست_لوجير_فورمات": "pinterest.config.PINTEREST_LOGGER_FORMAT",
}

IMPORT_MODULES = ['pinterest', 'pinterest.ads.ad_accounts', 'pinterest.ads.ad_groups', 'pinterest.ads.ads', 'pinterest.ads.audiences', 'pinterest.ads.campaigns', 'pinterest.ads.conversion_events', 'pinterest.ads.conversion_tags', 'pinterest.ads.customer_lists', 'pinterest.ads.keywords', 'pinterest.bin.get_config', 'pinterest.client', 'pinterest.config', 'pinterest.organic.boards', 'pinterest.organic.pins', 'pinterest.utils.base_model', 'pinterest.utils.bookmark', 'pinterest.utils.error_handling', 'pinterest.utils.load_json_config', 'pinterest.utils.refresh_access_token', 'pinterest.utils.sdk_exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:pinterest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINTEREST_API_SDK_HELP = [
    "# pinterest_api_sdk - مكتبة pinterest للغة APL",
]

_PINTEREST_API_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pinterest_api_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINTEREST_API_SDK_CONSTS:
        return PINTEREST_API_SDK_CONSTS[word]
    if word in PINTEREST_API_SDK_FUNCS:
        return PINTEREST_API_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINTEREST_API_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINTEREST_API_SDK_TOKEN.sub(_pinterest_api_sdk_replace, text)
