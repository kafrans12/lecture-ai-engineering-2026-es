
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

- Nivel elegido (Básico / Implementación / Avanzado) —
- Qué hiciste —
- Resultados —
- Observaciones y preguntas —
