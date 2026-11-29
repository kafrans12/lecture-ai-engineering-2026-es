
# Respuestas de la clase 06

## Práctica

<!-- Pega las líneas [tool call] tal como aparecen. Deja en blanco los pasos sin terminar. -->

- Nombre de la herramienta en STEP 1 — `glossary_search_glossary`
- STEP 2 [tool call] — `glossary_search_glossary({'query': 'LoRA'})`
- STEP 3 [tool call] — `fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
- STEP 4 [tool call] — `aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})`

### Observaciones y preguntas

#### 1. Entorno de ejecución

La práctica se realizó en un entorno local Windows, utilizando PowerShell, en lugar de GitHub Codespaces.

- Python: 3.12.16
- uv y uvx: 0.13.9
- Pydantic AI: 2.57.0
- Modelo: gemini-3.5-flash-lite
- Rama de trabajo: lec06

Durante la preparación se identificaron y resolvieron dos incidentes:

| ID | Incidente | Solución | Estado |
|---|---|---|---|
| INC-001 | uv no reconocido en PowerShell | Incorporación temporal de su directorio al PATH | Resuelto |
| INC-002 | GEMINI_API_KEY no disponible | Configuración de la variable de entorno mediante entrada segura en PowerShell | Resuelto |

No se almacenaron las credenciales en el código fuente ni en un archivo .env.

#### 2. Integración y descubrimiento de herramientas MCP

Se comprobaron las tres modalidades de conexión estudiadas durante la clase.

| Servidor | Modalidad | Transporte | Herramientas descubiertas |
|---|---|---|---:|
| Glossary | Servidor propio local | stdio | 1 |
| Fetch | Servidor publicado ejecutado localmente | stdio | 1 |
| AWS Knowledge | Servidor remoto | Streamable HTTP | 5 |
| Total | | | 7 |

El agente pasó de una herramienta MCP inicial a siete herramientas disponibles mediante modificaciones en app/mcp_servers.json, sin necesidad de modificar el código Python del agente.

También se comprobó el uso de prefijos para distinguir las herramientas publicadas por diferentes servidores.

#### 3. Evidencias de ejecución

##### STEP 2 — Glossary

Consulta realizada:

¿Qué es LoRA?

Se utilizó una consulta alternativa a la propuesta en el ejercicio para validar el funcionamiento del glosario.

Trace:

```text
[tool call]   glossary_search_glossary({'query': 'LoRA'})
```

El agente seleccionó la herramienta del glosario, recuperó información sobre LoRA y generó una explicación coherente con el concepto de PEFT, identificando la Lecture 2.

##### STEP 3 — Fetch

Consulta realizada:

Resume en tres líneas en español el inicio de https://modelcontextprotocol.io/.

Trace:

```text
[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
```

El agente seleccionó correctamente Fetch entre las dos herramientas disponibles y recuperó contenido de la página web solicitada.

##### STEP 4 — AWS Knowledge

Consulta realizada:

Consulta la documentación de AWS y explica en dos líneas el control de versiones de Amazon S3.

Trace:

```text
[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})
```

El agente seleccionó una herramienta especializada de AWS entre las siete herramientas disponibles. Transformó la solicitud en español en una consulta de búsqueda en inglés y recuperó información de la documentación de AWS.

#### 4. Comparación del consumo de tokens

| Métrica | Glossary | Fetch | AWS Knowledge |
|---|---:|---:|---:|
| Herramientas disponibles | 1 | 2 | 7 |
| Input tokens | 863 | 2208 | 6331 |
| Output tokens | 178 | 115 | 91 |
| Total tokens | 1041 | 2323 | 6422 |
| Tool calls | 1 | 1 | 1 |
| Model responses | 2 | 2 | 2 |
| Reintentos observados | 0 | 0 | 0 |

Consumo acumulado de las tres consultas exitosas: 9786 tokens.

Se observó un incremento en el consumo de tokens de entrada conforme se incorporaron herramientas y fuentes externas de información.

Sin embargo, las consultas y los contenidos recuperados fueron diferentes, por lo que no es posible atribuir el incremento exclusivamente al número de herramientas disponibles.

#### 5. Validaciones de calidad (QA)

Se realizaron 35 validaciones manuales durante la práctica.

| Resultado | Cantidad |
|---|---:|
| PASS | 33 |
| FAIL | 2 |
| Total | 35 |
| Pass rate | 94.29% |

Las validaciones cubrieron:

- Preparación y disponibilidad de las herramientas.
- Inicialización de servidores MCP.
- Descubrimiento dinámico de herramientas.
- Exposición de esquemas de argumentos.
- Asignación de prefijos.
- Selección autónoma de herramientas.
- Generación de argumentos.
- Recuperación de información.
- Generación de respuestas en español.
- Cumplimiento de instrucciones de formato.
- Registro del consumo de tokens.

Estas validaciones corresponden a comprobaciones manuales y no a pruebas automatizadas de pytest.

#### 6. Hallazgos de calidad

##### OBS-001 — Referencia académica inesperada

Las respuestas generadas mediante Fetch y AWS Knowledge finalizaron con la referencia "Lecture 1", aunque la información fue recuperada de fuentes externas.

Posible causa: instrucciones académicas heredadas del agente.

Impacto: atribución potencialmente incorrecta de la fuente de información.

Estado: reproducido en dos ejecuciones. Causa raíz pendiente de confirmar.

##### OBS-002 — Cumplimiento parcial del formato solicitado

En la consulta de Fetch se solicitaron tres líneas, pero el agente generó un párrafo de tres oraciones y una referencia académica adicional.

En la consulta de AWS se solicitaron dos líneas. El agente generó dos líneas de contenido y añadió una referencia académica adicional.

Impacto: incumplimiento del formato estricto solicitado por el usuario.

Estado: identificado y reproducido.

Se decidió conservar el comportamiento original durante la práctica para documentar los resultados sin modificar las instrucciones del agente.

#### 7. Consideraciones de seguridad

Antes de incorporar servidores externos se revisó su procedencia y los riesgos asociados.

- Fetch se ejecuta localmente mediante uvx y utiliza una versión fijada: 2026.11.11.
- Se conservó la configuración predeterminada de protección frente al acceso a direcciones IP privadas y las restricciones de robots.txt.
- Se utilizó la opción --no-readability-js indicada en el ejercicio.
- AWS Knowledge se consume mediante un endpoint remoto HTTPS.
- Las consultas enviadas a servidores externos deben evitar información confidencial y credenciales.
- Los contenidos recuperados de fuentes externas pueden representar un riesgo de Prompt Injection.

Las protecciones de seguridad fueron revisadas documentalmente, pero no se realizaron pruebas específicas para comprobar su aplicación efectiva.

Referencias:

- https://github.com/modelcontextprotocol/servers/tree/main/src/fetch
- https://awslabs.github.io/mcp/servers/aws-knowledge-mcp-server

#### 8. Limitaciones

- Los retornos de las herramientas aparecen truncados en el trace.
- No se verificó completamente la fidelidad de las respuestas respecto al contenido recuperado.
- No se registraron métricas de latencia ni coste monetario.
- Se comprobó el descubrimiento de cinco herramientas de AWS, pero únicamente se ejecutó search_documentation.
- Las observaciones sobre las instrucciones del agente son hipótesis pendientes de confirmar.

#### 9. Conclusiones

La práctica permitió comprobar que MCP facilita la integración de herramientas propias, publicadas por terceros y alojadas remotamente mediante una interfaz común.

El descubrimiento dinámico permite ampliar las capacidades del agente sin modificar su implementación, favoreciendo la modularidad, interoperabilidad y separación de responsabilidades.

Desde una perspectiva de aseguramiento de calidad, una integración exitosa no garantiza por sí sola la calidad de las respuestas. También es necesario evaluar la selección de herramientas, la fidelidad de la información, el cumplimiento de instrucciones, la seguridad y el consumo de recursos.

## Tarea

<!-- Completa uno de los niveles Básico, Implementación o Avanzado. -->

### Nivel básico — Exposición de una nueva herramienta MCP

#### 1. Objetivo

Ampliar las capacidades del servidor MCP local mediante la exposición de la función `get_lecture_summary`, verificando que el agente pueda descubrirla y ejecutarla dinámicamente sin modificar su código ni su configuración.

#### 2. Implementación

Se modificó exclusivamente el archivo `app/mcp_server.py`, incorporando la siguiente instrucción:

```python
server.tool()(tools.get_lecture_summary)
```

Se conservaron sin modificaciones los archivos:

- `app/mcp_agent.py`
- `app/mcp_servers.json`
- `app/tools.py`

La revisión de cambios se realizó mediante:

```powershell
git diff c5370c6 -- app/
```

El commit `c5370c6` corresponde a la baseline de la práctica de Lecture 06.

#### 3. Dynamic Tool Discovery

Se ejecutó el siguiente comando:

```powershell
uv run python -m app.mcp_agent --list-tools
```

El agente descubrió automáticamente la nueva herramienta:

```text
[glossary_get_lecture_summary]
```

La herramienta expone el siguiente esquema de argumentos:

```json
{
  "lecture": {
    "title": "Lecture",
    "type": "integer"
  }
}
```

| Servidor MCP | Baseline | Nivel básico |
|---|---:|---:|
| Glossary | 1 | 2 |
| Fetch | 1 | 1 |
| AWS Knowledge | 5 | 5 |
| Total | 7 | 8 |

Se comprobó un incremento del 14,29 % en el número de herramientas disponibles, sin modificar el cliente MCP.

#### 4. Validación funcional

Se ejecutó la consulta solicitada en el ejercicio:

```powershell
uv run python -m app.mcp_agent --trace "¿Qué aprenderemos en la clase 02?"
```

Modelo utilizado: `gemini-3.5-flash-lite`.

Evidencia obtenida:

```text
[tool call]   glossary_get_lecture_summary({'lecture': 2})
[tool return] glossary_get_lecture_summary -> # Lecture 02: ajuste fino y LoRA
```

El agente seleccionó correctamente la nueva herramienta, interpretó el número de sesión como un argumento entero y generó una respuesta organizada en cinco objetivos de aprendizaje relacionados con el ajuste fino, SFT, PEFT, LoRA, hiperparámetros y la práctica de entrenamiento.

La respuesta incluyó la referencia académica correspondiente: `Lecture 02`.

#### 5. Token Usage

| Métrica | Resultado |
|---|---:|
| Input tokens | 5.961 |
| Output tokens | 339 |
| Total tokens | 6.300 |
| Tool calls | 1 |
| Model responses | 2 |
| Reintentos observados | 0 |

El consumo de tokens fue superior al registrado durante la consulta inicial del glosario. Sin embargo, las diferencias en el número de herramientas disponibles, la consulta y el contenido recuperado impiden atribuir el incremento a una única causa.

#### 6. QA Validation Matrix

| ID | Validación | Resultado |
|---|---|---|
| TC-B01 | Registro de get_lecture_summary | PASS |
| TC-B02 | Modificación exclusiva de mcp_server.py | PASS |
| TC-B03 | Conservación de tools.py | PASS |
| TC-B04 | Conservación de mcp_agent.py | PASS |
| TC-B05 | Conservación de mcp_servers.json | PASS |
| TC-B06 | Descubrimiento de la nueva herramienta | PASS |
| TC-B07 | Incremento de 7 a 8 herramientas | PASS |
| TC-B08 | Conservación de las herramientas anteriores | PASS |
| TC-B09 | Exposición de descripción y esquema | PASS |
| TC-B10 | Selección autónoma de la herramienta | PASS |
| TC-B11 | Interpretación del número de sesión | PASS |
| TC-B12 | Generación del argumento entero | PASS |
| TC-B13 | Recuperación del resumen correspondiente | PASS |
| TC-B14 | Generación de respuesta pertinente | PASS |
| TC-B15 | Referencia académica correcta | PASS |
| TC-B16 | Registro del consumo de tokens | PASS |
| TC-B17 | Ejecución de la suite de pytest | PASS |
| TC-B18 | Finalización satisfactoria de las 21 pruebas | PASS |
| TC-B19 | Ausencia de fallos en la suite de regresión | PASS |

Resultados de las validaciones manuales:

- Total: 19.
- PASS: 19.
- FAIL: 0.
- Pass rate: 100 %.

#### 7. Automated Regression Testing

Se ejecutó:

```powershell
uv run pytest -q
```

Resultado:

```text
21 passed, 1 warning in 7.88s
```

| Métrica | Resultado |
|---|---:|
| Pruebas aprobadas | 21 |
| Pruebas fallidas | 0 |
| Warnings | 1 |
| Tiempo de ejecución | 7,88 segundos |
| Pass rate | 100 % |

No se identificaron regresiones en las funcionalidades cubiertas por la suite existente.

Las pruebas automatizadas se contabilizan de manera independiente de las validaciones manuales.

#### 8. Observaciones y limitaciones

**OBS-B01 — Semantic vs. Schema Validation**

La descripción de la herramienta indica que el argumento `lecture` debe ser un entero a partir de 1. Sin embargo, el esquema visible no contiene una restricción explícita `minimum: 1`.

Esta observación no constituye un defecto funcional confirmado. Es necesario verificar el comportamiento de la función ante argumentos fuera del rango permitido.

**OBS-B02 — Environmental Warning**

Durante la ejecución de pytest se presentó una advertencia:

```text
PytestCacheWarning: cache could not write path
.pytest_cache\v\cache\nodeids:
[Errno 13] Permission denied
```

- Severidad: baja.
- Impacto funcional observado: ninguno.
- Bloqueante: no.
- Estado: abierto.

Se decidió no modificar los permisos del entorno, debido a que la advertencia no impidió la ejecución satisfactoria de las pruebas.

**Limitaciones adicionales**

- El retorno de la herramienta aparece truncado en el trace, lo que limita la verificación completa de la fidelidad de la respuesta generada.
- La ejecución satisfactoria de la suite existente no garantiza cobertura completa de la nueva herramienta.
- No se realizaron todavía pruebas negativas ni de valores límite.
- No se modificó el directorio residual `.pytest_temp_lec05/`, que permanece fuera del control de versiones.

#### 9. Conclusiones y aprendizaje

La implementación permitió comprobar que MCP facilita la separación entre el cliente y los servidores de herramientas. Mediante una única instrucción de registro fue posible ampliar las capacidades del agente sin modificar su lógica de ejecución ni su configuración.

El descubrimiento dinámico permite que el cliente identifique las herramientas disponibles cuando establece la conexión con el servidor, favoreciendo la extensibilidad, modularidad y reutilización de funcionalidades.

Desde la perspectiva de Quality Assurance, también se identificó la importancia de diferenciar la validación estructural de los argumentos, la validación semántica, la selección de herramientas y la calidad de las respuestas generadas por el modelo.

**Resultado final del nivel básico: PASS.**


### Nivel de implementación — Exposición de make_quiz y manejo de errores mediante MCP

#### 1. Objetivo

Ampliar las capacidades del servidor MCP mediante la reutilización de la herramienta `make_quiz`, desarrollada durante Lecture 03, y analizar las diferencias entre retornar un mensaje mediante `return` y generar una excepción mediante `raise` cuando se recibe un argumento fuera del rango esperado.

Adicionalmente, se realizaron actividades de Quality Assurance para evaluar la selección de herramientas, la validación de argumentos, la consistencia de los resultados, la integración cliente-servidor y la estabilidad de las funcionalidades existentes.

#### 2. Implementación de la herramienta

Se recuperó la implementación de `make_quiz` desde la rama `origin/lec03`, utilizando como referencia el archivo `app/tools.py`.

La herramienta fue incorporada al archivo `app/tools.py` de la rama `lec06`, conservando su lógica original:

```python
import random
```

```python
def make_quiz(lecture: int) -> str:
    """Genera una pregunta de repaso a partir del glosario de una sesión.

    Úsala cuando el usuario solicite una pregunta de repaso o un quiz
    de una Lecture específica. Indica el número de sesión en lecture.
    """
    glossary = load_glossary()

    terms = [
        entry for entry in glossary
        if entry["lecture"] == lecture
    ]

    if not terms:
        return json.dumps(
            {
                "message": f"No hay términos disponibles para Lecture {lecture:02d}."
            },
            ensure_ascii=False,
        )

    selected = random.choice(terms)

    return json.dumps(
        {
            "question": f"¿Qué significa {selected['term']}?",
            "answer": selected["definition"],
        },
        ensure_ascii=False,
    )
```

Posteriormente, se registró la herramienta en `app/mcp_server.py`:

```python
server.tool()(tools.search_glossary)
server.tool()(tools.get_lecture_summary)
server.tool()(tools.make_quiz)
```

No fue necesario modificar `app/mcp_agent.py` ni `app/mcp_servers.json`.

Se decidió no incorporar la herramienta `save_learning_log` de Lecture 03, debido a que no forma parte del alcance de esta actividad y realiza operaciones de escritura sobre el sistema de archivos.

#### 3. Tool Discovery

Se ejecutó:

```powershell
uv run python -m app.mcp_agent --list-tools
```

Se verificó el descubrimiento dinámico de nueve herramientas distribuidas entre los tres servidores MCP configurados.

| Servidor | Herramientas disponibles |
|---|---:|
| Glossary | 3 |
| Fetch | 1 |
| AWS | 5 |
| Total | 9 |

La nueva herramienta fue identificada como:

```text
[glossary_make_quiz]
  Genera una pregunta de repaso a partir del glosario de una sesión.

  Úsala cuando el usuario solicite una pregunta de repaso o un quiz
  de una Lecture específica. Indica el número de sesión en lecture.
  Argumentos: {"lecture": {"title": "Lecture", "type": "integer"}}
```

Se confirmó que las ocho herramientas previamente disponibles permanecían accesibles y que el agente podía descubrir la nueva funcionalidad sin modificar su lógica interna.

Resultado: PASS.

#### 4. Functional Testing — Happy Path

Se ejecutó:

```powershell
uv run python -m app.mcp_agent --trace "Prepara un cuestionario de la clase 02."
```

El agente seleccionó correctamente la herramienta `glossary_make_quiz` y generó una pregunta relacionada con el ajuste fino supervisado (SFT).

Evidencia del trace:

```text
[tool call]   glossary_make_quiz({'lecture': 2})
[tool return] glossary_make_quiz -> {"question": "¿Qué significa Ajuste fino supervisado (SFT)?", "answer": "Método de entrenamiento adicional con pares de …
[usage] entrada 5,671 tokens / salida 154 tokens / respuestas del modelo 2
```

| Indicador | Resultado |
|---|---:|
| Tool calls | 1 |
| Input tokens | 5.671 |
| Output tokens | 154 |
| Total tokens | 5.825 |
| Respuestas del modelo | 2 |
| Reintentos observados | 0 |
| Errores observados | 0 |

El agente presentó la pregunta y una pista para orientar el aprendizaje, sin revelar directamente la respuesta contenida en el retorno de la herramienta.

Resultado: PASS.

#### 5. Functional Testing — Negative Path mediante return

Se utilizó el siguiente prompt para evaluar el comportamiento ante una sesión sin términos disponibles:

```powershell
uv run python -m app.mcp_agent --trace "Prepara un cuestionario de la clase 99."
```

##### 5.1. Primera ejecución

El agente seleccionó una herramienta diferente a la esperada:

```text
[tool call]   glossary_get_lecture_summary({'lecture': 99})
[tool return] glossary_get_lecture_summary -> Todavía no hay puntos clave de Lecture 99. Sesiones disponibles: 01, 02, 03, 04, 06…
[usage] entrada 5,659 tokens / salida 105 tokens / respuestas del modelo 2
```

Aunque el agente informó que la sesión solicitada no estaba disponible, no fue posible validar el comportamiento negativo de `make_quiz`, debido a que esta herramienta no fue invocada.

También se observó que la respuesta final incluía la atribución `Lecture 00`.

| Indicador | Resultado |
|---|---:|
| Input tokens | 5.659 |
| Output tokens | 105 |
| Total tokens | 5.764 |
| Tool calls | 1 |
| Respuestas del modelo | 2 |

Se registró un fallo en la selección de herramientas y se bloquearon las validaciones dependientes de la ejecución de `make_quiz`.

No se identificó una causa raíz definitiva para la selección inesperada.

##### 5.2. Segunda ejecución

Se repitió exactamente el mismo comando, sin modificar el código, el prompt ni la configuración del agente.

```text
[tool call]   glossary_make_quiz({'lecture': 99})
[tool return] glossary_make_quiz -> {"message": "No hay términos disponibles para Lecture 99."}…
[usage] entrada 5,635 tokens / salida 93 tokens / respuestas del modelo 2
```

En esta oportunidad, el agente seleccionó correctamente la herramienta y comunicó que no era posible generar un cuestionario para la sesión solicitada.

| Indicador | Resultado |
|---|---:|
| Input tokens | 5.635 |
| Output tokens | 93 |
| Total tokens | 5.728 |
| Tool calls | 1 |
| Respuestas del modelo | 2 |
| Reintentos observados | 0 |

Resultado de la reejecución: PASS.

La selección esperada de `make_quiz` se observó en una de las dos ejecuciones del escenario negativo mediante `return`.

Esta proporción corresponde exclusivamente a la muestra observada y no representa una estimación general de la precisión del agente.

La segunda ejecución se utilizó como línea base para la comparación con `raise`, debido a que efectivamente invocó la herramienta objeto del experimento.

#### 6. Failure Analysis — Comparación entre return y raise

##### 6.1. Modificación temporal

Para evaluar el comportamiento ante una excepción, se reemplazó temporalmente el bloque de retorno por:

```python
if not terms:
    raise ValueError(
        f"No hay términos disponibles para Lecture {lecture:02d}."
    )
```

Se conservó el mismo prompt:

```powershell
uv run python -m app.mcp_agent --trace "Prepara un cuestionario de la clase 99."
```

##### 6.2. Resultado observado

```text
[tool call]   glossary_make_quiz({'lecture': 99})
[tool error]  glossary_make_quiz -> Error executing tool make_quiz
[tool call]   glossary_get_lecture_summary({'lecture': 99})
[tool return] glossary_get_lecture_summary -> Todavía no hay puntos clave de Lecture 99. Sesiones disponibles: 01, 02, 03, 04, 06…
[usage] entrada 8,547 tokens / salida 167 tokens / respuestas del modelo 3
```

Se observó que el agente utilizó una herramienta alternativa después del error generado por `make_quiz`.

El mensaje personalizado de la excepción no apareció en el trace visible. Sin embargo, debido a las limitaciones de visualización del trace, no se pudo determinar el contenido completo del error entregado internamente al modelo.

El agente comunicó que la sesión solicitada no estaba disponible y sugirió otras sesiones. La respuesta final incluyó la atribución `Lecture 06`.

No se observó un reintento de la misma herramienta, sino un mecanismo de recuperación mediante una herramienta diferente.

##### 6.3. Comparación experimental

| Indicador | Return | Raise | Variación |
|---|---:|---:|---:|
| Input tokens | 5.635 | 8.547 | +2.912 |
| Output tokens | 93 | 167 | +74 |
| Total tokens | 5.728 | 8.714 | +2.986 |
| Tool calls | 1 | 2 | +1 |
| Respuestas del modelo | 2 | 3 | +1 |

| Característica | Return | Raise |
|---|---|---|
| Trace | `[tool return]` | `[tool error]` |
| Mensaje personalizado visible | Sí | No |
| Fallback observado | No | Sí |
| Comunicación de la ausencia de términos | Sí | Sí |
| Generación de cuestionario inexistente | No | No |

En la ejecución observada, el uso de `raise` estuvo asociado con:

- Incremento del 52,13 % en el consumo total de tokens.
- Incremento del 51,68 % en los tokens de entrada.
- Incremento del 79,57 % en los tokens de salida.
- Una llamada adicional a herramientas.
- Una respuesta adicional del modelo.

La comparación se realizó utilizando una ejecución comparable por modalidad. Los resultados no permiten establecer una relación causal definitiva ni generalizar el incremento de consumo a otros escenarios.

##### 6.4. Decisión de ingeniería

Se restauró la implementación original mediante `return`.

La ausencia de términos para una sesión representa una condición esperada dentro de la lógica de negocio. Retornar un mensaje descriptivo permite comunicar esta situación sin convertirla necesariamente en una excepción técnica.

Las excepciones pueden reservarse para fallos inesperados que requieran mecanismos de recuperación o tratamiento especializado.

La restauración fue verificada mediante revisión de diferencias de código y pruebas directas posteriores.

#### 7. Direct Function Testing

Se diseñaron pruebas adicionales para evaluar `make_quiz` independientemente del agente y del comportamiento probabilístico del LLM.

##### 7.1. Test Data Baseline

Se consultó directamente la distribución de términos del glosario:

```powershell
uv run python -c "from app.tools import load_glossary; from collections import Counter; print(dict(sorted(Counter(e['lecture'] for e in load_glossary()).items())))"
```

Resultado:

```text
{1: 26, 2: 12, 3: 13, 4: 7, 6: 7}
```

| Lecture | Términos |
|---|---:|
| 01 | 26 |
| 02 | 12 |
| 03 | 13 |
| 04 | 7 |
| 05 | 0 |
| 06 | 7 |
| Total | 65 |

Se confirmó que Lecture 05 no tenía términos disponibles en el glosario utilizado durante las pruebas.

Esta ausencia no implica que la sesión no exista dentro del curso.

##### 7.2. Resultados de pruebas directas

| ID | Escenario | Resultado observado | Estado |
|---|---|---|---|
| TC-I53 | Lecture 02 | Pregunta sobre LoRA y definición correspondiente al glosario | PASS |
| TC-I54 | Lecture 99 | Mensaje JSON de ausencia de términos | PASS |
| TC-I55 | Lecture 0 | Mensaje JSON para Lecture 00 | PASS |
| TC-I56 | Lecture -1 | Mensaje JSON para Lecture -1 | PASS |
| TC-I57 | Argumento `"abc"` | ValueError durante el formateo | FAIL |
| TC-I58 | Argumento omitido | TypeError por argumento obligatorio | PASS |
| TC-I59 | 30 ejecuciones de Lecture 02 | Resultados consistentes con el glosario | PASS |
| TC-I61 | Lecture 05 | Mensaje JSON de ausencia de términos | PASS |

##### 7.3. Validación de consistencia y aleatoriedad

Para TC-I59 se ejecutó `make_quiz(2)` treinta veces, verificando que cada pregunta y respuesta correspondiera a una entrada válida del glosario.

```text
Total ejecuciones: 30
Preguntas diferentes: 12
TC-I59: PASS
```

| Indicador | Resultado |
|---|---:|
| Ejecuciones válidas | 30/30 |
| Términos diferentes obtenidos | 12 |
| Términos disponibles en Lecture 02 | 12 |
| Cobertura de términos en la muestra | 100 % |

Se comprobó la consistencia de las respuestas y se obtuvieron todos los términos disponibles para Lecture 02 dentro de la muestra ejecutada.

No se evaluó estadísticamente la uniformidad de la distribución aleatoria.

##### 7.4. Hallazgo de validación de tipos

Durante TC-I57 se ejecutó:

```powershell
uv run python -c "from app.tools import make_quiz; print(make_quiz('abc'))"
```

Resultado:

```text
ValueError: Unknown format code 'd' for object of type 'str'
```

La anotación `lecture: int` no realiza por sí misma una validación de tipos durante una invocación directa de Python.

La función acepta inicialmente el argumento y posteriormente genera una excepción durante el formateo del mensaje.

Se registró OBS-I11 como un hallazgo de robustez de la función. El resultado FAIL corresponde a un criterio adicional de validación controlada de tipos, no al incumplimiento del requisito principal de la actividad.

#### 8. MCP Integration Testing

Se verificó la disponibilidad del SDK de MCP y se realizaron pruebas directas de comunicación cliente-servidor mediante `ClientSession`, `StdioServerParameters` y `stdio_client`.

El servidor fue iniciado utilizando el intérprete Python del entorno activo y el módulo `app.mcp_server`.

Estas pruebas no requirieron la intervención de Gemini ni consumieron tokens del LLM.

##### 8.1. TC-I62 — Valid Argument

Se invocó directamente la herramienta:

```python
result = await session.call_tool(
    "make_quiz",
    arguments={"lecture": 2}
)
```

En la ejecución satisfactoria se obtuvo una pregunta sobre Preentrenamiento.

La respuesta MCP contenía:

```json
{
  "is_error": false,
  "result_type": "complete"
}
```

Se verificó la presencia de la pregunta y su respuesta tanto en `content` como en `structured_content`.

La sesión finalizó satisfactoriamente.

```text
TC-I62: PASS
```

##### 8.2. TC-I63 — Invalid Data Type

Se envió un argumento de tipo string:

```python
result = await session.call_tool(
    "make_quiz",
    arguments={"lecture": "abc"}
)
```

Evidencia:

```text
Error executing tool make_quiz: 1 validation error for make_quizArguments
lecture
  Input should be a valid integer, unable to parse string as an integer
  [type=int_parsing, input_value='abc', input_type=str]
```

La respuesta presentó:

```json
{
  "structured_content": null,
  "is_error": true,
  "result_type": "complete"
}
```

```text
TC-I63: PASS - Invalid argument rejected
```

Se confirmó que la capa de validación utilizada por el servidor MCP rechazó el argumento incorrecto mediante Pydantic.

##### 8.3. TC-I64 — Missing Required Argument

Se invocó la herramienta sin proporcionar el argumento obligatorio:

```python
result = await session.call_tool(
    "make_quiz",
    arguments={}
)
```

Evidencia:

```text
Error executing tool make_quiz: 1 validation error for make_quizArguments
lecture
  Field required [type=missing, input_value={}, input_type=dict]
```

La respuesta presentó:

```json
{
  "structured_content": null,
  "is_error": true,
  "result_type": "complete"
}
```

```text
TC-I64: PASS - Missing argument rejected
```

##### 8.4. Comparación entre invocación directa e integración MCP

| Escenario | Python directo | MCP |
|---|---|---|
| Argumento válido | PASS | PASS |
| Tipo incorrecto | FAIL | PASS |
| Argumento obligatorio omitido | PASS | PASS |

La validación mediante Pydantic mitiga el hallazgo OBS-I11 para el argumento incorrecto probado a través de MCP.

Sin embargo, el riesgo residual permanece cuando la función es invocada directamente desde Python.

No se modificó la implementación original para agregar validación explícita de tipos.

Resultado de integración MCP: 3 de 3 casos aprobados.

#### 9. Regression Testing

Se ejecutó nuevamente la suite automatizada existente:

```powershell
uv run pytest -q
```

Resultado:

```text
..................... [100%]
21 passed, 1 warning in 7.44s
```

| Indicador | Nivel básico | Nivel de implementación |
|---|---:|---:|
| Passed | 21 | 21 |
| Failed | 0 | 0 |
| Warnings | 1 | 1 |
| Tiempo de ejecución | 7,88 s | 7,44 s |
| Pass rate | 100 % | 100 % |

No se identificaron regresiones en las funcionalidades cubiertas por la suite existente.

La advertencia relacionada con los permisos de `.pytest_cache` volvió a presentarse:

```text
PytestCacheWarning: could not create cache path
[WinError 5] Acceso denegado
```

Se mantuvo OBS-B02 como una observación ambiental abierta y no bloqueante.

La diferencia observada en el tiempo de ejecución no constituye evidencia suficiente de una mejora de rendimiento.

Resultado TC-I60: PASS.

#### 10. QA Execution Report

##### 10.1. Matriz consolidada

| Rango de validaciones | Actividad | Total | PASS | FAIL |
|---|---|---:|---:|---:|
| TC-I01 a TC-I08 | Revisión de implementación | 8 | 8 | 0 |
| TC-I09 a TC-I12 | Registro en servidor MCP | 4 | 4 | 0 |
| TC-I13 a TC-I18 | Tool Discovery | 6 | 6 | 0 |
| TC-I19 a TC-I25 | Happy Path | 7 | 7 | 0 |
| TC-I26 a TC-I34 | Negative Path mediante return | 9 | 9 | 0 |
| TC-I35 a TC-I39 | Revisión de modificación temporal | 5 | 5 | 0 |
| TC-I40 a TC-I47 | Negative Path mediante raise | 8 | 8 | 0 |
| TC-I48 a TC-I52 | Restauración de return | 5 | 5 | 0 |
| TC-I53 a TC-I64 | Additional QA Testing | 12 | 11 | 1 |
| Total | | 64 | 63 | 1 |

- Execution progress: 100 %.
- Pass rate final: 98,44 %.
- Failed rate final: 1,56 %.
- Bloqueos activos: 0.

Las métricas representan el último estado de cada validación, incluyendo revisiones de código, criterios de aceptación y casos de prueba. No representan 64 pruebas automatizadas independientes.

##### 10.2. Historial de reejecuciones

| Escenario | Primer intento | Reejecución |
|---|---|---|
| Negative Path mediante return | 5 PASS, 1 FAIL, 3 BLOCKED | 9 PASS |
| TC-I53 | BLOCKED | PASS |
| TC-I62 | BLOCKED | PASS |

Se conservaron los resultados históricos para garantizar la trazabilidad de los fallos y bloqueos observados.

Los intentos adicionales no se contabilizaron como nuevos casos independientes.

##### 10.3. Resultados de pruebas adicionales

| Categoría | Total | PASS | FAIL |
|---|---:|---:|---:|
| Direct Function Testing | 8 | 7 | 1 |
| MCP Integration Testing | 3 | 3 | 0 |
| Regression Testing | 1 | 1 | 0 |
| Total | 12 | 11 | 1 |

Pass rate: 91,67 %.

Las 21 pruebas de pytest constituyen la evidencia del caso TC-I60 y se contabilizan de manera independiente de la matriz anterior.

#### 11. Findings and Incident Management

##### 11.1. Observaciones técnicas

| ID | Observación | Estado |
|---|---|---|
| OBS-I01 | Selección aleatoria de términos mediante `random.choice` | Comportamiento esperado, validado en la muestra |
| OBS-I02 | Ausencia de restricción explícita de rango | Observado; manejo funcional validado para valores probados |
| OBS-I03 | Diferentes estructuras JSON para éxito y ausencia de términos | Riesgo potencial de consistencia |
| OBS-I04 | La herramienta devuelve pregunta y respuesta simultáneamente | Riesgo potencial de revelar la respuesta |
| OBS-I05 | Selección inesperada de herramienta en el escenario negativo | Observado en 1 de 2 ejecuciones |
| OBS-I06 | Atribución inesperada Lecture 00 | Observado |
| OBS-I07 | Mensaje personalizado de excepción no visible en el trace | Limitación de observabilidad |
| OBS-I08 | Mayor consumo de tokens asociado al fallback | Observado en la comparación experimental |
| OBS-I09 | Atribución Lecture 06 durante el escenario negativo mediante raise | Observado |
| OBS-I10 | Posible confusión entre sesiones con resúmenes y sesiones con términos | Coincidencia factual verificada; riesgo potencial de grounding |
| OBS-I11 | Ausencia de validación explícita de tipos en la función Python | Mitigado parcialmente mediante MCP |
| OBS-B02 | Advertencia de permisos de pytest | Reproducido; abierto y no bloqueante |

No todas las observaciones constituyen defectos funcionales confirmados. Algunas corresponden a riesgos potenciales, comportamientos esperados o limitaciones del entorno y de la evidencia disponible.

##### 11.2. Incidencias durante las pruebas

**INC-003 — PowerShell Command Quoting**

Durante el primer intento de TC-I53 se presentó un error de sintaxis:

```text
SyntaxError: '[' was never closed
```

La causa correspondió al manejo de comillas anidadas en el comando de prueba.

Se corrigió el comando y se obtuvo una ejecución satisfactoria.

Estado: resuelto.

**INC-004 — MCP SDK Compatibility**

Durante el primer intento de TC-I62 se recibió correctamente la respuesta MCP, pero el script de validación generó una excepción:

```text
AttributeError: 'CallToolResult' object has no attribute 'isError'.
Did you mean: 'is_error'?
```

Se corrigió el atributo utilizado en la aserción:

```python
assert not result.is_error
```

Adicionalmente, se ubicó la impresión del resultado PASS después del cierre de la sesión y del transporte, para verificar la finalización satisfactoria del script.

Estado: resuelto.

Ambas incidencias correspondieron a los scripts de prueba y no se identificó impacto funcional sobre la implementación de `make_quiz`.

#### 12. Token Usage Analysis

##### 12.1. Consumo del nivel de implementación

| Escenario | Input | Output | Total |
|---|---:|---:|---:|
| Happy Path | 5.671 | 154 | 5.825 |
| Negative Path — Return, intento 1 | 5.659 | 105 | 5.764 |
| Negative Path — Return, intento 2 | 5.635 | 93 | 5.728 |
| Negative Path — Raise | 8.547 | 167 | 8.714 |
| Total | 25.512 | 519 | 26.031 |

Se realizaron cuatro consultas al LLM durante el nivel de implementación.

Las pruebas directas de Python, las pruebas de integración MCP y la ejecución de pytest no consumieron tokens del LLM.

##### 12.2. Consumo acumulado de Lecture 06

| Etapa | Consultas al LLM | Tokens |
|---|---:|---:|
| Práctica oficial | 3 | 9.786 |
| Nivel básico | 1 | 6.300 |
| Nivel de implementación | 4 | 26.031 |
| Total acumulado | 8 | 42.117 |

Los valores corresponden a las consultas exitosamente ejecutadas y con métricas de uso disponibles en los traces.

No se realizó una estimación monetaria del consumo.

#### 13. Limitaciones

- El comportamiento del agente puede variar entre ejecuciones con el mismo prompt.
- La comparación entre `return` y `raise` se basa en una ejecución comparable por modalidad.
- Los traces del agente presentan retornos truncados, lo que limita la inspección del contenido completo recibido por el modelo.
- La validación mediante MCP fue comprobada para los argumentos específicos seleccionados; no representa una evaluación exhaustiva de todas las combinaciones de entrada.
- La función Python conserva el riesgo residual identificado en TC-I57.
- Las pruebas adicionales fueron ejecutadas mediante comandos y scripts temporales, sin incorporarlas permanentemente a la suite automatizada.
- La aprobación de las 21 pruebas existentes no garantiza cobertura completa de `make_quiz`.
- No se realizaron pruebas de carga, concurrencia, latencia ni distribución estadística de la selección aleatoria.
- El warning de permisos de pytest permanece abierto.
- El directorio residual `.pytest_temp_lec05/` permanece fuera del alcance de los cambios.

#### 14. Conclusiones y aprendizaje

El nivel de implementación permitió comprobar que MCP facilita la reutilización de herramientas previamente desarrolladas y su integración dinámica con agentes basados en LLM.

Se identificó que la exposición correcta de una herramienta no garantiza que el agente la seleccione de manera consistente. Por esta razón, resulta importante diferenciar las pruebas funcionales del agente de las pruebas directas de la herramienta y de las pruebas de integración del protocolo.

La comparación entre `return` y `raise` permitió observar diferentes mecanismos de tratamiento de errores. En el escenario evaluado, el uso de `raise` estuvo asociado con una llamada adicional a herramientas y un mayor consumo de tokens.

También se comprobó que la validación de argumentos mediante Pydantic proporciona una capa de protección frente a determinados argumentos incorrectos, aunque no sustituye necesariamente las validaciones requeridas cuando la función se utiliza directamente desde Python.

Desde la perspectiva de Quality Assurance, el ejercicio permitió aplicar técnicas de revisión de código, pruebas positivas y negativas, análisis de valores límite, partición de equivalencia, pruebas de integración, análisis de fallos, regresión y seguimiento de métricas.

Se decidió conservar la implementación original mediante `return`, documentar los riesgos residuales y mantener la trazabilidad de todos los resultados observados.

**Resultado final del nivel de implementación: PASS respecto a los requisitos de la actividad, con un hallazgo residual no bloqueante en las pruebas adicionales de robustez.**


### Nivel avanzado — Investigación de la configuración MCP en Visual Studio Code

#### 1. Objetivo

Investigar cómo Visual Studio Code configura y utiliza servidores MCP mediante GitHub Copilot, identificando las similitudes y diferencias respecto a la implementación desarrollada durante Lecture 06.

La investigación se complementó con actividades de Quality Assurance orientadas a evaluar la portabilidad, las dependencias del entorno y los riesgos asociados con la integración de servidores MCP externos.

#### 2. Research Sources

Se seleccionó Visual Studio Code debido a que es el editor utilizado durante el desarrollo de las actividades prácticas del curso.

Se consultaron las siguientes fuentes oficiales con apoyo de herramientas de IA:

| ID | Documento | Proveedor | Fecha de consulta |
|---|---|---|---|
| SRC-A01 | Add and use MCP servers in VS Code | Microsoft | 29/11/2026 |
| SRC-A02 | MCP configuration reference | Microsoft | 29/11/2026 |

Referencias:

- SRC-A01: https://code.visualstudio.com/docs/agent-customization/mcp-servers
- SRC-A02: https://code.visualstudio.com/docs/agents/reference/mcp-configuration

Se priorizó la documentación vigente del Copilot harness y se consideró la configuración del Local harness como referencia de compatibilidad histórica.

#### 3. Configuration File and Scope

La configuración MCP nativa de Copilot puede establecerse a nivel de proyecto o de usuario.

| Modalidad | Archivo | Alcance | Objeto JSON principal |
|---|---|---|---|
| Copilot — Workspace | `.mcp.json` | Proyecto | `mcpServers` |
| Copilot — Global | `~/.copilot/mcp-config.json` | Usuario | `mcpServers` |
| Local harness — Workspace | `.vscode/mcp.json` | Proyecto | `servers` |

El archivo `.mcp.json` se ubica en la raíz del workspace.

La configuración personal puede utilizar una ubicación alternativa mediante la variable de entorno `COPILOT_HOME`.

La documentación indica que la opción de creación guiada del archivo `.mcp.json` depende de la configuración experimental `chat.mcp.workspaceRootConfig.enabled`. Los archivos existentes pueden continuar siendo utilizados aunque dicha opción esté desactivada.

También se identificó que el Local harness se encuentra deprecado y que su eliminación está prevista para febrero de 2027.

Por esta razón, se utilizó el formato nativo de Copilot como referencia principal para la propuesta de interoperabilidad.

#### 4. Current MCP Configuration

Se verificó la configuración actual del proyecto mediante el siguiente comando de PowerShell:

```powershell
Get-Content -Encoding UTF8 app/mcp_servers.json
```

Resultado observado:

```json
{
  "mcpServers": {
    "glossary": {
      "command": "uv",
      "args": ["run", "python", "-m", "app.mcp_server"]
    },
    "fetch": {
      "command": "uvx",
      "args": ["mcp-server-fetch==2026.11.11", "--no-readability-js"]
    },
    "aws": {
      "url": "https://knowledge-mcp.global.api.aws"
    }
  }
}
```

Se confirmó que la configuración conservaba los tres servidores utilizados durante la práctica.

| Servidor | Modalidad | Transporte |
|---|---|---|
| Glossary | Servidor propio iniciado mediante un comando | stdio |
| Fetch | Servidor publicado iniciado mediante uvx | stdio |
| AWS Knowledge | Servidor remoto conectado mediante URL | HTTP |

Resultado: PASS.

#### 5. Comparative Analysis

##### 5.1. Connection mechanisms

Tanto el agente desarrollado durante Lecture 06 como Copilot permiten iniciar servidores mediante comandos y conectar servidores remotos mediante endpoints.

La principal diferencia es que nuestro agente determina el mecanismo de conexión a partir de los campos configurados, mientras que la propuesta para Copilot declara explícitamente el tipo de transporte.

##### 5.2. Configuration comparison

| Característica | Proyecto Lecture 06 | VS Code — Copilot |
|---|---|---|
| Archivo del proyecto | `app/mcp_servers.json` | `.mcp.json` |
| Objeto principal | `mcpServers` | `mcpServers` |
| Inicio de servidor local | `command` | `command` |
| Argumentos del proceso | `args` | `args` |
| Conexión remota | `url` | `url` |
| Tipo de transporte | Inferido de la configuración | `type` |
| Selección de herramientas en JSON | No configurada | `tools` |
| Configuración personal global | No implementada en la práctica | `mcp-config.json` |
| Configuración mediante interfaz gráfica | No implementada | Disponible |
| Gestión de confianza | No se evaluó una interfaz de aprobación equivalente | Controles de confianza del cliente |

La coincidencia de los campos principales permite plantear una reutilización de las definiciones de servidores MCP entre ambos clientes.

Sin embargo, la compatibilidad de las estructuras de configuración no garantiza por sí sola que los servidores puedan ejecutarse correctamente en otro entorno.

#### 6. Proposed MCP Configuration for VS Code

A partir de la configuración actual del proyecto, se diseñó la siguiente propuesta para un archivo `.mcp.json` ubicado en la raíz del workspace:

```json
{
  "mcpServers": {
    "glossary": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "python", "-m", "app.mcp_server"],
      "tools": ["*"]
    },
    "fetch": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-server-fetch==2026.11.11", "--no-readability-js"],
      "tools": ["*"]
    },
    "aws": {
      "type": "http",
      "url": "https://knowledge-mcp.global.api.aws",
      "tools": ["*"]
    }
  }
}
```

La propuesta conserva los comandos, argumentos, versiones y endpoints utilizados durante Lecture 06.

El campo `type` permite expresar el transporte utilizado y `tools` representa la selección de herramientas habilitadas.

Se utilizó `"tools": ["*"]` para ilustrar la equivalencia funcional con la disponibilidad general de herramientas de nuestro agente.

En un entorno productivo sería recomendable evaluar una selección más restrictiva de herramientas.

Esta configuración constituye una propuesta documental. No se creó físicamente el archivo `.mcp.json`, no se instalaron servidores adicionales y no se realizó una integración funcional desde Copilot.

#### 7. Environment and Portability Verification

##### 7.1. Executable availability

Durante la preparación de Lecture 06 se identificó una incidencia relacionada con la disponibilidad de `uv` en el PATH de PowerShell.

Para complementar la investigación avanzada se ejecutó:

```powershell
Get-Command uv, uvx | Select-Object Name, Source
```

Resultado observado, representando el directorio personal mediante la variable de entorno USERPROFILE:

```text
Name    Source
----    ------
uv.exe  %USERPROFILE%\AppData\Roaming\Python\Python315\Scripts\uv.exe
uvx.exe %USERPROFILE%\AppData\Roaming\Python\Python315\Scripts\uvx.exe
```

| Componente | Resultado |
|---|---|
| Disponibilidad de uv en PowerShell | PASS |
| Disponibilidad de uvx en PowerShell | PASS |
| Disponibilidad de uv desde Copilot | No ejecutado |
| Disponibilidad de uvx desde Copilot | No ejecutado |

Se comprobó que ambos ejecutables estaban disponibles en la sesión actual de PowerShell.

Sin embargo, la modificación temporal del PATH realizada durante la preparación de la práctica no garantiza que otro proceso, como Copilot, disponga del mismo entorno.

##### 7.2. Working Directory Verification

Se ejecutó:

```powershell
Get-Location
```

Resultado observado, omitiendo el directorio personal absoluto:

```text
%USERPROFILE%\CodeTrainings\kath-ai-engineering
```

Se confirmó que el directorio actual correspondía a la raíz del repositorio.

El comando utilizado para iniciar nuestro servidor:

```powershell
uv run python -m app.mcp_server
```

requiere que el entorno de ejecución pueda identificar el proyecto y localizar el módulo Python correspondiente.

Un cliente externo que inicie el proceso desde un directorio diferente podría requerir ajustes adicionales.

No se verificó experimentalmente el directorio de ejecución utilizado por Copilot.

##### 7.3. Portability considerations

| Dependencia | Riesgo | Recomendación |
|---|---|---|
| PATH | El cliente externo podría no localizar uv o uvx | Verificar el PATH del proceso que ejecuta el servidor |
| Working directory | El módulo `app.mcp_server` podría no ser localizado | Verificar el contexto de ejecución |
| Rutas absolutas | Configuración dependiente de un equipo específico | Favorecer configuraciones reutilizables |
| Entorno Python | Dependencias diferentes entre clientes | Mantener las dependencias reproducibles |
| Versiones externas | Cambios de comportamiento del servidor | Fijar versiones cuando sea posible |
| Conectividad | Indisponibilidad de servidores remotos | Validar conexión y manejo de fallos |

Se decidió no incorporar rutas absolutas personales en la propuesta de configuración.

#### 8. Security Analysis

La incorporación de servidores MCP amplía las capacidades de un agente, pero también introduce nuevas superficies de riesgo.

A partir de las recomendaciones de seguridad de Microsoft y de los conceptos estudiados durante el curso, se identificaron los siguientes controles:

| Riesgo | Control recomendado |
|---|---|
| Ejecución de código externo | Verificar el proveedor, código y dependencias antes de habilitar un servidor |
| Exposición de credenciales | Evitar secretos en archivos JSON versionados |
| Acceso excesivo a herramientas | Aplicar el principio de mínimo privilegio |
| Transferencia de información a terceros | Revisar los datos enviados a servidores remotos |
| Prompt injection | Tratar el contenido retornado por herramientas como datos no confiables |
| Cambios de dependencias | Utilizar versiones controladas y realizar regresión |
| Configuraciones compartidas | Revisar las modificaciones antes de aceptarlas |

Los servidores locales pueden ejecutar operaciones utilizando los permisos del proceso que los inicia. Por otra parte, las herramientas remotas pueden recibir información enviada por el cliente.

El uso de MCP no elimina la necesidad de establecer límites de confianza, mecanismos de autorización y controles sobre las operaciones realizadas por las herramientas.

Los controles anteriores corresponden a recomendaciones de diseño. No se realizaron pruebas de seguridad ofensivas ni se comprobó experimentalmente su implementación desde Copilot.

#### 9. QA Execution Report

##### 9.1. Requirements Traceability Matrix

| ID | Requisito | Evidencia | Estado |
|---|---|---|---|
| REQ-A01 | Identificar el archivo de configuración | Sección 3 | PASS |
| REQ-A02 | Identificar el mecanismo basado en command | Secciones 4 y 5 | PASS |
| REQ-A03 | Identificar el mecanismo basado en url | Secciones 4 y 5 | PASS |
| REQ-A04 | Identificar el alcance de configuración | Sección 3 | PASS |
| REQ-A05 | Registrar fuentes y fecha de consulta | Sección 2 | PASS |

Cobertura documental de requisitos: 5/5 (100 %).

##### 9.2. Validation Matrix

| ID | Validación | Tipo | Estado |
|---|---|---|---|
| TC-A01 | Identificación del archivo de configuración | Documental | PASS |
| TC-A02 | Configuración mediante command | Documental | PASS |
| TC-A03 | Configuración mediante url | Documental | PASS |
| TC-A04 | Identificación del alcance | Documental | PASS |
| TC-A05 | Identificación de fuentes oficiales | Documental | PASS |
| TC-A06 | Revisión del JSON actual | Inspección local | PASS |
| TC-A07 | Diseño de configuración equivalente | Documental | PASS |
| TC-A08 | Disponibilidad de uv | Entorno local | PASS |
| TC-A09 | Disponibilidad de uvx | Entorno local | PASS |
| TC-A10 | Verificación del directorio actual | Entorno local | PASS |
| TC-A11 | Análisis de riesgos de seguridad | Documental | PASS |
| TC-A12 | Análisis de portabilidad | Documental | PASS |

##### 9.3. Execution Summary

| Indicador | Resultado |
|---|---:|
| Validaciones planificadas | 12 |
| Validaciones completadas | 12 |
| PASS | 12 |
| FAIL | 0 |
| BLOCKED | 0 |
| Execution progress | 100 % |
| Pass rate | 100 % |
| Pruebas funcionales desde Copilot | 0 |

Las métricas corresponden a verificaciones documentales y del entorno local. No representan doce pruebas funcionales ni confirman la interoperabilidad efectiva con Copilot.

#### 10. Findings and Risk Management

| ID | Hallazgo | Estado |
|---|---|---|
| OBS-A01 | Coincidencia del objeto `mcpServers` | Confirmado documentalmente |
| OBS-A02 | Diferencias en la ubicación de archivos de configuración | Confirmado documentalmente |
| OBS-A03 | Dependencia de disponibilidad de uv y uvx | Verificado en PowerShell |
| OBS-A04 | Dependencia del contexto de ejecución | Riesgo potencial de portabilidad |
| OBS-A05 | Ausencia de integración funcional desde Copilot | Limitación del alcance |
| OBS-A06 | Posibilidad de ejecución de código externo | Riesgo potencial |
| OBS-A07 | Posible exposición de credenciales | Riesgo potencial |
| OBS-A08 | Acceso excesivo a herramientas | Riesgo potencial |
| OBS-A09 | Transferencia de datos a servidores remotos | Riesgo potencial |
| OBS-A10 | Prompt injection mediante contenido externo | Riesgo potencial |
| OBS-A11 | Cambios en dependencias externas | Riesgo potencial |

Los riesgos potenciales no representan vulnerabilidades explotadas ni defectos funcionales confirmados en el proyecto.

#### 11. Token Usage and Resource Consumption

No se ejecutaron consultas al agente desarrollado con Gemini durante el nivel avanzado.

Las verificaciones locales se realizaron mediante comandos de PowerShell y Git que no requieren invocaciones al modelo.

| Etapa | Consultas al agente LLM | Tokens registrados |
|---|---:|---:|
| Práctica oficial | 3 | 9.786 |
| Nivel básico | 1 | 6.300 |
| Nivel de implementación | 4 | 26.031 |
| Nivel avanzado | 0 | 0 |
| Total | 8 | 42.117 |

Estas métricas corresponden exclusivamente a las ejecuciones del agente del proyecto. No incluyen el consumo de herramientas de IA utilizadas como apoyo durante la investigación y documentación.

#### 12. Limitaciones

- La configuración de Copilot se investigó mediante documentación oficial.
- No se creó el archivo `.mcp.json` propuesto.
- No se instalaron servidores MCP adicionales desde VS Code.
- No se verificó el descubrimiento de herramientas desde Copilot.
- No se ejecutaron pruebas de interoperabilidad entre Copilot y nuestro servidor.
- No se comprobó el PATH ni el directorio de ejecución del proceso de Copilot.
- No se realizaron pruebas de seguridad, rendimiento o concurrencia desde el cliente externo.
- La documentación consultada puede cambiar en futuras versiones de VS Code.
- Los resultados de disponibilidad de ejecutables corresponden únicamente al entorno de PowerShell utilizado.

#### 13. Conclusiones y aprendizaje

La investigación permitió identificar que MCP proporciona un mecanismo estandarizado para integrar herramientas y fuentes de datos con diferentes agentes.

La comparación entre nuestro proyecto y Visual Studio Code evidenció similitudes en la definición de servidores, comandos, argumentos y endpoints.

También permitió reconocer que la interoperabilidad requiere considerar no solamente el protocolo, sino también las diferencias de configuración, los permisos, las dependencias y el entorno de ejecución.

Desde la perspectiva de Quality Assurance, una configuración documentalmente compatible debe diferenciarse de una integración funcionalmente validada.

Para confirmar la interoperabilidad en un escenario posterior, sería necesario configurar el cliente externo, verificar el inicio de los servidores, inspeccionar las herramientas descubiertas y ejecutar pruebas funcionales y negativas.

**Resultado final del nivel avanzado: PASS respecto a los requisitos documentales de la actividad. La interoperabilidad funcional con Copilot permanece fuera del alcance evaluado.**

---

### Resultados consolidados de Lecture 06

#### Academic Completion

| Nivel | Resultado |
|---|---|
| Práctica oficial | PASS respecto a los objetivos principales |
| Nivel básico | PASS |
| Nivel de implementación | PASS con hallazgo residual no bloqueante |
| Nivel avanzado | PASS documental |

Se completaron los tres niveles de la tarea, aunque el curso únicamente exigía seleccionar al menos uno.

#### Consolidated Quality Assurance Results

| Etapa | Validaciones | PASS | FAIL | Pass rate |
|---|---:|---:|---:|---:|
| Práctica oficial | 35 | 33 | 2 | 94,29 % |
| Nivel básico | 19 | 19 | 0 | 100 % |
| Nivel de implementación | 64 | 63 | 1 | 98,44 % |
| Nivel avanzado | 12 | 12 | 0 | 100 % |
| Total | 130 | 127 | 3 | 97,69 % |

Las métricas consolidadas representan el estado final de las validaciones registradas durante las diferentes etapas, incluyendo revisiones de código, criterios de aceptación, verificaciones documentales y casos de prueba.

No representan 130 pruebas automatizadas independientes.

Las ejecuciones históricas fallidas o bloqueadas que fueron posteriormente reejecutadas se conservaron en la documentación de sus respectivas etapas.

#### Automated Regression Results

| Ejecución | PASS | FAIL | Warnings |
|---|---:|---:|---:|
| Nivel básico | 21 | 0 | 1 |
| Nivel de implementación | 21 | 0 | 1 |

Se mantuvo un pass rate del 100 % en ambas ejecuciones de la suite automatizada existente.

La advertencia ambiental relacionada con los permisos de `.pytest_cache` permaneció abierta y no bloqueante.

#### Final Engineering Decisions

Se mantuvo la implementación de `make_quiz` mediante `return` para comunicar condiciones esperadas de ausencia de términos.

Se conservaron los riesgos residuales y los resultados negativos como parte de la trazabilidad del proceso de QA.

No se realizaron modificaciones adicionales al agente ni se incorporó la configuración propuesta de Copilot como un archivo ejecutable del proyecto.

#### Final Learning Outcome

Lecture 06 permitió comprender la separación entre agentes, herramientas y servidores MCP, así como la posibilidad de descubrir funcionalidades de manera dinámica sin modificar directamente el código del cliente.

El ejercicio también permitió evaluar la selección probabilística de herramientas, la validación de argumentos, los mecanismos de comunicación de errores, los fallbacks, el consumo de tokens y la importancia de verificar las diferentes capas de integración.

La aplicación de técnicas de Quality Assurance permitió complementar los requisitos académicos con evidencia reproducible, trazabilidad, análisis de riesgos y documentación de las limitaciones observadas.

**Resultado académico final de Lecture 06: actividades completadas satisfactoriamente, con riesgos residuales documentados y sin bloqueos funcionales activos.**