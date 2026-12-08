"""مولّد تلقائياً — مكتبة resmon_t لـ APL.

مكتبة srm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية srm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESMON_T_FUNCS = {
    "سرم_كلي_ديسبلي": "srm.cli.display",
    "سرم_كلي_مين": "srm.cli.main",
    "سرم_موديلس_CPU_ميتريكس": "srm.models.CPUMetrics",
    "سرم_موديلس_CPU_ميتريكس_إلى_قاموس": "srm.models.CPUMetrics.to_dict",
    "سرم_موديلس_بروسيس_معلومات": "srm.models.ProcessInfo",
    "سرم_موديلس_بروسيس_معلومات_إلى_قاموس": "srm.models.ProcessInfo.to_dict",
    "سرم_موديلس_ديسك_متري": "srm.models.DiskMetric",
    "سرم_موديلس_ديسك_متري_إلى_قاموس": "srm.models.DiskMetric.to_dict",
    "سرم_موديلس_ديسك_ميتريكس": "srm.models.DiskMetrics",
    "سرم_موديلس_ديسك_ميتريكس_إلى_قاموس": "srm.models.DiskMetrics.to_dict",
    "سرم_موديلس_كل_ميتريكس": "srm.models.AllMetrics",
    "سرم_موديلس_كل_ميتريكس_إلى_جسون": "srm.models.AllMetrics.to_json",
    "سرم_موديلس_كل_ميتريكس_إلى_قاموس": "srm.models.AllMetrics.to_dict",
    "سرم_موديلس_ميموري_ميتريكس": "srm.models.MemoryMetrics",
    "سرم_موديلس_ميموري_ميتريكس_إلى_قاموس": "srm.models.MemoryMetrics.to_dict",
    "سرم_موديلس_نيتورك_ميتريكس": "srm.models.NetworkMetrics",
    "سرم_موديلس_نيتورك_ميتريكس_إلى_قاموس": "srm.models.NetworkMetrics.to_dict",
    "سرم_مونيتور_ريساورك_مونيتور": "srm.monitor.ResourceMonitor",
    "سرم_مونيتور_ريساورك_مونيتور_توب_بروسيسيس": "srm.monitor.ResourceMonitor.top_processes",
    "سرم_مونيتور_ريساورك_مونيتور_ديسك_وساج": "srm.monitor.ResourceMonitor.disk_usage",
    "سرم_مونيتور_ريساورك_مونيتور_كبو_وساج": "srm.monitor.ResourceMonitor.cpu_usage",
    "سرم_مونيتور_ريساورك_مونيتور_كل_ميتريكس": "srm.monitor.ResourceMonitor.all_metrics",
    "سرم_مونيتور_ريساورك_مونيتور_ميموري_معلومات": "srm.monitor.ResourceMonitor.memory_info",
    "سرم_مونيتور_ريساورك_مونيتور_نيتورك_معلومات": "srm.monitor.ResourceMonitor.network_info",
}

RESMON_T_CONSTS = {
}

IMPORT_MODULES = ['srm', 'srm.cli', 'srm.models', 'srm.monitor']
IMPORT_CHECK = r"(?<![\w.])(?:srm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESMON_T_HELP = [
    "# resmon_t - مكتبة srm للغة APL",
]

_RESMON_T_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _resmon_t_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESMON_T_CONSTS:
        return RESMON_T_CONSTS[word]
    if word in RESMON_T_FUNCS:
        return RESMON_T_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESMON_T_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESMON_T_TOKEN.sub(_resmon_t_replace, text)
