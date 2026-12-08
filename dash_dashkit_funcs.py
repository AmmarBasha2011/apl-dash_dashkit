"""مولّد تلقائياً — مكتبة dash_dashkit لـ APL.

مكتبة dashkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dashkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DASH_DASHKIT_FUNCS = {
    "داشكيت_بوتونس_بريماري_بوتون": "dashkit.buttons.PrimaryButton",
    "داشكيت_بوتونس_سيكونداري_بوتون": "dashkit.buttons.SecondaryButton",
    "داشكيت_بوتونس_يكون_بوتون": "dashkit.buttons.IconButton",
    "داشكيت_تابل_تابل": "dashkit.table.Table",
    "داشكيت_تابل_تابل_ويث_إحصاءات": "dashkit.table.TableWithStats",
    "داشكيت_ثيم_ماناجير_إنشاء_ثيم_توجل": "dashkit.theme_manager.create_theme_toggle",
    "داشكيت_ثيم_ماناجير_ثيم_ماناجير": "dashkit.theme_manager.ThemeManager",
    "داشكيت_سيتوب_اب": "dashkit.setup_app",
    "داشكيت_سيديبار_إنشاء_سيديبار": "dashkit.sidebar.create_sidebar",
    "داشكيت_كارد_تشارت_كارد": "dashkit.card.ChartCard",
    "داشكيت_كارد_كارد": "dashkit.card.Card",
    "داشكيت_كارد_كارد_تيتل": "dashkit.card.CardTitle",
    "داشكيت_كارد_كارد_تيتل_ويث_يكون": "dashkit.card.CardTitleWithIcon",
    "داشكيت_كارد_كارد_سوبتيتل": "dashkit.card.CardSubtitle",
    "داشكيت_كارد_كارد_فوتير": "dashkit.card.CardFooter",
    "داشكيت_كارد_متري_كارد": "dashkit.card.MetricCard",
    "داشكيت_كالاوت_تيب_كالاوت": "dashkit.callout.TipCallout",
    "داشكيت_كالاوت_كالاوت": "dashkit.callout.Callout",
    "داشكيت_كالاوت_كاوتيون_كالاوت": "dashkit.callout.CautionCallout",
    "داشكيت_كالاوت_نوت_كالاوت": "dashkit.callout.NoteCallout",
    "داشكيت_كالاوت_وارنينج_كالاوت": "dashkit.callout.WarningCallout",
    "داشكيت_كالاوت_يمبورتانت_كالاوت": "dashkit.callout.ImportantCallout",
    "داشكيت_لوجو_براند_هيدير": "dashkit.logo.BrandHeader",
    "داشكيت_لوجو_لوجو_سيكتيون": "dashkit.logo.LogoSection",
    "داشكيت_لياوت_إنشاء_لياوت": "dashkit.layout.create_layout",
    "داشكيت_ماركدون_ريبورت_ماركدون_ريبورت": "dashkit.markdown_report.MarkdownReport",
    "داشكيت_نافيجاتيون_أساس_نافيجاتيون_بار": "dashkit.navigation.BaseNavigationBar",
    "داشكيت_نافيجاتيون_أساس_نافيجاتيون_بار_ريندير": "dashkit.navigation.BaseNavigationBar.render",
    "داشكيت_نافيجاتيون_أساس_نافيجاتيون_بار_ريندير_عنصر": "dashkit.navigation.BaseNavigationBar.render_item",
    "داشكيت_نافيجاتيون_توب_نافيجاتيون_بار": "dashkit.navigation.TopNavigationBar",
    "داشكيت_نافيجاتيون_توب_نافيجاتيون_بار_ريندير": "dashkit.navigation.TopNavigationBar.render",
    "داشكيت_نافيجاتيون_سيديبار_نافيجاتيون": "dashkit.navigation.SidebarNavigation",
    "داشكيت_نافيجاتيون_سيديبار_نافيجاتيون_إنشاء_سيكتيون": "dashkit.navigation.SidebarNavigation.create_section",
    "داشكيت_نافيجاتيون_سيديبار_نافيجاتيون_إنشاء_كولابسيبل_ناف_عنصر": "dashkit.navigation.SidebarNavigation.create_collapsible_nav_item",
    "داشكيت_نافيجاتيون_سيديبار_نافيجاتيون_إنشاء_ناف_عنصر": "dashkit.navigation.SidebarNavigation.create_nav_item",
    "داشكيت_نافيجاتيون_سيديبار_نافيجاتيون_ريندير": "dashkit.navigation.SidebarNavigation.render",
    "داشكيت_نافيجاتيون_صفّي_بار": "dashkit.navigation.FilterBar",
    "داشكيت_نافيجاتيون_صفّي_بار_ريندير": "dashkit.navigation.FilterBar.render",
    "داشكيت_هيدير_إنشاء_هيدير": "dashkit.header.create_header",
}

DASH_DASHKIT_CONSTS = {
}

IMPORT_MODULES = ['dashkit', 'dashkit.buttons', 'dashkit.callout', 'dashkit.card', 'dashkit.header', 'dashkit.layout', 'dashkit.logo', 'dashkit.markdown_report', 'dashkit.navigation', 'dashkit.sidebar', 'dashkit.table', 'dashkit.theme_manager']
IMPORT_CHECK = r"(?<![\w.])(?:dashkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DASH_DASHKIT_HELP = [
    "# dash_dashkit - مكتبة dashkit للغة APL",
]

_DASH_DASHKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dash_dashkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DASH_DASHKIT_CONSTS:
        return DASH_DASHKIT_CONSTS[word]
    if word in DASH_DASHKIT_FUNCS:
        return DASH_DASHKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DASH_DASHKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DASH_DASHKIT_TOKEN.sub(_dash_dashkit_replace, text)
