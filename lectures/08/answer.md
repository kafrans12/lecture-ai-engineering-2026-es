# Respuestas de la clase 08

## Práctica

### 1. Preparación del entorno

La práctica se desarrolló en GitHub Codespaces, utilizando
el fork personal del repositorio del curso AI Engineering
2026.

| Componente | Configuración |
|---|---|
| Rama de trabajo | lec08 |
| Referencia inicial | lec08-start |
| Commit inicial | 797f0c2 |
| Modelo | gemini-3.5-flash-lite |
| Framework del agente | Pydantic AI |
| Observabilidad | MLflow 3.18.0 |
| Almacenamiento de MLflow | SQLite local |
| Experimento | lec08-gate |
| Embedding model | gemini-embedding-001 |
| Dimensiones del embedding | 768 |
| RAG top-k | 5 |
| Evaluation set | lec08_regression.jsonl v1 |
| Idioma de evaluación | Español |
| Evaluador | Rule-based checks (no LLM judge) |

Durante la preparación se identificaron divergencias entre
la rama main del fork y el repositorio original del curso.

Para evitar conflictos y preservar el trabajo de las clases
anteriores, se utilizó la alternativa de preparación mediante
la etiqueta lec08-start:

```bash
git fetch -f https://github.com/matsuolab/lecture-ai-engineering-2026-es.git tag lec08-start
git switch -c lec08 lec08-start
uv sync --frozen
```

Se verificaron las dependencias, la disponibilidad de
MLflow 3.18.0 y la existencia de la variable de entorno
GEMINI_API_KEY, sin exponer su contenido.

### 2. Estrategia de evaluación

#### 2.1. Objetivo

Verificar que el Quality Gate sea capaz de detectar una
regresión en el comportamiento del agente que no sea
detectada por las pruebas unitarias tradicionales.

Adicionalmente, comprobar que la restauración de las
instrucciones originales permita recuperar el cumplimiento
de los criterios de calidad.

#### 2.2. Diseño experimental A-B-A

Se utilizó una estrategia experimental de tres ejecuciones:

| Escenario | Configuración | Resultado esperado |
|---|---|---|
| A - Baseline | Instrucciones originales | PASS |
| B - No-citations | Eliminación de la instrucción de citación | FAIL |
| A - Restored | Restauración de las instrucciones originales | PASS |

Se mantuvieron constantes el modelo, las herramientas,
el índice RAG, el modelo de embeddings y el conjunto
de evaluación.

La variable modificada intencionalmente fue la instrucción
de citación del agente.

#### 2.3. Casos de regresión

| ID | Tema |
|---|---|
| lec01-5steps | Cinco etapas de la ingeniería de IA |
| lec02-lora | Parámetros fijos y entrenables de LoRA |
| lec03-loop | Funcionamiento del bucle de un agente |

#### 2.4. Reglas del Quality Gate

| Regla | Criterio de aceptación |
|---|---|
| citation | La respuesta contiene una cita reconocida por el evaluador. |
| searched | El agente utiliza search_materials. |
| no_search_error | No se registran errores de búsqueda. |
| expected_lecture | La respuesta cita la clase esperada. |

El Gate se ejecuta en dos etapas:

- Stage 0: ejecución de pruebas unitarias y detección de
  diferencias de configuración respecto a la línea base.
- Stage 1: evaluación de los tres casos de regresión
  mediante el LLM y comprobación de las reglas.

Los cambios de configuración detectados en Stage 0 son
informativos. La modificación del fingerprint no implica
por sí misma el rechazo de una ejecución.

#### 2.5. Criterios de aceptación QA

- El baseline debe aprobar los tres casos de regresión.
- La eliminación de la instrucción debe permitir comprobar
  si el Gate detecta una regresión en las citas.
- Las pruebas unitarias deben mantenerse exitosas.
- El Gate debe devolver un código de salida distinto de
  cero cuando detecte un incumplimiento.
- La restauración debe recuperar el fingerprint original
  y el cumplimiento de las reglas de calidad.
- Las ejecuciones deben quedar registradas en MLflow.

### 3. STEP 1 - Ejecución del baseline

Resultado: APROBADO.

Comando ejecutado:

```bash
uv run --with mlflow==3.18.0 python -m app.gate
```

Resultados:

- Pruebas unitarias: 30/30 aprobadas.
- Tiempo de pruebas unitarias: 6.22 segundos.
- Casos de regresión: 3/3 aprobados.
- Reglas de calidad: 12/12 aprobadas.
- Cambios respecto a la línea base: ninguno.
- instructions_sha: 320695fe35b0.
- Quality Gate: PASS.
- Código de salida: 0.

#### 3.1. Incidente durante la evaluación

Durante la evaluación del caso lec02-lora se presentó
un error HTTP 503 (UNAVAILABLE), asociado a la
disponibilidad temporal del proveedor del modelo.

El mecanismo de reintento esperó 30 segundos y ejecutó
nuevamente el caso, obteniendo una respuesta exitosa.

El incidente no correspondió a un error de búsqueda RAG
ni a un incumplimiento de las reglas de citación.

La ejecución completa finalizó exitosamente.

#### 3.2. Análisis de trazas

Se registraron cuatro trazas:

| Caso | Tokens | Latencia (s) | Estado |
|---|---:|---:|---|
| lec01-5steps | 2721 | 2.869 | OK |
| lec02-lora - intento inicial | 346 | 1.542 | Error |
| lec02-lora - reintento | 3153 | 2.003 | OK |
| lec03-loop | 5979 | 3.140 | OK |
| Total | 12199 | 9.554 | 3 OK / 1 Error |

El Gate registró 11853 tokens correspondientes a los
casos completados exitosamente.

La diferencia de 346 tokens corresponde al intento
fallido registrado en MLflow.

Esto permite distinguir entre las métricas de evaluación
de casos completados y las métricas operativas de
observabilidad.

#### 3.3. Inspección del caso LoRA

Se inspeccionó la secuencia de ejecución:

```text
Agent.run_sync
└── Agent.run
    ├── GoogleModel.request
    ├── search_materials
    └── GoogleModel.request
```

La primera solicitud al modelo generó la llamada a la
herramienta de búsqueda. La segunda utilizó los resultados
recuperados para construir la respuesta.

La búsqueda recuperó las páginas 51, 52, 54, 60 y 61
de Lecture 02.

La respuesta identificó correctamente:

- W: pesos originales del modelo que permanecen fijos.
- A y B: matrices de rango bajo que se entrenan.

La página 52 fue recuperada y citada explícitamente.

Se verificó manualmente la correspondencia conceptual
de esta respuesta con la evidencia inspeccionada.

### 4. STEP 2 - Regresión inducida

Resultado del Quality Gate: FALLIDO.

Resultado de la prueba QA: APROBADO.

Se eliminó únicamente la siguiente instrucción del bloque
INSTRUCTIONS de app/agent.py:

```text
- Usa el campo `citation` para indicar la fuente de cada evidencia cuando esté disponible. Si falta, indica la sesión y la página. Distingue entre ejemplos, respuestas incorrectas y especificaciones antiguas presentes en los materiales.
```

Se verificó mediante git diff que no se introdujeran
modificaciones adicionales.

Comandos ejecutados:

```bash
git diff app/agent.py
uv run pytest -q
uv run --with mlflow==3.18.0 python -m app.gate --name no-citations
echo $?
```

Resultados:

- Pruebas unitarias independientes: 30/30 aprobadas.
- Pruebas unitarias dentro del Gate: 30/30 aprobadas.
- Tiempo de pruebas unitarias dentro del Gate: 4.69 s.
- Cambios detectados: Instrucciones.
- instructions_sha: 00b5bf2f2a0d.
- Casos de regresión: 0/3 aprobados.
- Reglas de calidad: 6/12 aprobadas.
- Quality Gate: FAIL.
- Código de salida: 1.

#### 4.1. Resultados individuales

| Caso | Citation | Searched | No search error | Expected lecture | Resultado |
|---|---|---|---|---|---|
| lec01-5steps | FAIL | PASS | PASS | FAIL | FAIL |
| lec02-lora | FAIL | PASS | PASS | FAIL | FAIL |
| lec03-loop | FAIL | PASS | PASS | FAIL | FAIL |

#### 4.2. Causa del fallo de STEP 2 a partir de las ejecuciones y trazas

La eliminación de la instrucción de citación provocó
que el agente dejara de utilizar el formato de referencias
reconocido por el evaluador.

Las tres respuestas fueron generadas correctamente desde
el punto de vista técnico y las búsquedas se ejecutaron
sin errores.

Sin embargo, las referencias no cumplieron el contrato
de salida esperado.

En el caso lec02-lora, la respuesta comenzó con:

```text
Según los materiales de la clase 02 (página 52)...
```

Aunque la respuesta identificó la clase y una página
recuperada, el formato no fue reconocido por la expresión
regular del Gate.

Por tanto, las reglas citation y expected_lecture
resultaron falsas.

Este comportamiento demuestra que una respuesta puede
ser conceptualmente correcta y aun así incumplir un
contrato de salida verificable mediante código.

#### 4.3. Localización del fallo

| Componente | Resultado |
|---|---|
| Disponibilidad del modelo | PASS |
| Ejecución del agente | PASS |
| Invocación de search_materials | PASS |
| Recuperación de documentos | PASS |
| Generación del formato de citación | FAIL |
| Detección del incumplimiento | PASS |
| Rechazo del cambio por el Gate | PASS |

La regresión se localizó en el comportamiento de
generación de la respuesta, no en la recuperación
de documentos.

#### 4.4. Análisis de trazas

| Caso | Tokens | Latencia (s) | Estado técnico |
|---|---:|---:|---|
| lec01-5steps | 2545 | 2.117 | OK |
| lec02-lora | 2956 | 1.624 | OK |
| lec03-loop | 5742 | 3.124 | OK |
| Total | 11243 | 6.865 | 3 OK |

Las tres trazas presentaron estado OK, mientras que
los tres casos fueron rechazados por el Gate.

Esto evidencia que el éxito técnico de una ejecución
no garantiza el cumplimiento de los criterios de calidad.

### 5. STEP 3 - Restauración de las instrucciones

Resultado: APROBADO.

Comandos ejecutados:

```bash
git restore app/agent.py
git diff app/agent.py
uv run --with mlflow==3.18.0 python -m app.gate --name restored
echo $?
```

La ausencia de diferencias en git diff confirmó la
restauración del archivo.

Resultados:

- Pruebas unitarias: 30/30 aprobadas.
- Tiempo de pruebas unitarias: 6.61 segundos.
- Cambios respecto a la línea base: ninguno.
- instructions_sha: 320695fe35b0.
- Casos de regresión: 3/3 aprobados.
- Reglas de calidad: 12/12 aprobadas.
- Quality Gate: PASS.
- Código de salida: 0.

#### 5.1. Análisis de trazas

| Caso | Tokens | Latencia (s) | Estado |
|---|---:|---:|---|
| lec01-5steps | 2759 | 2.116 | OK |
| lec02-lora | 3174 | 1.685 | OK |
| lec03-loop | 5880 | 3.324 | OK |
| Total | 11813 | 7.125 | 3 OK |

Los totales de tokens coinciden con las métricas
agregadas del Gate.

No se observaron errores ni reintentos fallidos en
esta ejecución.

#### 5.2. Validación manual de las citas restauradas

Se inspeccionó el artefacto gate_result.json para
comprobar la correspondencia entre las páginas citadas
y los pares de clase y página recuperados.

| Caso | Páginas recuperadas | Páginas citadas |
|---|---|---|
| lec01-5steps | 34, 51, 52, 53, 54 | 34, 51, 52 |
| lec02-lora | 47, 51, 52, 60, 61 | 52 |
| lec03-loop | 10, 12, 14, 18, 20, 21, 42, 50, 66 | 12, 20, 42 |

Resultados:

- Referencias explícitas: 12.
- Menciones de páginas: 14.
- Pares únicos de clase y página citados: 7.
- Pares citados presentes en retrieved: 7/7.
- Páginas citadas no recuperadas: 0.

La comprobación fue manual. El Gate original todavía
no implementa esta regla de pertenencia.

La presencia de una página citada en retrieved no
garantiza que su contenido respalde semánticamente
cada afirmación de la respuesta.

#### 5.3. Citas con múltiples páginas

Se identificaron referencias reales como:

```text
[Lecture 1 · PDF traducido, p. 34, 51]
[Lecture 1 · PDF traducido, p. 34, 52]
```

La expresión regular original reconoce la primera
página de estas referencias, pero no extrae todas
las páginas adicionales.

Este hallazgo proporciona un escenario real para
diseñar las pruebas del nivel Implementación.

### 6. Comparación consolidada de ejecuciones

#### 6.1. Fingerprints y parámetros

| Parámetro | Baseline | No-citations | Restored |
|---|---|---|---|
| model | gemini-3.5-flash-lite | Igual | Igual |
| instructions_sha | 320695fe35b0 | 00b5bf2f2a0d | 320695fe35b0 |
| tools_sha | cf8c21a503fb | Igual | Igual |
| index_sha | 4f905631e162 | Igual | Igual |
| embedding_model | gemini-embedding-001 (768 dimensions) | Igual | Igual |
| rag_top_k | 5 | 5 | 5 |
| eval_set | lec08_regression.jsonl v1 | Igual | Igual |
| eval_set_sha | 3ea1021ec29d | Igual | Igual |
| judge | Rule-based checks (no LLM judge) | Igual | Igual |
| git_commit | 797f0c2 | Igual | Igual |
| git_dirty | False | True | False |
| repeat | 1 | 1 | 1 |
| model_version | gemini-3.5-flash-lite | Igual | Igual |

El fingerprint restaurado coincide en sus nueve
propiedades con el baseline.

También coinciden los trece parámetros registrados
en MLflow.

#### 6.2. Métricas de calidad y rendimiento

| Métrica | Baseline | No-citations | Restored |
|---|---:|---:|---:|
| pass_rate | 1.00 | 0.00 | 1.00 |
| citation_rate | 1.00 | 0.00 | 1.00 |
| expected_lecture_rate | 1.00 | 0.00 | 1.00 |
| search_error_rate | 0.00 | 0.00 | 0.00 |
| requests_per_question | 2.3333 | 2.3333 | 2.3333 |
| searches_per_question | 1.3333 | 1.3333 | 1.3333 |
| latency_sec | 2.6700 | 2.2867 | 2.3767 |
| latency_sec_median | 2.87 | 2.12 | 2.12 |
| latency_sec_max | 3.14 | 3.12 | 3.32 |
| input_tokens | 11056 | 10645 | 11049 |
| output_tokens | 797 | 598 | 764 |
| Total tokens | 11853 | 11243 | 11813 |
| cost_usd | 0.0053093 | 0.0046885 | 0.0052247 |
| Run duration (s) | 48.6 | 21.0 | 24.3 |

Las latencias corresponden a los casos completados.

La duración total del baseline incluye el incidente
del proveedor y la espera de 30 segundos antes
del reintento.

Los costes registrados son estimaciones y no
representan una factura definitiva del proveedor.

#### 6.3. Comparación del coste por resultado aprobado

Como métrica complementaria se calculó:

Cost per passed case = Estimated cost / Passed cases

| Indicador | Baseline | No-citations | Restored |
|---|---:|---:|---:|
| Coste total USD | 0.0053093 | 0.0046885 | 0.0052247 |
| Casos aprobados | 3 | 0 | 3 |
| Coste por caso aprobado USD | 0.0017698 | N/A | 0.0017416 |

La ejecución no-citations presentó el menor coste
estimado, pero ninguna respuesta cumplió todas las
reglas de calidad.

El coste por caso aprobado no está definido cuando
no existen casos aprobados.

#### 6.4. Comparación del comportamiento del RAG

Para el caso LoRA se observaron los siguientes
conjuntos de páginas recuperadas:

| Ejecución | Páginas recuperadas |
|---|---|
| Baseline | 51, 52, 54, 60, 61 |
| No-citations | 6, 47, 51, 52, 60 |
| Restored | 47, 51, 52, 60, 61 |

Respecto al baseline:

- No-citations conservó 3/5 páginas: 60%.
- Restored conservó 4/5 páginas: 80%.

La página 52 permaneció disponible en las tres
ejecuciones.

La restauración del fingerprint no garantiza que
los resultados recuperados sean idénticos, debido
a la variabilidad de las consultas generadas por
el agente.

#### 6.5. Resultado de STEP 1-3 (aprobado / fallido)

| Indicador | STEP 1 | STEP 2 | STEP 3 |
|---|---|---|---|
| Escenario | Baseline | No-citations | Restored |
| Pruebas unitarias | 30/30 | 30/30 | 30/30 |
| Casos aprobados | 3/3 | 0/3 | 3/3 |
| Reglas aprobadas | 12/12 | 6/12 | 12/12 |
| Quality Gate | PASS | FAIL | PASS |
| Código de salida | 0 | 1 | 0 |
| Resultado esperado | PASS | FAIL | PASS |
| Resultado QA | PASS | PASS | PASS |

Los tres escenarios experimentales obtuvieron
el comportamiento esperado.

El fallo intencional de STEP 2 representa una
prueba negativa exitosa desde la perspectiva QA.

### 7. Observabilidad y persistencia en MLflow

Se utilizó el siguiente comando para iniciar el servidor:

```bash
uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
```

Las tres ejecuciones quedaron registradas en el
experimento lec08-gate:

- 797f0c2 (baseline).
- no-citations.
- restored.

Se inspeccionaron parámetros, métricas, tags, trazas
y artefactos de evaluación.

Durante la práctica se presentó una desconexión
de Codespaces. Después de recuperar el entorno y
reiniciar MLflow, se verificó que las cuatro trazas
originales continuaban disponibles.

Esta comprobación confirma la persistencia de la
evidencia ante el incidente observado, pero no
garantiza su conservación ante la eliminación
completa del Codespace.

#### 7.1. Balance acumulado

| Indicador | Resultado |
|---|---:|
| Ejecuciones del Gate | 3 |
| Escenarios QA exitosos | 3/3 |
| Pruebas unitarias dentro del Gate | 90/90 |
| Evaluaciones de regresión | 9 |
| Casos aprobados | 6 |
| Casos rechazados intencionalmente | 3 |
| Validaciones de reglas aprobadas | 30/36 |
| Trazas registradas | 10 |
| Trazas exitosas | 9 |
| Trazas con error | 1 |
| Tokens registrados por el Gate | 34909 |
| Tokens observados en trazas | 35255 |
| Diferencia por intento fallido | 346 |
| Coste estimado acumulado del Gate (USD) | 0.0152225 |

El total de pruebas unitarias corresponde a las
tres ejecuciones del Gate, sin incluir la ejecución
independiente de pytest realizada en STEP 2.

### 8. Observaciones o preguntas

#### 8.1. Hallazgos QA consolidados

| ID | Hallazgo | Implicación |
|---|---|---|
| QA-01 | Las pruebas unitarias permanecieron exitosas durante la regresión. | Se requieren evaluaciones del comportamiento real del LLM. |
| QA-02 | El hash de instrucciones cambió sin modificar el commit. | El commit por sí solo no identifica toda la configuración efectiva. |
| QA-03 | Una traza OK puede corresponder a una respuesta rechazada. | El éxito técnico y la calidad deben medirse por separado. |
| QA-04 | Un error HTTP 503 fue recuperado mediante reintento. | Es necesario distinguir disponibilidad del proveedor y calidad funcional. |
| QA-05 | Los intentos fallidos pueden consumir tokens. | Las métricas de casos completados no reflejan todo el consumo operativo. |
| QA-06 | El Gate reconoce formatos específicos de citación. | Una referencia comprensible para una persona puede incumplir el contrato automático. |
| QA-07 | El Gate original no valida la pertenencia de las páginas citadas. | Una página no recuperada podría superar las reglas actuales. |
| QA-08 | Se observaron citas con múltiples páginas. | La extracción debe considerar todas las páginas de una referencia. |
| QA-09 | La misma configuración produjo diferentes resultados recuperados. | Reproducibilidad de configuración no equivale a determinismo. |
| QA-10 | El menor coste no produjo mejores resultados de calidad. | Conviene evaluar conjuntamente coste y cumplimiento. |
| QA-11 | MLflow conservó las trazas después de la desconexión. | La evidencia histórica pudo recuperarse sin repetir las evaluaciones. |
| QA-12 | Las reglas actuales no comprueban exactitud semántica. | Se necesitan evaluaciones complementarias según el riesgo. |

#### 8.2. Limitaciones y oportunidades de mejora

- La muestra experimental es reducida: tres preguntas
  y una ronda por configuración.
- Los resultados no permiten garantizar el comportamiento
  de todas las ejecuciones futuras.
- El Gate comprueba reglas estructurales y de búsqueda,
  pero no evalúa exhaustivamente el significado.
- La regla expected_lecture depende del reconocimiento
  del formato de citación.
- La presencia de una cita no garantiza que la página
  haya sido recuperada ni que respalde una afirmación.
- El fingerprint de herramientas identifica sus esquemas,
  pero no necesariamente todos los cambios internos
  de implementación.
- La latencia de casos completados no incluye todos
  los tiempos asociados a errores y reintentos.
- Los costes registrados son estimaciones.
- La referencia japonesa del curso no se utilizó como
  comparación directa, debido a las diferencias de idioma
  y cantidad de evaluaciones.

#### 8.3. Preguntas para continuar el aprendizaje

1. ¿Cómo validar todas las páginas de una cita cuando
   contiene múltiples referencias?

2. ¿Cómo complementar las reglas deterministas con
   evaluaciones semánticas sin aumentar innecesariamente
   el coste de inferencia?

3. ¿Cómo establecer criterios de aceptación para un
   modelo alternativo considerando calidad, rendimiento,
   disponibilidad y coste?

4. ¿Cómo integrar el Quality Gate en CI/CD para evitar
   que una regresión llegue a producción?

### 9. Conclusiones de la práctica

La práctica permitió comprobar que las instrucciones
de un agente son componentes susceptibles a regresiones
y deben tratarse como elementos versionados y evaluables.

Al eliminar la instrucción de citación, las pruebas
unitarias continuaron aprobándose, pero los tres casos
de regresión incumplieron las reglas del Quality Gate.

La restauración de las instrucciones recuperó el
fingerprint original y el cumplimiento de los tres
casos evaluados.

MLflow permitió identificar la configuración efectiva,
analizar las causas de los fallos, comparar métricas
y conservar evidencia de las ejecuciones.

Desde la perspectiva QA, el principal aprendizaje
es que las pruebas tradicionales deben complementarse
con evaluaciones específicas del comportamiento del LLM,
observabilidad, control de cambios y criterios de
aceptación verificables.

El experimento A-B-A confirmó la capacidad del Gate
para detectar y rechazar la regresión inducida, así
como verificar la recuperación dentro de la muestra
evaluada.

---

## Tarea

### Nivel Básico — Evaluación de un modelo alternativo

#### 1. Objetivo y estrategia de evaluación

Evaluar la viabilidad de `gemini-3.1-flash-lite` como alternativa al modelo principal `gemini-3.5-flash-lite`, considerando calidad funcional, estabilidad, rendimiento, consumo de tokens, costes y resiliencia.

Se establecieron como criterios obligatorios:

- Aprobación de todas las pruebas unitarias y casos de regresión.
- Pass rate, citation rate y expected lecture rate del 100%.
- Search error rate del 0%.
- Quality Gate PASS y código de salida 0.
- Configuración controlada y resultados registrados en MLflow.

La latencia, el consumo y los costes se utilizaron como indicadores comparativos, sin establecer umbrales de rendimiento arbitrarios.

#### 2. Ejecución de los experimentos

Se ejecutó el modelo alternativo mediante una variable de entorno, sin modificar el código del agente:

```bash
AIE_MODEL=gemini-3.1-flash-lite uv run --with mlflow==3.18.0 python -m app.gate --repeat 3 --name backup-model
```

Debido a que el baseline de la práctica contenía una sola ronda, se realizó un experimento adicional con el modelo principal para garantizar el mismo número de preguntas y repeticiones:

```bash
uv run --with mlflow==3.18.0 python -m app.gate --repeat 3 --name primary-model-repeat3
```

Se conservaron las instrucciones, herramientas, índice RAG, modelo de embeddings, top-k, conjunto de evaluación y reglas del evaluador. Ambos experimentos se ejecutaron sobre el commit `45d4b14`, con el árbol de trabajo limpio.

El baseline original se mantuvo como referencia histórica, sin modificarlo.

#### 3. Resultados comparativos

| Indicador | Baseline 3.5 | Backup 3.1 | Primary 3.5 |
|---|---:|---:|---:|
| Rondas | 1 | 3 | 3 |
| Pruebas unitarias aprobadas | 30/30 | 30/30 | 30/30 |
| Casos completados | 3/3 | 9/9 | 9/9 |
| Casos aprobados | 3/3 | 7/9 | 8/9 |
| Pass rate | 100% | 77,78% | 88,89% |
| Citation rate | 100% | 77,78% | 88,89% |
| Expected lecture rate | 100% | 77,78% | 88,89% |
| Search error rate | 0% | 0% | 0% |
| Desviación estándar del pass rate | N/A | 19,25 pp | 19,25 pp |
| Requests por pregunta | 2,33 | 2,00 | 2,33 |
| Búsquedas por pregunta | 1,33 | 1,00 | 1,33 |
| Latencia media (s) | 2,67 | 3,29 | 2,31 |
| Latencia mediana (s) | 2,87 | 2,74 | 2,04 |
| Latencia máxima (s) | 3,14 | 6,34 | 3,44 |
| Input tokens | 11.056 | 22.661 | 33.267 |
| Output tokens | 797 | 2.893 | 2.529 |
| Total tokens | 11.853 | 25.554 | 35.796 |
| Tokens por pregunta | 3.951,00 | 2.839,33 | 3.977,33 |
| Coste estimado total (USD) | 0,00530930 | 0,01000475 | 0,01630260 |
| Coste por pregunta (USD) | 0,00176977 | 0,00111164 | 0,00181140 |
| Coste por caso aprobado (USD) | 0,00176977 | 0,00142925 | 0,00203783 |
| Quality Gate | PASS | FAIL | FAIL |
| Exit code | 0 | 1 | 1 |

La comparación principal corresponde a Backup y Primary, ambos con nueve casos evaluados.

| Caso de regresión | Backup R1/R2/R3 | Primary R1/R2/R3 |
|---|---|---|
| lec01-5steps | PASS / FAIL / PASS | PASS / PASS / PASS |
| lec02-lora | PASS / PASS / FAIL | PASS / PASS / FAIL |
| lec03-loop | PASS / PASS / PASS | PASS / PASS / PASS |

#### 4. Observabilidad y análisis de errores

Los experimentos quedaron registrados en MLflow, dentro de `lec08-gate`, mediante los runs `backup-model` y `primary-model-repeat3`.

| Indicador | Baseline | Backup | Primary |
|---|---:|---:|---:|
| Trazas totales | 4 | 11 | 11 |
| Trazas OK | 3 | 9 | 9 |
| Trazas Error | 1 | 2 | 2 |
| Éxito técnico por intento | 75% | 81,82% | 81,82% |
| HTTP 429 | 0 | 2 | 1 |
| HTTP 503 | 1 | 0 | 1 |
| Casos definitivamente interrumpidos | 0 | 0 | 0 |
| Tokens adicionales visibles en intentos fallidos | 346 | 345 | 2.157 |

Los errores HTTP 429 correspondieron al límite observado de 15 solicitudes por minuto del Free Tier. Los HTTP 503 correspondieron a indisponibilidad temporal por alta demanda del modelo. Todos los casos afectados finalizaron mediante reintentos.

Los rechazos funcionales se relacionaron con formatos de referencia no reconocidos por el evaluador:

| Modelo | Ronda | Caso | Formato observado |
|---|---:|---|---|
| Backup | 2 | lec01-5steps | `Lecture 1 · PDF traducido, págs. 34, 52-54` |
| Backup | 3 | lec02-lora | `Lecture 2, página 52` |
| Primary | 3 | lec02-lora | Identificadores como `lec02-main-p052` |

La expresión regular actual no reconoce estos formatos. Por ello, las reglas `citation` y `expected_lecture` fallaron simultáneamente, aunque las ejecuciones técnicas y las búsquedas RAG finalizaron correctamente.

#### 5. Principales hallazgos

1. **Variabilidad funcional:** el modelo principal pasó del 100% inicial al 88,89% al incrementar las repeticiones. Una sola ronda no permite garantizar estabilidad.

2. **Limitaciones del evaluador:** los rechazos observados están relacionados con formatos de citas. La revisión manual identificó referencias y contenido conceptualmente pertinente, lo que evidencia posibles falsos negativos desde la perspectiva semántica. Los resultados oficiales permanecen sin modificaciones.

3. **Dependencia entre reglas:** `citation` y `expected_lecture` dependen del mismo mecanismo de extracción. Además, el gate actual no verifica que todas las páginas citadas pertenezcan al conjunto recuperado.

4. **Rendimiento:** el modelo principal presentó una latencia media aproximadamente 29,69% menor que el alternativo, a pesar de realizar más solicitudes y búsquedas.

5. **Eficiencia económica:** el modelo alternativo redujo los tokens totales en 28,61%, el coste por pregunta en 38,61% y el coste por caso aprobado en 29,86%.

6. **Comportamiento RAG:** el ahorro de tokens se concentró en `lec03-loop`, donde el modelo alternativo realizó una búsqueda frente a dos del principal. Ambos aprobaron las tres repeticiones de este caso. No se puede generalizar el ahorro a otras preguntas.

7. **Resiliencia:** ambos modelos alcanzaron un 81,82% de éxito técnico por intento y completaron los nueve casos. La espera fija de 30 segundos no siempre respetó el tiempo recomendado por el proveedor, lo que evidencia una oportunidad de mejora mediante RetryInfo, backoff y rate limiting.

8. **Limitaciones de observabilidad:** las métricas agregadas del gate excluyen los tiempos de espera y el consumo de intentos fallidos. Las trazas complementan esta información y permiten diferenciar ejecución técnica exitosa de aprobación funcional.

9. **Dependencia del proveedor:** ambos modelos utilizan Google Gemini API. El cambio de modelo no garantiza independencia frente a incidentes generales del proveedor ni constituye un mecanismo automático de failover.

#### 6. Decisión de viabilidad

| Decisión | Resultado |
|---|---|
| Sustituir directamente el modelo principal por el alternativo | NO-GO |
| Aprobar una nueva liberación con los resultados actuales | NO-GO |
| Mantener el modelo alternativo como candidato de contingencia | HOLD |
| Fortalecer el evaluador y realizar una nueva evaluación | GO |

El modelo alternativo ofrece ventajas económicas y un menor consumo de recursos, pero no satisface los criterios obligatorios de calidad. El modelo principal presenta mejores resultados funcionales y de latencia, aunque tampoco supera el gate en tres rondas.

Se recomienda conservar el modelo alternativo como candidato y reconsiderar su viabilidad después de fortalecer la validación de citas y ejecutar nuevamente las pruebas bajo condiciones equivalentes.

#### 7. Limitaciones y oportunidades de mejora

- La muestra comprende únicamente tres preguntas diferentes y tres repeticiones por modelo; no permite establecer superioridad estadística general.
- La evaluación basada en reglas no garantiza corrección semántica ni relevancia de todas las evidencias.
- Las condiciones de disponibilidad del proveedor no fueron completamente controladas.
- Los costes son estimaciones de inferencia, no valores de facturación auditados.
- Se propone validar páginas citadas contra páginas recuperadas, incluyendo listas, rangos y formatos admitidos en español.
- Se debe definir explícitamente si los identificadores internos `page_id` forman parte del contrato de salida.
- Se recomienda ampliar la cobertura del evaluador mediante pruebas positivas, negativas y de regresión.

El nivel Básico se considera completado desde la perspectiva experimental: se ejecutaron los escenarios, se analizaron los resultados y se justificó la decisión de viabilidad, aunque los modelos no cumplieron todos los criterios del Quality Gate.

### Nivel Implementación — Validación de páginas citadas y recuperadas

#### 1. Objetivo

Ampliar el Quality Gate de Lecture 08 mediante una regla determinista que compruebe que todas las páginas citadas por el agente pertenecen al conjunto de páginas recuperadas por `search_materials`.

La implementación busca fortalecer la trazabilidad de las respuestas generadas mediante RAG, evitando aprobar respuestas que contienen referencias no recuperadas durante su ejecución.

#### 2. Análisis del evaluador original

El evaluador original contaba con cuatro reglas:

- `citation`: verifica la existencia de una cita.
- `searched`: verifica la ejecución de `search_materials`.
- `no_search_error`: comprueba la ausencia de errores de búsqueda.
- `expected_lecture`: verifica que se cite la clase esperada.

Durante la inspección se identificaron las siguientes limitaciones:

| ID | Hallazgo |
|---|---|
| DEF-IMP-01 | El parámetro `retrieved` estaba disponible, pero no se utilizaba para validar las citas. |
| DEF-IMP-02 | La expresión regular no reconocía determinados formatos de citación en español. |
| DEF-IMP-03 | Las listas y rangos de páginas no se verificaban completamente. |

Estas limitaciones permitían aprobar citas no recuperadas y rechazar determinados formatos de referencias válidas.

#### 3. Solución implementada

Se modificaron tres archivos:

| Archivo | Modificación |
|---|---|
| `app/gate.py` | Extracción de páginas, nueva regla, etiqueta y métrica agregada. |
| `tests/test_gate.py` | Incorporación de 28 pruebas automatizadas. |
| `data/eval/lec08_gate.json` | Documentación de la quinta regla de evaluación. |

Se implementó `extract_cited_pages()` para obtener pares únicos de clase y página, incluyendo referencias individuales, listas, rangos y marcadores en español e inglés.

La extracción conserva la referencia principal cuando existe una página traducida relacionada, respetando el criterio utilizado para construir `retrieved`.

La nueva regla se incorporó a `check_answer()`:

```python
"cited_pages_retrieved": (
    bool(cited_pages)
    and cited_pages.issubset(retrieved)
),
```

La comprobación de un conjunto no vacío evita aprobar respuestas sin citas mediante la propiedad de subconjunto vacío.

También se incorporaron:

- La etiqueta `Páginas recuperadas` en `CHECK_NAMES`.
- La métrica `cited_pages_retrieved_rate` en `summarize()`.
- La visualización de la métrica en `print_summary()`.
- La descripción de la regla en la configuración JSON.
- El rechazo de rangos invertidos o excesivamente grandes.

No se modificaron el modelo, las instrucciones del agente, la estrategia RAG, el índice, el conjunto de evaluación ni la línea base.

#### 4. Estrategia de pruebas — Test-Driven Development

Se aplicó una estrategia RED/GREEN para demostrar inicialmente las limitaciones del evaluador y posteriormente verificar la implementación.

| Etapa | Resultado observado |
|---|---|
| Pruebas originales del evaluador | 9/9 aprobadas |
| Diagnóstico inicial | 1/6 comportamientos esperados |
| RED | 28 fallidas y 9 aprobadas |
| Diagnóstico de extracción | 12/12 aprobados |
| Diagnóstico de reglas | 4/4 aprobados |
| Diagnóstico de visualización de métricas | 2/2 aprobados |
| GREEN — Evaluador | 37/37 aprobadas |
| GREEN — Suite completa | 58/58 aprobadas |

Los 28 casos incorporados cubren referencias individuales, listas, rangos, formatos en español e inglés, citas duplicadas, múltiples clases, ausencia de citas, páginas no recuperadas, referencias principales y consistencia de reglas y métricas.

Comandos de regresión:

```bash
uv run pytest tests/test_gate.py -q --tb=short
uv run pytest -q
```

La suite completa pasó de 30 a 58 pruebas automatizadas, sin eliminar las pruebas existentes.

#### 5. Validación funcional con el modelo principal

Se ejecutó el Quality Gate con la nueva regla:

```bash
uv run --with mlflow==3.18.0 python -m app.gate --name new-rule
```

Resultados:

- Stage 0: 58/58 pruebas aprobadas.
- Stage 1: 3/3 casos de regresión aprobados.
- Reglas aprobadas: 15/15.
- `cited_pages_retrieved_rate`: 100%.
- Quality Gate: PASS.
- Código de salida: 0.

MLflow registró tres trazas exitosas y ninguna traza con error.

La revisión del artefacto `gate_result.json` confirmó que las páginas citadas en los tres casos pertenecían a los conjuntos recuperados.

| Caso | Páginas citadas | Resultado |
|---|---|---|
| Five Steps | 34 | PASS |
| LoRA | 51–52 | PASS |
| Agent Loop | 10, 12, 14, 18, 20 | PASS |

Esta ejecución permitió validar referencias individuales, rangos y listas de páginas generadas por el modelo en condiciones reales.

#### 6. Validación complementaria de estabilidad

Como actividad adicional de QA, se ejecutaron tres rondas de evaluación:

```bash
uv run --with mlflow==3.18.0 python -m app.gate --repeat 3 --name new-rule-repeat3
```

| Caso | Ronda 1 | Ronda 2 | Ronda 3 |
|---|---|---|---|
| Five Steps | PASS | PASS | PASS |
| LoRA | PASS | PASS | PASS |
| Agent Loop | PASS | PASS | FAIL |

Se completaron los nueve casos, de los cuales ocho fueron aprobados.

La única regla incumplida fue `cited_pages_retrieved` en Agent Loop durante la tercera ronda.

El Quality Gate bloqueó el cambio y devolvió código de salida 1.

#### 7. Comparación de métricas

Experimento MLflow: `lec08-gate`.

| Indicador | new-rule | new-rule-repeat3 |
|---|---:|---:|
| Modelo | gemini-3.5-flash-lite | gemini-3.5-flash-lite |
| Rondas | 1 | 3 |
| Pruebas automatizadas | 58/58 | 58/58 |
| Casos completados | 3/3 | 9/9 |
| Casos aprobados | 3/3 | 8/9 |
| Reglas aprobadas | 15/15 | 44/45 |
| Pass rate | 100% | 88,89% |
| Citation rate | 100% | 100% |
| Expected lecture rate | 100% | 100% |
| Cited pages retrieved rate | 100% | 88,89% |
| Search error rate | 0% | 0% |
| Pass rate std | N/A | 0,192450 |
| Requests per question | 2,33 | 2,33 |
| Searches per question | 1,33 | 1,33 |
| Latencia media | 2,07 s | 2,17 s |
| Latencia mediana | 1,86 s | 1,97 s |
| Latencia máxima | 2,77 s | 3,05 s |
| Input tokens | 10.538 | 32.675 |
| Output tokens | 738 | 2.302 |
| Total tokens | 11.276 | 34.977 |
| Costo registrado USD | 0.0050064 | 0.0155575 |
| Trazas totales | 3 | 11 |
| Trazas OK | 3 | 9 |
| Trazas Error | 0 | 2 |
| Quality Gate | PASS | FAIL |
| Código de salida | 0 | 1 |

En la ejecución repetida se observaron dos incidentes de límite de uso del proveedor, recuperados mediante reintentos de 30 segundos.

Los intentos fallidos registraron 695 tokens adicionales, no incluidos en las métricas agregadas del Quality Gate. El consumo total observable en las trazas fue de 35.672 tokens.

#### 8. Detección de una cita no recuperada

El caso `lec03-loop` de la tercera ronda presentó el siguiente incumplimiento:

```python
cited_pages = {(3, 12), (3, 20), (3, 43)}

retrieved = {
    (3, 10), (3, 12), (3, 14),
    (3, 18), (3, 20), (3, 21),
    (3, 26), (3, 42), (3, 66)
}

cited_pages - retrieved
# {(3, 43)}
```

La página 43 fue citada por el modelo, pero no estaba registrada entre las páginas recuperadas.

| Regla | Resultado |
|---|---|
| citation | True |
| searched | True |
| no_search_error | True |
| expected_lecture | True |
| cited_pages_retrieved | False |

Considerando únicamente las cuatro reglas originales, el caso habría sido aprobado. Con la quinta regla, el Quality Gate lo rechazó correctamente.

La revisión manual de las nueve respuestas confirmó una concordancia de 9/9 con la nueva regla para los formatos de citación evaluados. Se identificaron 19 referencias únicas por respuesta, de las cuales 18 estaban respaldadas por las páginas recuperadas.

Este hallazgo demuestra la utilidad del control adicional sin implicar necesariamente que el contenido de la página 43 sea incorrecto o inexistente.

#### 9. Hallazgos y limitaciones

- La implementación permite detectar referencias no recuperadas que las cuatro reglas originales no identificaban.
- La extracción reconoce formatos adicionales de citación, incluyendo listas y rangos.
- Las 58 pruebas automatizadas fueron aprobadas en las ejecuciones realizadas.
- Una traza con estado `OK` en MLflow no garantiza la aprobación del Quality Gate.
- La nueva regla valida pertenencia al conjunto recuperado, pero no garantiza que la fuente respalde semánticamente cada afirmación.
- Los identificadores internos `page_id` no se validan como formato independiente de citación.
- El límite defensivo de expansión de rangos fue una decisión de implementación.
- No se garantiza la detección de todas las variantes de citas malformadas.
- El fingerprint actual no identifica específicamente la versión del evaluador.
- Los costos agregados no necesariamente incluyen todos los intentos fallidos.
- La muestra de evaluación es reducida y no permite generalizar la precisión del evaluador.

#### 10. Conclusión

El nivel Implementación fue validado satisfactoriamente mediante pruebas deterministas y ejecuciones reales del modelo.

La ejecución `new-rule` aprobó todos los casos, mientras que `new-rule-repeat3` permitió comprobar que el evaluador detecta y bloquea una cita no recuperada en condiciones reales.

La decisión de QA es PASS para la implementación del control y NO-GO para la liberación evaluada en la ejecución repetida, debido al incumplimiento detectado.

No se modificó el evaluador para forzar artificialmente una aprobación del 100%. El resultado negativo constituye evidencia del funcionamiento del mecanismo de protección.


### Nivel Avanzado — Quality Gate mediante GitHub Actions

#### 1. Objetivo

Automatizar la ejecución del Quality Gate mediante integración continua y verificar su capacidad para detectar una regresión de citación y aprobar nuevamente los casos después de restaurar las instrucciones originales.

#### 2. Configuración del pipeline

Se copió la plantilla oficial `lectures/08/gate.yml` a `.github/workflows/gate.yml`, verificando mediante SHA-256 que ambos archivos fueran idénticos.

| Componente | Configuración |
|---|---|
| Workflow | Control de calidad |
| Runner | `ubuntu-latest` |
| Eventos | `pull_request`, `workflow_dispatch` |
| Permisos | `contents: read` |
| Timeout | 15 minutos |
| Dependencias | `uv sync --frozen` |
| Modelo | `gemini-3.5-flash-lite` |
| Evaluation set | `lec08_regression.jsonl` v1 |
| Credenciales | GitHub Actions Secrets |
| Registro en MLflow | Deshabilitado mediante `--no-record` |

El secreto `GEMINI_API_KEY` se configuró específicamente para GitHub Actions, independientemente del secreto disponible en Codespaces.

El pipeline ejecuta las siguientes etapas:

- Stage 0: pruebas automatizadas sin llamadas al LLM.
- Stage 1: evaluación de regresión con el LLM cuando el secreto está disponible.
- Advertencia: notificación cuando Stage 1 se omite por ausencia del secreto.

#### 3. Estrategia experimental y trazabilidad

Se creó la rama `lec08-gate-test` a partir de `lec08` para aislar los cambios experimentales de la rama de entrega.

| Commit | Descripción |
|---|---|
| `3fd13d0` | Implementación de la validación de páginas recuperadas. |
| `c49c79f` | Instalación del workflow de GitHub Actions. |
| `9bf6463` | Eliminación controlada de una instrucción de citación. |
| `15bf04f` | Restauración de la instrucción mediante `git revert`. |

Se creó un Pull Request experimental desde `lec08-gate-test` hacia `lec08`, sin modificar el evaluador, las pruebas ni los casos de regresión.

La apertura del Pull Request activó automáticamente la primera ejecución. Posteriormente, la publicación del commit de restauración activó una segunda ejecución.

#### 4. Resultados de integración continua

| Indicador | Run 1 - Regresión | Run 2 - Recuperación |
|---|---:|---:|
| Evento | opened | synchronize |
| Commit evaluado en CI | `08225b0` | `4537ca9` |
| Hash de instrucciones | `00b5bf2f2a0d` | `320695fe35b0` |
| Cambios frente al baseline reportados | Instrucciones | Ninguno |
| Pruebas automatizadas | 58/58 | 58/58 |
| Advertencias de pytest | 1 | 1 |
| Casos aprobados | 0/3 | 3/3 |
| Reglas aprobadas | 6/15 | 15/15 |
| Pass rate | 0% | 100% |
| Citation rate | 0% | 100% |
| Expected lecture rate | 0% | 100% |
| Cited pages retrieved rate | 0% | 100% |
| Search error rate | 0% | 0% |
| Solicitudes por pregunta | 2.33 | 2.33 |
| Respuestas del modelo | 7 | 7 |
| Latencia promedio | 2.1 s | 8.9 s |
| Latencia mediana | 1.9 s | 8.6 s |
| Latencia máxima | 3.1 s | 12.8 s |
| Duración del job | 30 s | 46 s |
| Duración del workflow | 33 s | 48 s |
| Código de salida | 1 | 0 |
| Quality Gate | FAIL | PASS |
| Resultado QA | PASS | PASS |

El Expected lecture rate se calculó a partir de las reglas individuales. El código de salida 0 se infiere de la finalización exitosa del segundo workflow.

Los commits evaluados en CI corresponden a los commits de integración utilizados por GitHub Actions.

#### 5. Resultados por regla y caso

| Regla | Run 1 | Run 2 |
|---|---:|---:|
| Citation | 0/3 | 3/3 |
| Searched | 3/3 | 3/3 |
| No search error | 3/3 | 3/3 |
| Expected lecture | 0/3 | 3/3 |
| Cited pages retrieved | 0/3 | 3/3 |
| Total | 6/15 | 15/15 |

| Caso | Run 1 | Run 2 | Latencia Run 1 | Latencia Run 2 |
|---|---|---|---:|---:|
| `lec01-5steps` | FAIL | PASS | 1.9 s | 5.3 s |
| `lec02-lora` | FAIL | PASS | 1.3 s | 12.8 s |
| `lec03-loop` | FAIL | PASS | 3.1 s | 8.6 s |

La eliminación de la instrucción provocó incumplimientos en las tres reglas relacionadas con citación, aunque las búsquedas se realizaron sin errores.

Después de restaurar la instrucción, los tres casos aprobaron las cinco reglas, incluyendo `cited_pages_retrieved`, desarrollada durante el nivel Implementación.

#### 6. Hallazgos de calidad y rendimiento

- Stage 0 aprobó en ambos escenarios, mientras que Stage 1 detectó la regresión del comportamiento del LLM.
- La restauración recuperó el hash original de las instrucciones.
- GitHub Actions ejecutó automáticamente ambas evaluaciones sin intervención manual para iniciar el pipeline.
- La latencia promedio aumentó aproximadamente 4.24 veces, utilizando los valores redondeados reportados.
- El caso LoRA presentó el mayor incremento de latencia, de 1.3 a 12.8 segundos.
- La cantidad de solicitudes al modelo permaneció constante.
- No se dispone de evidencia suficiente para atribuir el incremento de latencia directamente al cambio de instrucciones.
- El uso de `git revert` permitió conservar el historial experimental y restaurar el contenido versionado.

#### 7. Branch Protection, Rulesets y CODEOWNERS

Se inspeccionó la configuración del repositorio sin modificar sus políticas.

| Control | Estado observado |
|---|---|
| GitHub Actions | Operativo |
| Quality Gate | Operativo |
| Classic Branch Protection | No se observaron reglas configuradas |
| Repository Rulesets | No existen reglas creadas |
| Required Status Checks | No configurados en las políticas inspeccionadas |
| CODEOWNERS en `lec08` | No existe |
| Stage 1 obligatorio | Condicionado a la disponibilidad del secreto |

Se verificó la ausencia de CODEOWNERS en las tres ubicaciones admitidas: `.github/CODEOWNERS`, `CODEOWNERS` y `docs/CODEOWNERS`.

Para un entorno productivo se recomienda:

- Exigir Pull Requests y revisiones independientes.
- Configurar el Quality Gate como required status check.
- Restringir los push directos y las excepciones de bypass.
- Exigir revisión de los responsables de los archivos críticos.
- Diferenciar una evaluación completa de una ejecución que omite Stage 1.

Ejemplo conceptual de `.github/CODEOWNERS`:

```text
/app/agent.py @organization/ai-engineering
/app/gate.py @organization/quality-engineering
/tests/test_gate.py @organization/quality-engineering
/data/eval/ @organization/quality-engineering
/.github/workflows/ @organization/devops
/.github/CODEOWNERS @organization/repository-admins
```

Los equipos son hipotéticos. CODEOWNERS debe complementarse con políticas que exijan la aprobación de los responsables para que su revisión sea obligatoria.

Estas configuraciones se presentan como recomendaciones y no fueron implementadas en el repositorio académico.

#### 8. Limitaciones

- Stage 0 se ejecuta dos veces debido a la configuración de la plantilla oficial.
- La ausencia del secreto puede permitir que el workflow finalice exitosamente sin evaluar el LLM.
- La advertencia de pytest observada en ambas ejecuciones no fue investigada.
- La latencia es informativa y no constituye una condición de rechazo.
- No se registraron trazas detalladas en MLflow debido al uso de `--no-record`.
- La validación de páginas recuperadas no garantiza la exactitud semántica de las respuestas.
- La muestra reducida no permite garantizar resultados deterministas.
- Un check fallido no garantiza por sí solo el bloqueo obligatorio del merge.

#### 9. Veredicto QA

| Escenario | Esperado | Obtenido | Veredicto QA |
|---|---|---|---|
| TC-ADV-01 - Detección de regresión | FAIL | FAIL | PASS |
| TC-ADV-02 - Recuperación funcional | PASS | PASS | PASS |

Escenarios experimentales aprobados: 2/2 (100%).

Se verificó el retorno a la rama `lec08`, sincronizada con `origin/lec08`, con directorio de trabajo limpio y commit `c49c79f`.

Los cambios experimentales no se incorporaron a la rama de entrega.

#### 10. Evidencias

- [Pull Request experimental](https://github.com/kafrans12/lecture-ai-engineering-2026-es/pull/9)
- [Historial de GitHub Actions](https://github.com/kafrans12/lecture-ai-engineering-2026-es/actions)
- Run 1 - Control de calidad: FAIL esperado, duración de 33 segundos.
- Run 2 - Control de calidad: PASS confirmado, duración de 48 segundos.
- [Rama experimental](https://github.com/kafrans12/lecture-ai-engineering-2026-es/tree/lec08-gate-test)

#### 11. Conclusión

El nivel Avanzado permitió validar el ciclo completo de detección, restauración y reevaluación automática de una regresión mediante integración continua.

Las pruebas demostraron que la evaluación del comportamiento del LLM complementa las pruebas unitarias y permite identificar incumplimientos que estas no detectan.

La decisión QA es PASS para los dos escenarios experimentales. Esto no equivale a una certificación de preparación para producción ni garantiza la ausencia de futuras regresiones.

Para un entorno productivo, se recomienda complementar el Quality Gate con políticas obligatorias de integración, revisión independiente y protección de los mecanismos de evaluación.