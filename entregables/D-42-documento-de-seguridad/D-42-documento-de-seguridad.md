# D-42 — Documento de seguridad

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-30 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-42-documento-de-seguridad/` |

## Nota del plan de acción

No está bloqueado (depende solo de D-30, ya hecho): tarea flexible para absorber esperas. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): controles y matriz de seguridad actualizados al chat (rate limit 429, analytics ADMIN, feedback, escalamiento, DeepSeek) y a 12 riesgos RS-01…RS-12; monorepo legado solo como procedencia histórica.

## Qué debe contener

Cinco controles alineados a ISO/IEC 27001:2022 y matriz de riesgos.

## Dónde está hoy

Documento de seguridad actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md) en D-42-documento-seguridad.md: cinco controles del Anexo A de ISO/IEC 27001:2022 (8.5 autenticación segura JWT/BCrypt, 8.3 restricción de acceso por rol y propiedad, 8.24 criptografía HS256 con fallback JWT por defecto no reproducido, 8.26 requisitos de aplicación con validación/CORS y chat, 8.15 logging parcial de excepciones y operación DeepSeek) constatados por lectura de Servitec-api; chat con rate limit en memoria 20 mensajes/minuto y 300/día por usuario → 429 (solo POST /api/chat/mensaje), analytics solo ADMIN, feedback validado (mensajeId, valor 1/-1, propiedad, rol model), escalamiento que notifica a admin/asesores, historial persistente en chat_messages (creada por Hibernate; V5 solo ALTER), DeepSeek externo configurable por DEEPSEEK_API_KEY/DEEPSEEK_MODEL/DEEPSEEK_URL con respaldo local; .env de fronts versionados solo con claves VITE_* sin secretos; matriz canónica en D-42-matriz-riesgos-seguridad.xlsx (3 hojas: Matriz_Riesgos, Resumen con COUNTIF, Metodologia) con 12 riesgos: RS-01 heredado y reclasificado de D-05 (sigue abierto: fallback de JWT), RS-02 a RS-08 de la lectura inicial y RS-09 a RS-12 nuevos (datos enviados a DeepSeek, almacenamiento/PII en chat_messages, abuso/coste y límites en memoria, .env de fronts); niveles por fórmula probabilidad×impacto y residuales abiertos; sin pruebas de seguridad ejecutadas (D-40 0/7, 3.ª pasada 2026-12-15 bloqueada por autenticación PostgreSQL; perfil test validate vs chat_messages fuera de Flyway), sin afirmación de conformidad y sin secretos transcritos; monorepo legado solo como procedencia histórica.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-42-documento-de-seguridad/`), con un nombre que repita el identificador
(ej. `D-42-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-30 — Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-42-documento-de-seguridad/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
