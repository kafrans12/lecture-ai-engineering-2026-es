# Respuestas de la clase 07

## Práctica

<!-- Deja vacíos los pasos incompletos. Quita ID de cuenta, correo, tokens, contraseñas y URL pública. El ARN de STS contiene el correo. Usa el comando censurado de STEP 3, punto 5. -->

Usa el comando de STEP 3, punto 5, para los fragmentos del plan.

- STEP 3 última línea de plan

```text
Plan: 36 to add, 0 to change, 0 to destroy.
```

- STEP 3 bloque de `# aws_lambda_function.chat will be created` hasta la llave de cierre

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 última línea de apply

```text
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
```

- STEP 4 `cloudfront_distribution_id`

```text
<E29AQNPKWYM6ZW>
```

- STEP 5 primera línea de curl sin autenticar

```text
HTTP/2 401
```

- STEP 5 registros de Lambda filtrados según la práctica

```text
2026-12-06T17:47:50.388000+00:00 [LOG_STREAM_REDACTED] Using model: us.amazon.nova-lite-v1:0
2026-12-06T17:47:54.325000+00:00 [LOG_STREAM_REDACTED] Bedrock response: {"output": {"message": {"content": [{"text": "La inteligencia artificial es una rama de la informática que se centra en la creación de sistemas capaces de realizar tareas que requieren inteligencia humana. La diferencia entre inteligencia artificial y machine learning es que la primera es un campo amplio que abarca muchas técnicas, mientras que el segundo se refiere a un enfoque específico que implica el uso de algoritmos para que los sistemas aprendan de los datos. En resumen, el machine learning es una técnica dentro del campo de la inteligencia artificial."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 31, "outputTokens": 94, "totalTokens": 125, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T17:47:54.328000+00:00 [LOG_STREAM_REDACTED] REPORT RequestId: [REQUEST_ID_REDACTED] Duration: 5758.99 ms Billed Duration: 6104 ms Memory Size: 128 MB Max Memory Used: 92 MB Init Duration: 344.59 ms
```

- Observaciones y preguntas

### 1. Objetivo y estrategia de validación

Además de ejecutar los pasos establecidos en la práctica, apliqué un enfoque de Quality Assurance orientado a validar la infraestructura, la configuración del entorno, la seguridad, el funcionamiento de la aplicación y su comportamiento operativo.

La estrategia incluyó:

- Revisión estática de configuraciones y código.
- Validación de prerrequisitos y dependencias.
- Inspección del plan de Terraform antes del despliegue.
- Verificación de recursos desplegados.
- Pruebas positivas y negativas de acceso.
- Validación funcional End-to-End.
- Evaluación cualitativa de la respuesta del LLM.
- Análisis de logs, consumo de tokens y rendimiento.
- Identificación de riesgos y oportunidades de mejora.
- Verificación de consistencia entre infraestructura y configuración declarada.

### 2. Resultados de QA

| Indicador | Resultado |
|---|---:|
| Validaciones únicas | 71 |
| Ejecuciones totales, incluyendo retest | 72 |
| Validaciones aprobadas | 70 |
| Validaciones fallidas | 1 |
| Tasa de aprobación | 98,59 % |
| Defectos funcionales confirmados | 0 |
| Hallazgos de seguridad IAM | 1 |
| Incidentes de ejecución cerrados | 1 |
| Ejecuciones exitosas mediante fallback | 1 |
| Recursos administrados por Terraform | 36 |
| Bucket adicional para el estado remoto | 1 |
| Drift detectado en la comprobación final | 0 |

Las validaciones incluyen controles de infraestructura, configuración, seguridad y funcionamiento. No corresponden exclusivamente a pruebas funcionales automatizadas.

La validación fallida corresponde a una restricción externa de consumo de Amazon Bedrock en la cuenta asignada, no a un defecto funcional confirmado de SimpleChat.

### 3. Validación del entorno y dependencias

Se verificaron las siguientes versiones:

| Herramienta | Versión |
|---|---|
| Terraform | 1.17.2 |
| AWS CLI | 2.43.3 |
| Node.js | 26.14.0 |
| npm | 11.21.3 |
| AWS Provider | 6.73.0 |
| Archive Provider | 2.8.1 |

Se comprobó la autenticación mediante AWS IAM Identity Center y la utilización del perfil correspondiente a la cuenta asignada para la práctica.

La instalación de dependencias y compilación del frontend finalizaron correctamente.

Resultados de npm:

- 204 paquetes instalados.
- 205 paquetes auditados.
- 0 vulnerabilidades reportadas por npm audit.
- Compilación exitosa mediante Vite.

La ausencia de vulnerabilidades reportadas no garantiza que todas las dependencias estén libres de riesgos.

### 4. Validación de Infrastructure as Code

Se verificó:

- Inicialización correcta del backend remoto S3.
- Compatibilidad de las versiones de Terraform y sus proveedores.
- Formato y validación sintáctica de la configuración.
- Restricción de la cuenta AWS mediante `allowed_account_ids`.
- Configuración del correo autorizado mediante `allowed_emails`.
- Exclusión de archivos sensibles mediante `.gitignore`.
- Generación y revisión del plan antes de aplicar cambios.

El plan contempló exclusivamente la creación de recursos, sin modificaciones ni eliminaciones.

| Servicio | Recursos administrados |
|---|---:|
| API Gateway | 17 |
| S3 | 8 |
| Cognito | 3 |
| IAM | 3 |
| Lambda | 2 |
| CloudFront | 2 |
| CloudWatch | 1 |
| Total | 36 |

Amazon Bedrock se utiliza como servicio administrado y no constituye un recurso adicional creado por este plan.

El bucket S3 utilizado para almacenar el estado remoto fue creado mediante un script independiente, por lo que no forma parte de los 36 recursos administrados por Terraform.

Después del despliegue se verificó la existencia de los 36 recursos mediante el estado de Terraform.

### 5. Validación de seguridad

| Control | Resultado | Evidencia |
|---|---|---|
| Restricción de cuenta AWS | PASS | Configuración y plan exitoso en la cuenta autorizada |
| Estado remoto privado | PASS | Bloqueo de acceso público |
| Versionado del estado remoto | PASS | Enabled |
| Cifrado del estado remoto | PASS | SSE-S3 AES256 |
| Restricción de transporte inseguro | PASS | Política DenyInsecureTransport inspeccionada |
| Autenticación Cognito | PASS | Inicio de sesión exitoso |
| Cambio de contraseña temporal | PASS | Flujo completado |
| Restricción de registro público | PASS | Configuración revisada |
| API sin autenticación | PASS | HTTP 401 |
| Acceso directo anónimo al objeto S3 | PASS | HTTP 403 |
| Acceso mediante CloudFront | PASS | Interfaz disponible |
| Cifrado por defecto del bucket frontend | PASS | SSE-S3 AES256 |
| Permisos IAM de Bedrock | PASS con observaciones | Permisos de invocación con Resource wildcard |

La política del bucket frontend permite a CloudFront realizar `s3:GetObject` y restringe el acceso mediante `AWS:SourceArn` a la distribución configurada.

Se identificó un hallazgo relacionado con el principio de mínimo privilegio: la política IAM permite las acciones de invocación de Bedrock sobre `Resource: "*"`.

Se recomienda evaluar una restricción de estos permisos a los modelos, perfiles de inferencia y recursos estrictamente necesarios.

El hallazgo corresponde a una oportunidad de endurecimiento de seguridad. No se realizó una explotación ni se confirmó un acceso indebido.

También se observó el uso de comodines en la configuración CORS. Se recomienda evaluar su necesidad y restringir los orígenes cuando sea apropiado. Esto no constituye por sí solo una vulnerabilidad de autenticación.

### 6. Validación funcional End-to-End

Se verificó el siguiente flujo:

1. Acceso a la aplicación mediante CloudFront.
2. Recepción del correo de invitación de Cognito.
3. Inicio de sesión con contraseña temporal.
4. Cambio obligatorio de contraseña.
5. Acceso a la interfaz de SimpleChat.
6. Envío de una consulta al LLM.
7. Recepción y visualización de una respuesta.
8. Verificación de los registros correspondientes en CloudWatch.

Consulta utilizada:

> Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

La respuesta fue pertinente, conceptualmente correcta para el nivel solicitado, redactada en español y respetó el límite de palabras establecido.

No se identificaron errores conceptuales evidentes ni alucinaciones en la respuesta evaluada.

Esta conclusión corresponde únicamente a la consulta ejecutada y no permite generalizar la calidad del modelo a otros escenarios.

### 7. Validación negativa de autenticación

Se ejecutó una solicitud POST al endpoint de chat sin proporcionar un token de autenticación.

Resultado:

```text
HTTP/2 401
```

Posteriormente se consultaron los registros de Lambda correspondientes al intervalo de la prueba y no se encontraron nuevas entradas.

El resultado es consistente con el rechazo de la solicitud por parte del autorizador de Cognito en API Gateway antes de invocar Lambda.

No se verificaron métricas independientes de invocación para esta solicitud.

### 8. Manejo de fallos y fallback

Durante la prueba inicial de acceso directo a Amazon Bedrock mediante AWS CLI se obtuvo:

```text
ThrottlingException: Too many tokens per day, please wait before trying again.
```

Durante la ejecución autenticada de SimpleChat, los registros mostraron que Lambda intentó utilizar Bedrock y encontró nuevamente una restricción de consumo.

La aplicación activó el mecanismo de fallback mediante el rol compartido proporcionado para la clase 07.

El flujo completó exitosamente la generación de una respuesta utilizando el modelo:

```text
us.amazon.nova-lite-v1:0
```

Este comportamiento permitió verificar:

- Detección de una excepción del proveedor.
- Activación del mecanismo alternativo.
- Utilización del rol compartido.
- Recuperación de la operación.
- Generación exitosa de la respuesta.
- Registro de los eventos en CloudWatch.

El fallback mitiga la restricción observada, pero no elimina la limitación de consumo de la cuenta original.

El rol compartido constituye una dependencia temporal del entorno académico y no debe asumirse como una solución permanente de producción.

### 9. Observabilidad y métricas operativas

| Métrica | Resultado |
|---|---:|
| Modelo | Amazon Nova Lite |
| Input tokens | 31 |
| Output tokens | 94 |
| Total tokens | 125 |
| Cache read input tokens | 0 |
| Cache write input tokens | 0 |
| Stop reason | end_turn |
| Lambda duration | 5758,99 ms |
| Billed duration | 6104 ms |
| Init duration | 344,59 ms |
| Memoria configurada | 128 MB |
| Memoria máxima utilizada | 92 MB |
| Utilización máxima de memoria | 71,88 % |
| Timeout configurado | 30 segundos |
| Proporción del timeout utilizada | 19,20 % |

La ejecución presentó un cold start, identificado mediante `Init Duration`.

La duración registrada incluye el procesamiento de Lambda, el intento fallido de acceso directo a Bedrock y la recuperación mediante fallback. Por tanto, no representa exclusivamente la latencia de inferencia del modelo ni el tiempo total percibido por el usuario.

La función finalizó dentro del timeout configurado y sin agotar la memoria disponible.

Las métricas corresponden a una única ejecución exitosa. No constituyen una prueba de carga, un benchmark ni una medición representativa de percentiles de latencia.

### 10. Gestión de incidentes

Se presentó inicialmente un error de acceso a la URL de CloudFront:

```text
DNS_PROBE_FINISHED_NXDOMAIN
```

Se verificó el estado de la distribución:

```json
{
  "Status": "Deployed",
  "Enabled": true
}
```

La causa identificada fue la concatenación del resultado de `terraform output -raw` con el prompt de la terminal, lo que generó una URL incorrecta al abrir el enlace.

Se corrigió la URL y se realizó un retest exitoso sin modificar la infraestructura.

Clasificación:

- Incidente de ejecución de prueba.
- Estado: cerrado.
- Retest: PASS.
- Defecto funcional de la aplicación: no confirmado.

Como medida preventiva se utilizará una salida con salto de línea:

```bash
terraform output -raw cloudfront_url; echo
```

### 11. Verificación de drift

Después del despliegue y de las pruebas funcionales se ejecutó:

```bash
terraform plan -detailed-exitcode
```

Resultado:

```text
No changes. Your infrastructure matches the configuration.

Terraform has compared your real infrastructure against your configuration and found no differences, so no changes are needed.

Exit code: 0
```

No se detectaron diferencias entre la configuración declarada y los atributos de infraestructura evaluados por Terraform.

Este resultado establece una línea base para las modificaciones que se realizarán durante la tarea.

### 12. Línea base para la tarea

| Parámetro | Valor inicial |
|---|---|
| Modelo | us.amazon.nova-lite-v1:0 |
| Runtime | python3.14 |
| Memoria | 128 MB |
| Timeout | 30 segundos |
| Publicación automática de versiones | false |
| Concurrencia reservada | -1 |
| Max tokens | 512 |
| Temperature | 0.7 |
| Top P | 0.9 |
| Retención de logs | 7 días |
| Región | us-east-1 |

Esta configuración se utilizará como referencia para las pruebas de regresión, cambios de implementación, integración de proveedores y estrategias de despliegue seguro.

### 13. Riesgos y limitaciones

- Restricción de consumo directo de Bedrock en la cuenta asignada.
- Dependencia temporal del rol compartido.
- Permisos de invocación de Bedrock con alcance amplio.
- Configuración CORS con comodines.
- Registro del contenido de prompts y respuestas en CloudWatch, con posibles implicaciones de privacidad.
- Ausencia de pruebas de carga, concurrencia y estrés.
- Bloqueo concurrente del estado remoto no probado dinámicamente.
- Recuperación de versiones anteriores del estado remoto no ejecutada.
- Casos negativos adicionales de validación de variables diseñados, pero no ejecutados.
- Costes potenciales mientras permanezcan desplegados los recursos AWS.

### 14. Preguntas y oportunidades de mejora

- ¿Cómo restringir los permisos de Bedrock sin afectar los perfiles de inferencia utilizados?
- ¿Cómo implementar un mecanismo de fallback adecuado para producción?
- ¿Cómo evitar registrar información sensible en los prompts y respuestas?
- ¿Qué métricas y umbrales deberían utilizarse como Quality Gates antes de promover una nueva versión?
- ¿Cómo medir el impacto de los cold starts y del fallback sobre la latencia?
- ¿Cómo establecer presupuestos de ejecución y alertas de consumo?
- ¿Cómo garantizar una estrategia de rollback reproducible mediante Terraform?

### 15. Uso de IA y verificaciones propias

Utilicé ChatGPT como herramienta de apoyo para:

- Interpretar los requisitos de la práctica.
- Diseñar escenarios y controles complementarios de QA.
- Comprender la configuración de Terraform y los servicios AWS.
- Preparar comandos de inspección.
- Analizar resultados, errores y registros.
- Consolidar métricas y documentar hallazgos.

Ejecuté personalmente los comandos en GitHub Codespaces, configuré la autenticación AWS, revisé los resultados obtenidos, realicé el despliegue, completé el flujo de autenticación y ejecuté las pruebas funcionales.

Las conclusiones se fundamentaron en las evidencias obtenidas durante la práctica, diferenciando los resultados observados de las recomendaciones y escenarios pendientes.

### 16. Conclusión de la práctica

La práctica permitió desplegar una aplicación de inteligencia artificial mediante servicios administrados de AWS e Infrastructure as Code.

Se verificaron los principales controles de autenticación, acceso, configuración, observabilidad y funcionamiento, incluyendo el comportamiento de recuperación ante una restricción externa de Bedrock.

La infraestructura quedó desplegada y operativa, con una línea base sin drift detectado, para continuar con los niveles de la tarea.


## Tarea

- Progreso (Básico / Implementación / Avanzado 1 / Avanzado 2)
- Trabajo y observaciones
- Resultados básicos (funcionamiento, acceso, arquitectura y estimación mensual)
- Uso de IA y verificaciones propias

### Implementación

- Cambio y razón
- Diferencias en el plan (línea final y recursos)
- Resultados de la misma pregunta antes y después
- Reversión y resultado

### Avanzado 1

- Proveedor y modelo
- Autenticación y formato de solicitudes/respuestas
- Cómo proporcionaste la clave (sin incluirla)
- Fallo observado, causa y fundamento de la corrección
- Resultado, por ejemplo, en los registros
- Restauración para Avanzado 2 (línea final del plan y `Using model:`)

### Avanzado 2

<!-- Censura los ID de cuenta y correos. Usa el comando de STEP 3 para los planes. -->

- 2-1 criterios antes de Green y cambio Green
- 2-1 últimas líneas de los planes (alias, canario, cambio y reversión)
- 2-1 conteos por versión y diferencias en los registros
- 2-1 decisión y motivo, y duración de la reversión
- 2-1 divergencia fuera de Terraform y reconciliación
- 2-2 agente y prompt
- 2-2 informe y decisión para despliegue, canario y cambio
- 2-2 errores o reglas incumplidas y diferencias con 2-1

## Limpieza

- Estado (hecha / prevista, con fecha)
- Última línea de `terraform destroy`
- Última línea de eliminación del bucket de estado (oculta el ID de cuenta)
