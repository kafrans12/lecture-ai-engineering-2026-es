# Lecture 02: resultados de referencia (obtenidos por el docente en una T4 con la versión original en japonés)

Las preguntas y respuestas del modelo son traducciones de la [ejecución del docente en japonés en una T4](https://github.com/matsuolab/lecture-ai-engineering-2026/tree/99750187aece75d2a3625a4eec77b657db54a0bd/lectures/02/reference). Los campos `raw` conservan las claves ausentes y las respuestas incorrectas. Los tiempos, las puntuaciones y las clasificaciones proceden de esa ejecución.

Si no se te asigna una GPU o el entrenamiento no termina a tiempo, sigue el apartado **4b** del cuaderno (`notebooks/lora_format_tuning.ipynb`) y continúa la comparación y el análisis con los resultados de esta carpeta.
Al entregar, establece `executed_training_myself` de la sección 7 en `False` e indica en `lectures/02/answer.md` hasta dónde pudiste ejecutar por tu cuenta.

| Archivo | Contenido |
|---|---|
| [`result.json`](result.json) | Configuración (`config`), versiones de bibliotecas, resúmenes antes y después del entrenamiento (`before` / `after`), preguntas con regresión y resultados de las preguntas de conocimiento |
| [`eval_before.json`](eval_before.json) | Salidas traducidas y puntuación original de las 21 preguntas antes del entrenamiento |
| [`eval_after.json`](eval_after.json) | Salidas traducidas y puntuación original de las 21 preguntas después del entrenamiento |

En la sección 6, el cuaderno original comprobó si cada pregunta figuraba en el conjunto de prueba. Por eso la última pregunta de control tiene `Aparece en la FAQ: false` en los resultados guardados. Este cuaderno también consulta los conjuntos de entrenamiento y validación para identificar preguntas respaldadas por la FAQ.

- Abre los archivos en GitHub o guárdalos con «Download raw file»
- Incluso con la misma semilla, el entrenamiento en GPU no se reproduce de forma exacta. Es normal que tus «preguntas con fallos restantes» difieran de las de referencia. Compara los tipos de fallos
