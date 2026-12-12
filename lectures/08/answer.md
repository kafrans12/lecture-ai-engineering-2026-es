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

<!-- Completa un nivel. -->

- Nivel (Básico / Implementación / Avanzado):
- Qué hiciste:
- Resultados:
- Observaciones o preguntas: