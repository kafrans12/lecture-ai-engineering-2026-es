# Respuestas de la clase 09

## 1. Entorno

**Alcance:** práctica oficial, Homework básico e implementación completados experimentalmente. Avanzado diferido.

- Open-Quri local mediante WSL2, Ubuntu 24.04.5 LTS; rama `main`, commit de referencia `a5110e8`.
- Proveedor e índice: Gemini; modelo `gemini-3.5-flash-lite` en las 24 trazas exitosas.
- Git 2.43.0, Node.js 24.24.0, npm 11.21.3, Corepack 0.37.0, pnpm del proyecto 10.30.0, Python 3.13.18, uv 0.14.0, jq 1.7.
- React 19.2.7, TypeScript 5.9.3, Vite 7.3.5, FastAPI 0.136.1, Pydantic 2.14.2, Pydantic AI 2.63.0, Google GenAI 2.34.0.
- Instalación con lockfiles, validación de dependencias, integridad ZIP y SQLite, frontend/backend y CORS local verificados. Índice: 1 curso, 9 lectures, 46 materiales, 1.909 bloques y 9.307 chunks.
- Trazas JSONL habilitadas con `QURI_TRACE=1`. Configuración, índice y evidencias protegidos localmente; no se publican credenciales ni trazas completas.

| Configuración | Prompt hash |
|---|---|
| Original | `e8bc154203bc` |
| M01 — Práctica | `657aa0594389` |
| M02 — Implementación | `5dcddc467d6f` |

## 2. Preguntas y valoraciones

○: correcta; △: parcialmente correcta o con incumplimientos relevantes; ×: incorrecta respecto al objetivo principal. Evaluación manual de exactitud, completitud, idioma, respaldo documental, citaciones e instrucciones operativas. Las preguntas Q01–Q03 corresponden a la práctica; Q01–Q10 al básico; Q01–Q20 a implementación. Se reutilizan las ejecuciones originales sin duplicar conteos.

| ID | Pregunta exacta | Valoración | Nota breve |
|---|---|:---:|---|
| Q01 | ¿Qué es RAG (Retrieval-Augmented Generation) y cómo ayuda a reducir las alucinaciones de los modelos de lenguaje? | △ | Explicación adecuada; mezcla de idiomas, afirmaciones categóricas e incidencia transitoria de presentación. |
| Q02 | ¿Qué pasos se deben seguir para gestionar de forma segura las claves de API y otros secretos al implementar una aplicación basada en LLM, según los materiales del curso? | △ | Gestión de secretos pertinente; japonés. |
| Q03 | ¿Cómo se ejecuta el gate de etapa 0 de la práctica de la Lecture 08, qué comando se debe utilizar, qué verificaciones realiza y se necesita una clave de API para ejecutarlo? | △ | Comando no específico de etapa 0; japonés. |
| Q04 | ¿Qué es el Agent Loop, cuáles son sus etapas y bajo qué condiciones finaliza su ejecución, según los materiales de la Lecture 03? | △ | Agent Loop adecuado; japonés y referencia rechazada. |
| Q05 | ¿Qué diferencias existen entre LoRA y QLoRA, qué parámetros se entrenan y cómo afecta cada técnica al consumo de memoria durante el fine-tuning, según los materiales de la Lecture 02? | △ | Diferencias LoRA/QLoRA adecuadas; imprecisión sobre memoria y japonés. |
| Q06 | ¿Cuáles son los tres métodos de evaluación de sistemas basados en LLM presentados en la Lecture 04, en qué se diferencian y en qué situaciones conviene utilizar cada uno? | △ | Tres métodos identificados; generalizaciones y japonés. |
| Q07 | ¿Qué diferencias existen entre la búsqueda vectorial, la búsqueda mediante Tree y la búsqueda mediante Graph presentadas en la Lecture 05, y cuáles son las ventajas y limitaciones de cada estrategia de recuperación? | △ | Comparación de Retrieval parcialmente adecuada; mezcla de idiomas y referencias rechazadas. |
| Q08 | ¿Qué es el Model Context Protocol (MCP), cuáles son las responsabilidades del Host, Client y Server, y qué diferencias existen entre Tools, Resources y Prompts, según los materiales de la Lecture 06? | △ | Roles MCP identificados; imprecisión sobre ejecución de herramientas y japonés. |
| Q09 | ¿Qué diferencias existen entre autenticación y autorización, y qué medidas de seguridad se deben aplicar al desplegar una aplicación basada en LLM en la nube, según los materiales de la Lecture 07? | △ | Autenticación y autorización correctas; medidas omitidas y japonés. |
| Q10 | ¿Qué métricas se deben monitorear en una aplicación basada en LLM y cómo contribuyen los runs, las trazas y MLflow a identificar regresiones y comparar experimentos, según los materiales de la Lecture 08? | △ | Métricas y MLflow pertinentes; imprecisiones, omisiones y japonés. |
| Q11 | ¿Qué controla el parámetro temperature durante la generación de respuestas de un LLM y qué diferencias existen entre utilizar una temperatura baja y una temperatura alta, según los materiales de la Lecture 02? | △ | Temperature explicado; japonés. Primer intento agotó presupuesto de herramientas. |
| Q12 | ¿Qué es una frontera de confianza (Trust Boundary) en un agente basado en LLM y por qué los resultados devueltos por las herramientas deben tratarse como datos no confiables, según los materiales de la Lecture 03? | △ | Trust Boundary adecuado parcialmente; generalizaciones, soporte parcial y japonés. |
| Q13 | ¿Qué es Structured Output en una aplicación basada en LLM, qué función cumple un esquema de datos como los modelos de Pydantic y por qué una respuesta estructuralmente válida no garantiza que su contenido sea correcto, según los materiales de la Lecture 03? | △ | Validez estructural frente a semántica; garantías generalizadas y japonés. |
| Q14 | ¿Qué es un token en un modelo de lenguaje y qué es la ventana de contexto, según los materiales de la Lecture 02? | △ | Español; sin evidencia pertinente de Lecture 02 y generalización sobre contexto. |
| Q15 | ¿Qué es una alucinación (hallucination) en un modelo de lenguaje, según los materiales de la Lecture 05? Responde en español. | △ | Definición parcial; mezcla de idiomas y referencia rechazada. |
| Q16 | ¿Qué diferencia existe entre pass_rate y citation_rate en la evaluación de una aplicación basada en LLM, según los materiales del curso? Responde en español. | △ | Diferencia entre métricas; imprecisión sobre pass_rate y mezcla de idiomas. |
| Q17 | ¿Qué diferencia existe entre Canary Release y Rollback en el despliegue de una aplicación basada en LLM, según los materiales de la Lecture 07? Responde únicamente en español, conservando los términos técnicos en inglés. | △ | Canary y Rollback adecuados; expresiones innecesarias en japonés. |
| Q18 | ¿Qué es una regresión en la evaluación de una aplicación basada en LLM, según los materiales de la Lecture 08? Responde en español, en un máximo de dos frases y sin incluir expresiones en otros idiomas. | △ | Conocimiento general, sin citación, japonés y extensión excedida contando aviso. |
| Q19 | ¿Qué significa PEFT y qué parámetros se entrenan cuando se utiliza esta técnica de ajuste fino de un modelo de lenguaje? Responde en español, según los materiales de la Lecture 02. | △ | PEFT correcto y respaldado; japonés pese a solicitud explícita. |
| Q20 | ¿Cuál es la diferencia entre preentrenamiento y postentrenamiento de un modelo de lenguaje, según los materiales de la Lecture 02? Responde en español, en un máximo de tres frases. | △ | Diferencia conceptual correcta; japonés y ausencia de citación aceptada. |

### Categorías de fallos

| Categoría | Práctica (3) | Básico (10) | Implementación (20) |
|---|---:|---:|---:|
| Incumplimiento del idioma | 3 | 10 | 19 |
| Duplicación exacta de bloques | 3 | 7 | 13 |
| Referencias declaradas rechazadas | 0 | 3 | 6 |
| Incumplimiento procedimental identificado | 1 | 1 | 1 |
| Incidencia transitoria de presentación | 1 | 1 | 1 |

Las categorías se superponen. Q14 fue la única respuesta original completamente en español. Los posibles componentes relacionados son el prompt, generación, formulación de consultas, Retrieval, composición del contexto, Grounding y presentación; no se confirmaron causas raíz exclusivas.

## 3. Cambio y comparación — Práctica oficial

Se añadió únicamente a `_ANSWER_RULES`, en `packages/chat-core/src/quri_chat_core/infrastructure/pydantic_ai_engine.py`, la instrucción:

```text
Even when the materials support most of the answer, label any step, command, or recommendation that does not appear in the retrieved materials as a general-knowledge supplement.
```

Se repitió exactamente Q03. Antes (`e8bc154203bc`): japonés, comando general del gate, verificaciones poco específicas, identifica que no requiere API key. Después (`657aa0594389`): predominantemente español, incluye `--stage 0`, detalla verificaciones y ausencia de llamadas LLM, pero añade una opción MLflow innecesaria para la ejecución básica y presenta el comando como LaTeX. No se ejecutó el comando ni se demostró claramente el etiquetado solicitado. Valoración △ → △.

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Segundos | 7,7 | 12,1 | +57.14% |
| Input tokens | 22.303 | 13.487 | -39.53% |
| Output tokens | 406 | 442 | +8.87% |
| Total tokens | 22.709 | 13.929 | -38.66% |
| Llamadas | 3 | 2 | -33.33% |
| Bloques | 15 | 10 | -33.33% |
| Únicos por pregunta | 14 | 10 | -28.57% |
| Citaciones | 2 | 1 | -50.00% |
| IDs declarados | 2 | 1 | -50.00% |
| IDs aceptados | 2 | 1 | -50.00% |
| IDs rechazados | 0 | 0 | +0 |

La reducción de tokens coexistió con aumento de latencia. La mejora procedimental observada no demuestra causalidad ni solución completa. Se restauró el código y las ejecuciones posteriores recuperaron el hash original.

## 4. Tarea — Básico e Implementación

### 4.1. Baseline y métricas

Básico: 10 preguntas, 0 ○, 10 △, 0 ×. Implementación: 20 preguntas, 0 ○, 20 △, 0 ×. El contenido parcialmente correcto no equivale a una respuesta totalmente incorrecta.

| ID | Segundos | Input | Output | Total | Llamadas | Bloques | Únicos | Citaciones | IDs rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q01 | 7,8 | 7.645 | 497 | 8.142 | 1 | 5 | 4 | 1 | 0 |
| Q02 | 13,7 | 25.764 | 404 | 26.168 | 3 | 15 | 13 | 3 | 0 |
| Q03 | 7,7 | 22.303 | 406 | 22.709 | 3 | 15 | 14 | 2 | 0 |
| Q04 | 5,8 | 14.475 | 636 | 15.111 | 2 | 10 | 10 | 2 | 1 |
| Q05 | 9,1 | 37.401 | 845 | 38.246 | 4 | 20 | 15 | 2 | 0 |
| Q06 | 7,6 | 30.211 | 736 | 30.947 | 4 | 20 | 17 | 1 | 0 |
| Q07 | 9,5 | 22.196 | 1.118 | 23.314 | 3 | 15 | 13 | 1 | 3 |
| Q08 | 7,7 | 24.958 | 786 | 25.744 | 3 | 15 | 15 | 1 | 1 |
| Q09 | 6,2 | 22.964 | 645 | 23.609 | 3 | 15 | 10 | 2 | 0 |
| Q10 | 4,5 | 8.603 | 873 | 9.476 | 1 | 5 | 5 | 4 | 0 |
| Q11 | 13,6 | 37.710 | 387 | 38.097 | 4 | 20 | 14 | 1 | 0 |
| Q12 | 23,2 | 41.173 | 793 | 41.966 | 4 | 20 | 15 | 1 | 0 |
| Q13 | 6,7 | 24.679 | 615 | 25.294 | 3 | 15 | 14 | 1 | 1 |
| Q14 | 14,9 | 67.130 | 443 | 67.573 | 3 | 15 | 15 | 0 | 0 |
| Q15 | 7,3 | 20.607 | 302 | 20.909 | 3 | 15 | 10 | 0 | 1 |
| Q16 | 2,9 | 6.694 | 212 | 6.906 | 1 | 3 | 3 | 1 | 0 |
| Q17 | 8,1 | 46.258 | 415 | 46.673 | 5 | 25 | 16 | 1 | 0 |
| Q18 | 17,6 | 41.527 | 255 | 41.782 | 5 | 25 | 14 | 0 | 0 |
| Q19 | 10,2 | 17.627 | 416 | 18.043 | 2 | 10 | 10 | 1 | 0 |
| Q20 | 13,3 | 13.713 | 209 | 13.922 | 2 | 10 | 10 | 0 | 1 |

| Indicador | Práctica | Básico | Implementación |
|---|---:|---:|---:|
| elapsed_s | 29,2 | 79,6 | 197,4 |
| input_tokens | 55.712 | 216.520 | 533.638 |
| output_tokens | 1.307 | 6.946 | 10.993 |
| total_tokens | 57.019 | 223.466 | 544.631 |
| tool_calls | 7 | 27 | 59 |
| total_blocks | 35 | 135 | 293 |
| unique_blocks | 31 | 116 | 237 |
| citations | 6 | 19 | 25 |
| declared_ids | 6 | 24 | 33 |
| accepted_ids | 6 | 19 | 25 |
| rejected_ids | 0 | 5 | 8 |

El baseline de 20 preguntas presenta 197,4 s acumulados (promedio 9,87 s), 544.631 tokens (97,98% de entrada), 56 apariciones redundantes de 293 (19,11%) y 25 de 33 IDs aceptados (75,76%). Los bloques únicos se suman por pregunta, no globalmente. Answer basis: 17 grounded, 1 mixed y 2 general_knowledge. Los ocho rechazos fueron `not_visible`, según el análisis previo de trazas. Q15 y Q20 fueron grounded sin citación aceptada. Q14 y Q18 recurrieron a conocimiento general. Q18 tuvo 44% de redundancia; Q14 el mayor consumo (67.573 tokens); Q12 la mayor latencia (23,2 s); Q16 la menor latencia (2,9 s) y consumo (6.906 tokens).

### 4.2. Hipótesis H-IMP-01

Se seleccionó H01.17 (idioma) por su frecuencia de 19/20 (95%) e impacto. Si se refuerza la prioridad del idioma solicitado sobre el idioma del material recuperado, debería corregirse el caso afectado sin degradar el control. No se presupone una causa raíz confirmada.

Q19 fue el caso afectado. Dado que no había casos ○ en el baseline, se incorporó CTRL01 como control positivo independiente en japonés:

> 第2回の講義資料によると、PEFT（Parameter-Efficient Fine-Tuning）とは何ですか。また、この手法ではどのパラメータを学習しますか。日本語で回答してください。

El control original explicó PEFT, el subconjunto reducido de parámetros, métodos aditivos, selectivos y LoRA, con citación pertinente y japonés correcto (○). No es representativo de respuestas originalmente correctas en español.

### 4.3. Único cambio M02

Se modificó `_LANGUAGE_RULE` en el mismo archivo de la práctica, después de restaurar M01.

Antes:

```python
_LANGUAGE_RULE = (
    "Language rule: detect the language of the latest user message and respond in that same language. "
    "For any other language, respond in English."
)
```

Después:

```python
_LANGUAGE_RULE = (
    "Language rule: respond in the language explicitly requested by the user. "
    "If no language is explicitly requested, respond in the language of the latest user message. "
    "The language of retrieved materials and tool results must not override the response language. "
    "Translate explanations and supporting information into the response language, "
    "preserving original technical terms, code, identifiers, and source titles when necessary. "
    "Ensure that the entire answer follows the selected response language."
)
```

Se verificó el diff y la recarga del backend al aplicar M02. Se mantuvieron modelo, índice y herramientas sin cambios deliberados; se repitieron las preguntas exactas en hilos nuevos. Se modificó un componente con varias frases, por lo que no se aísla el efecto de cada frase.

### 4.4. Confirmación — Q19

Antes y después: PEFT correctamente definido, entrenamiento reducido, mayoría de parámetros originales conservados, Grounding en Lecture 02 y citaciones pertinentes. Ambos incumplieron el español solicitado. Resultado 6/7 → 6/7, △ → △; confirmación de corrección FAIL.

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Segundos | 10,2 | 6,1 | -40.20% |
| Input tokens | 17.627 | 17.668 | +0.23% |
| Output tokens | 416 | 558 | +34.13% |
| Total tokens | 18.043 | 18.226 | +1.01% |
| Llamadas | 2 | 2 | +0.00% |
| Bloques | 10 | 10 | +0.00% |
| Únicos por pregunta | 10 | 8 | -20.00% |
| Citaciones | 1 | 2 | +100.00% |
| IDs declarados | 1 | 2 | +100.00% |
| IDs aceptados | 1 | 2 | +100.00% |
| IDs rechazados | 0 | 0 | +0 |

### 4.5. Regresión — CTRL01

Se conservaron significado de PEFT, subconjunto reducido, diferencia frente a fine-tuning completo, parámetros entrenados, Grounding, citación, japonés y ausencia de errores conceptuales materiales. Resultado 8/8 → 8/8, ○ → ○; regresión PASS para este control.

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Segundos | 12,0 | 3,7 | -69.17% |
| Input tokens | 7.915 | 7.867 | -0.61% |
| Output tokens | 321 | 284 | -11.53% |
| Total tokens | 8.236 | 8.151 | -1.03% |
| Llamadas | 1 | 1 | +0.00% |
| Bloques | 5 | 5 | +0.00% |
| Únicos por pregunta | 5 | 5 | +0.00% |
| Citaciones | 1 | 1 | +0.00% |
| IDs declarados | 1 | 1 | +0.00% |
| IDs aceptados | 1 | 1 | +0.00% |
| IDs rechazados | 0 | 0 | +0 |

### 4.6. Comparación consolidada

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Segundos | 22,2 | 9,8 | -55.86% |
| Input tokens | 25.542 | 25.535 | -0.03% |
| Output tokens | 737 | 842 | +14.25% |
| Total tokens | 26.279 | 26.377 | +0.37% |
| Llamadas | 3 | 3 | +0.00% |
| Bloques | 15 | 15 | +0.00% |
| Únicos por pregunta | 15 | 13 | -13.33% |
| Citaciones | 2 | 3 | +50.00% |
| IDs declarados | 2 | 3 | +50.00% |
| IDs aceptados | 2 | 3 | +50.00% |
| IDs rechazados | 0 | 0 | +0 |

La redundancia pasó de 0 a 2 apariciones. La hipótesis no quedó respaldada como solución suficiente: el defecto persiste y el control conserva su calidad. La latencia disminuyó, pero el total de tokens aumentó ligeramente. No se atribuyen causalmente las diferencias al prompt. La actividad experimental de implementación se completó aunque la corrección fallara.

## 5. Hallazgos QA

Clasificación interna, no oficial. Los hallazgos incluyen observaciones de entorno y defectos candidatos; no todos son defectos confirmados.

| ID | Hallazgo | Estado |
|---|---|---|
| H01.01 | Diferencia pnpm global/proyecto | Resuelto con Corepack |
| H01.02 | Aviso de actualización pnpm | Informativo |
| H01.03 | Falso positivo de imports | Resuelto mediante retest |
| H01.04 | Advertencia de copia | No bloqueante |
| H01.05 | Protección de configuración y trazas | Mitigado |
| H01.06 | Validación inicial del proveedor | Resuelto |
| H01.07 | Protección del índice | Mitigado |
| H01.08 | CORS local insuficiente | Resuelto y verificado |
| H01.09 | Presentación transitoria y copia de contenido matemático | Abierto; capa no aislada |
| H01.10 | Duplicación de bloques | Abierto |
| H01.11 | Calidad textual de materiales | Abierto |
| H01.12 | Permisos iniciales de trazas | Resuelto |
| H01.13 | Generalizaciones categóricas | Abierto |
| H01.14 | Cobertura parcial de referencias | Relacionado con H01.20 |
| H01.15 | HTTP 503 del proveedor | Reintentos exitosos; no resuelto definitivamente |
| H01.16 | HTTP 404 de hilo | Informativo; relación no demostrada |
| H01.17 | Incumplimiento de idioma | Abierto; reproducido con M02 |
| H01.18 | Alcance procedimental incorrecto | Abierto |
| H01.19 | Comandos presentados en LaTeX | Abierto |
| H01.20 | Diferencias entre referencias declaradas, aceptadas y citadas | Abierto |
| H01.21 | Agotamiento de presupuesto de herramientas | Abierto; guard activo |
| H01.22 | Brecha de trazabilidad de intentos fallidos | Abierto |
| H01.23 | Desviación semántica y de lecture en Retrieval | Abierto |
| H01.24 | Recuperación de metadatos y enlaces potencialmente sensibles | Abierto; exposición potencial |

Prioridad provisional media para H01.10, H01.17 y H01.20–H01.24. No se confirmó un defecto del validador de citas ni acceso no autorizado a enlaces. No se reproducen ni se prueban esos enlaces.

## 6. Observaciones, evidencias y limitaciones

- 28 intentos observados: 24 exitosos (85,71%) y 4 fallidos (14,29%). No es un SLA. Tres HTTP 503 (Q02, Q12, Q18) y un agotamiento del presupuesto de herramientas (Q11). La llamada proyectada habría superado el límite de seis; no implica siete llamadas ejecutadas. Los reintentos fueron exitosos sin cambio deliberado de configuración.
- En Q02 y Q11 se comprobó que no aumentó el conteo JSONL; para Q12 y Q18 no hubo conteo intermedio independiente. Los logs permitieron identificar los errores. No se conocen tokens ni latencias completos de intentos fallidos; no se contabilizan como cero.
- Inventario: 20 originales, Q03-M01, CTRL01, Q19-M02 y CTRL01-M02. Registros 1–3: Q01–Q03; 4: M01; 5–21: Q04–Q20; 22: control original; 23–24: M02.
- Respaldo externo `traces-practice-implementation.jsonl` (24 registros, SHA-256 coincidente con original) y `traces-baseline.jsonl` (20 registros, filtrado por hash original excluyendo CTRL01). Directorio 700 y archivos 600. Métricas agregadas coincidentes.
- Revisión adicional de los 24 registros mediante extracción selectiva con jq: preguntas, modelo, hashes y métricas individuales contrastados; sumas y variaciones recalculadas a partir de la extracción. No se volvieron a evaluar las respuestas completas ni se publican trazas.
- Restauración final del código verificada mediante git status, git diff --check y regla original; 24 registros conservados. Última recarga y hash efectivo posterior a la restauración no confirmados mediante nueva ejecución. Detención final del servicio pendiente de confirmación.
- Evaluación manual de calidad y relevancia. Se ajustó la interpretación de relevancia del bloque Tree en el control original durante la revisión (de baja a media); no se usa esa reclasificación como evidencia de mejora. Las clasificaciones son orientativas, no mediciones automatizadas reproducibles.
- Una repetición por caso y configuración; variabilidad del modelo y de Retrieval. No hay evidencia estadística de causalidad. Citación, score o clasificación grounded no garantizan verdad ni pertinencia. No se calculó costo monetario real.

## 7. Avanzado — Pendiente

Fuera del alcance actual. Se conserva el baseline de 20 preguntas (197,4 s; 533.638 input y 10.993 output tokens; 0 ○, 20 △, 0 ×). El predominio de tokens de entrada y la redundancia sugieren investigar Retrieval, cantidad de bloques y composición del contexto. No se seleccionó ni aplicó una intervención definitiva ni se repitieron las 20 preguntas. No se reportan resultados de optimización.

## 8. Conclusiones

La práctica y los niveles básico e implementación permitieron evaluar Open-Quri con criterios funcionales y trazas. M01 mejoró aspectos procedimentales observados sin alcanzar una respuesta totalmente satisfactoria. M02 no corrigió el idioma, aunque conservó el control positivo. La evidencia permite distinguir confirmación fallida de regresión satisfactoria, identificar oportunidades de eficiencia y documentar límites de Grounding, disponibilidad y seguridad. Se preservaron las evidencias y se restauró el código original para una continuación posterior.
