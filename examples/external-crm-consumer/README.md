# External CRM consumer reference

Source-only TypeScript reference demonstrating how an external application integrates with the public `@vibress/platform-kernel` entry (`defineApplication`, `defineAction`, `asApplicationId`) without monorepo-relative paths, Fastify internals, database packages, or private Core imports.

## Included contract

- Application ID: `external-crm` (`version: "1.0.0"`)
- Action: `approveDeal` requiring `deals.approve` permission with runtime input validation
- HTTP route: `POST /crm/deals/:dealId/approve` (`auth: "member"`)

This example is a source-only contract fixture, not a standalone published package or production CRM deployment.

## Provenance

- Imported from [`vibress/vibress`](https://github.com/vibress/vibress) at commit `9b45e0278845c80448744e3a3926ef91d0acdab7` (`examples/external-crm-consumer/`).

## العربية

مثال مرجعي مصدري يوضح بناء تطبيق خارجي باستخدام العقد العام `@vibress/platform-kernel` فقط، دون مسارات داخلية أو وصول مباشر إلى قاعدة البيانات أو الحزم الخاصة في Core. هذا المثال للمرجع والاختبار البنيوي فقط وليس حزمة منشورة.
