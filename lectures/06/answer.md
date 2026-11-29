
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