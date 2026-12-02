# Read-only public API example

The example targets the published Core v1.1.0 [content route](https://github.com/vibress/vibress/blob/v1.1.0/apps/api/src/routes/content.ts) and [health routes](https://github.com/vibress/vibress/blob/v1.1.0/apps/api/src/routes/health.ts). Python 3.11+ standard library only. Run against a disposable site you administer, using its actual HTTPS origin. No credentials, custom host header, tenant override, writes, redirects or TLS bypass. Health readiness is not release certification. The posts example requests at most five public posts and prints counts, not content. It does not guarantee private-site behavior or validate every DTO field.

```sh
python3 -B examples/public_api.py --origin "$TEST_SITE_HTTPS_ORIGIN" live
python3 -B examples/public_api.py --origin "$TEST_SITE_HTTPS_ORIGIN" ready
python3 -B examples/public_api.py --origin "$TEST_SITE_HTTPS_ORIGIN" posts --locale ar
python3 -B -m unittest discover -s tests -v
```

The environment variable is supplied by the operator; no live endpoint is asserted. CI uses mocked HTTP responses, never an external site. Use a trusted local Python/TLS/proxy environment. For plugin and theme development see the [versioned Core guides](https://github.com/vibress/vibress/tree/v1.1.0/docs/developer); examples are not installable plugins.

## العربية

مثال للقراءة فقط لواجهات الصحة والمقالات العامة، على موقع اختبار تملكه.
لا يحتاج مفاتيح سرية أو صلاحيات إدارية، ولا يتجاوز TLS أو عزل المنشورات.
يطلب خمسة مقالات بحد أقصى ويطبع العدد فقط. نتائج المحاكاة لا تثبت توافق
موقع فعلي أو جاهزية الإنتاج. اختبر الإصدار الحقيقي في بيئة معزولة.
