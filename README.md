# مكتبة resmon_t للغة APL

مكتبة srm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `srm`.

## التثبيت

```
عمار مكتبة تحميل resmon_t
```

أو من داخل مشروعك:

```apl
استورد srm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `srm`، فلازم تكون متسطبة:

```
pip install resmon-t
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سرم_كلي_ديسبلي` | `srm.cli.display` | دالة |
| `سرم_كلي_مين` | `srm.cli.main` | دالة |
| `سرم_موديلس_CPU_ميتريكس` | `srm.models.CPUMetrics` | دالة |
| `سرم_موديلس_CPU_ميتريكس_إلى_قاموس` | `srm.models.CPUMetrics.to_dict` | دالة |
| `سرم_موديلس_بروسيس_معلومات` | `srm.models.ProcessInfo` | دالة |
| `سرم_موديلس_بروسيس_معلومات_إلى_قاموس` | `srm.models.ProcessInfo.to_dict` | دالة |
| `سرم_موديلس_ديسك_متري` | `srm.models.DiskMetric` | دالة |
| `سرم_موديلس_ديسك_متري_إلى_قاموس` | `srm.models.DiskMetric.to_dict` | دالة |
| `سرم_موديلس_ديسك_ميتريكس` | `srm.models.DiskMetrics` | دالة |
| `سرم_موديلس_ديسك_ميتريكس_إلى_قاموس` | `srm.models.DiskMetrics.to_dict` | دالة |
| `سرم_موديلس_كل_ميتريكس` | `srm.models.AllMetrics` | دالة |
| `سرم_موديلس_كل_ميتريكس_إلى_جسون` | `srm.models.AllMetrics.to_json` | دالة |
| `سرم_موديلس_كل_ميتريكس_إلى_قاموس` | `srm.models.AllMetrics.to_dict` | دالة |
| `سرم_موديلس_ميموري_ميتريكس` | `srm.models.MemoryMetrics` | دالة |
| `سرم_موديلس_ميموري_ميتريكس_إلى_قاموس` | `srm.models.MemoryMetrics.to_dict` | دالة |
| `سرم_موديلس_نيتورك_ميتريكس` | `srm.models.NetworkMetrics` | دالة |
| `سرم_موديلس_نيتورك_ميتريكس_إلى_قاموس` | `srm.models.NetworkMetrics.to_dict` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور` | `srm.monitor.ResourceMonitor` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_توب_بروسيسيس` | `srm.monitor.ResourceMonitor.top_processes` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_ديسك_وساج` | `srm.monitor.ResourceMonitor.disk_usage` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_كبو_وساج` | `srm.monitor.ResourceMonitor.cpu_usage` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_كل_ميتريكس` | `srm.monitor.ResourceMonitor.all_metrics` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_ميموري_معلومات` | `srm.monitor.ResourceMonitor.memory_info` | دالة |
| `سرم_مونيتور_ريساورك_مونيتور_نيتورك_معلومات` | `srm.monitor.ResourceMonitor.network_info` | دالة |
