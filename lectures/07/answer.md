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
[DISTRIBUTION_ID_REDACTED]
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

### Observaciones y resultados de la práctica

Se verificaron el entorno, la cuenta autorizada mediante SSO, el backend remoto, la compilación del frontend y el plan antes de aplicar. Terraform 1.17.2, AWS CLI 2.43.3, Node.js 26.14.0 y npm 11.21.3; npm audit reportó cero vulnerabilidades.

La aplicación respondió correctamente en español a la pregunta sobre IA y machine learning. Los registros anteriores constituyen la línea base de Implementación. Se verificó HTTP 401 sin autenticación y HTTP 403 para acceso anónimo directo a S3.

El estado remoto tenía bloqueo de acceso público, versionado, cifrado SSE-S3 y política DenyInsecureTransport. Se identificó un permiso IAM de invocación Bedrock con Resource wildcard, CORS con comodines y registro de prompts/respuestas como riesgos para producción.

La primera invocación de Bedrock presentó ThrottlingException; el fallback al rol compartido temporal permitió completar la respuesta. Es un comportamiento previsto por el curso, no un defecto funcional confirmado. El rol compartido admite Nova Lite y Nova Micro y no constituye una solución permanente de producción.

Se presentó DNS_PROBE_FINISHED_NXDOMAIN por concatenar la URL de CloudFront con el prompt de terminal. Se corrigió la URL y el retest fue exitoso, sin cambios en AWS. La comprobación final de Terraform indicó No changes.

| Indicador de QA | Resultado |
|---|---:|
| Validaciones únicas | 71 |
| Ejecuciones incluyendo retest | 72 |
| Validaciones aprobadas / fallidas | 70 / 1 |
| Defectos funcionales confirmados | 0 |
| Hallazgo IAM | 1 |

Estos controles incluyen infraestructura, configuración y seguridad; no son exclusivamente casos de prueba funcionales. No se probaron carga, bloqueo concurrente del estado ni recuperación de versiones del estado.

## Tarea

Nivel alcanzado: Básico, Implementación, Avanzado 1 y Avanzado 2 (2-1 y 2-2) completados. Los resultados NO-GO de los canarios corresponden a decisiones de aceptación, no a ejercicios incompletos.

### Resultados básicos

#### 1. Funcionamiento de la aplicación

Se verificó el funcionamiento de SimpleChat mediante una prueba
End-to-End, desde la autenticación del usuario hasta la generación
de una respuesta utilizando Amazon Bedrock.

Pregunta utilizada como línea base:

> Explica qué es la inteligencia artificial y cuál es la diferencia
> entre inteligencia artificial y machine learning. Responde en un
> máximo de 100 palabras.

La aplicación generó una respuesta coherente, relevante, en español
y dentro del límite de palabras solicitado.

| Indicador | Resultado observado |
|---|---|
| Fecha | 2026-12-06 |
| Hora de respuesta UTC | 17:47:54.325 |
| Región configurada | us-east-1 |
| Modelo | us.amazon.nova-lite-v1:0 |
| Tokens de entrada | 31 |
| Tokens de salida | 94 |
| Tokens totales | 125 |
| Tokens leídos desde caché | 0 |
| Tokens escritos en caché | 0 |
| Duración Lambda | 5758.99 ms |
| Duración facturada | 6104 ms |
| Duración de inicialización | 344.59 ms |
| Memoria asignada | 128 MB |
| Memoria máxima utilizada | 92 MB |
| Motivo de finalización | end_turn |
| Resultado funcional | PASS |

Durante la ejecución se presentó una ThrottlingException al intentar
utilizar Bedrock directamente desde la cuenta del estudiante.

La aplicación activó el mecanismo de fallback mediante el rol
compartido temporal y consiguió generar la respuesta correctamente.

Este comportamiento permitió verificar la recuperación ante una
restricción externa de disponibilidad.

#### 2. Control de acceso y autenticación

Se verificaron los mecanismos de autenticación y autorización
mediante pruebas positivas, negativas y consultas de configuración.

| Escenario | Resultado observado | Estado |
|---|---|---|
| Acceso anónimo mediante CloudFront | Formulario de autenticación visible | PASS |
| Acceso al chat sin iniciar sesión | Dashboard no disponible | PASS |
| Autenticación con credenciales válidas | Acceso exitoso al chat | PASS |
| Cambio de contraseña temporal | Cambio obligatorio exitoso | PASS |
| Autenticación con credenciales inválidas | Incorrect username or password. | PASS |
| Solicitud POST sin token | HTTP 401 Unauthorized | PASS |
| Solicitud autenticada mediante E2E | Respuesta exitosa del modelo | PASS |
| Acceso anónimo directo a index.html en S3 | HTTP 403 Forbidden | PASS |
| Restricción de autorregistro | AllowAdminCreateUserOnly = true | PASS |
| Cierre de sesión | Retorno al formulario de autenticación | PASS con observaciones |

La interfaz de autenticación distribuida mediante CloudFront es
públicamente accesible. Sin embargo, el acceso al chat requiere
autenticación mediante Amazon Cognito.

La API utiliza un autorizador de Cognito para validar las solicitudes
POST. Una solicitud sin token fue rechazada con HTTP 401 y no se
observaron nuevas ejecuciones Lambda en los registros consultados.

El registro autónomo de usuarios se encuentra deshabilitado.
La configuración efectiva del User Pool fue verificada mediante:

```bash
aws cognito-idp describe-user-pool \
  --user-pool-id "$(terraform output -raw user_pool_id)" \
  --query 'UserPool.AdminCreateUserConfig.AllowAdminCreateUserOnly' \
  --output json
```

Resultado:

```text
true
```

Los usuarios deben ser creados mediante mecanismos administrativos
autorizados.

Durante la prueba con credenciales inválidas se presentó un mensaje
genérico de autenticación, sin revelar explícitamente si el correo
se encontraba registrado.

Durante el cierre de sesión se observó el retorno al formulario de
autenticación. El campo de contraseña permaneció diligenciado y
enmascarado, posiblemente debido al autocompletado del navegador.

No se confirmó un defecto de seguridad asociado a este comportamiento.

Limitaciones:

- No se ejecutaron pruebas con tokens expirados o manipulados.
- No se verificó directamente la revocación de tokens después del logout.
- No se ejecutó una solicitud directa de autorregistro contra Cognito.
- La persistencia del cierre de sesión después de recargar la página
  quedó pendiente de confirmación.
- El mensaje genérico de autenticación no demuestra por sí solo
  protección completa contra enumeración de usuarios.

#### 3. Relación entre arquitectura y estado de Terraform

Se ejecutó:

```bash
terraform state list
```

Se identificaron 44 entradas en el estado:

- 36 recursos administrados por Terraform.
- 8 fuentes de datos.

| Servicio | Recursos administrados | Responsabilidad |
|---|---:|---|
| API Gateway | 17 | Recepción, autorización e integración de solicitudes |
| S3 | 8 | Almacenamiento y configuración del frontend |
| Cognito | 3 | Autenticación y gestión de usuarios |
| IAM | 3 | Permisos y relaciones de confianza |
| Lambda | 2 | Procesamiento de solicitudes y permiso de invocación |
| CloudFront | 2 | Distribución del frontend y acceso al origen |
| CloudWatch | 1 | Almacenamiento de registros |
| Total | 36 | |

El inventario coincide cuantitativamente con los recursos
identificados durante el plan y el despliegue de la práctica.

La última línea del despliegue fue:

```text
Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
```

Las ocho fuentes de datos corresponden a consultas de información,
generación de documentos de políticas y preparación del paquete
de despliegue de Lambda.

Estas fuentes de datos no representan recursos adicionales
aprovisionados.

Amazon Bedrock no aparece como recurso independiente en el estado,
debido a que se consume como servicio administrado mediante API.

El bucket S3 utilizado para almacenar el estado remoto de Terraform
fue creado mediante un script independiente, por lo que no forma
parte de los 36 recursos administrados por esta configuración.

En total se aprovisionaron 37 recursos de infraestructura,
considerando los 36 administrados y el bucket de estado remoto.

El flujo lógico de la arquitectura es:

- El navegador obtiene el frontend mediante CloudFront.
- CloudFront accede a los archivos privados almacenados en S3.
- Cognito autentica al usuario.
- El frontend envía la solicitud y el token a API Gateway.
- API Gateway valida la autorización e invoca Lambda.
- Lambda procesa la solicitud y consume Amazon Bedrock.
- IAM proporciona los permisos requeridos.
- CloudWatch almacena los registros de ejecución.

La consulta del estado confirma el inventario registrado, pero no
garantiza por sí sola el funcionamiento efectivo de cada recurso.

#### 4. Estimación mensual del coste de inferencia

Se utilizó el escenario de referencia propuesto en el ejercicio:

- 100 usuarios.
- 10 preguntas diarias por usuario.
- 20 días de actividad mensual.

Solicitudes mensuales:

100 × 10 × 20 = 20 000 solicitudes.

La estimación utiliza los tokens observados en la prueba E2E.

| Indicador | Por solicitud | Proyección mensual |
|---|---:|---:|
| Tokens de entrada | 31 | 620 000 |
| Tokens de salida | 94 | 1 880 000 |
| Tokens totales | 125 | 2 500 000 |

Tarifas de referencia de Amazon Nova Lite:

| Tipo de token | USD por millón de tokens |
|---|---:|
| Entrada | 0.06 |
| Salida | 0.24 |

Fuente de referencia:

https://aws.amazon.com/bedrock/pricing/

Fórmula:

Coste mensual = solicitudes ×
(tokens de entrada × precio por token de entrada +
tokens de salida × precio por token de salida).

Resultados:

- Entrada: 620 000 / 1 000 000 × 0.06 = USD 0.0372.
- Salida: 1 880 000 / 1 000 000 × 0.24 = USD 0.4512.
- Coste mensual de inferencia: USD 0.4884.
- Coste por solicitud: USD 0.00002442.

Los tokens de salida representan aproximadamente el 92.38 %
del coste estimado de inferencia.

El historial de conversación puede incrementar progresivamente
los tokens de entrada, por lo que el coste real dependerá de
la longitud y cantidad de interacciones.

La tarifa utilizada es un valor de referencia y no una
cotización contractual del perfil de inferencia.

#### 5. Estimación mensual de costes de infraestructura

Para AWS Lambda se utilizaron los siguientes valores:

- Invocaciones mensuales: 20 000.
- Memoria asignada: 128 MB, equivalente a 0.125 GB.
- Duración facturada observada: 6.104 segundos.
- Consumo mensual estimado: 15 260 GB-segundo.
- Tarifa de referencia x86: USD 0.0000166667 por GB-segundo.
- Tarifa por solicitudes: USD 0.20 por millón.

Cálculo:

20 000 × 6.104 × 0.125 = 15 260 GB-segundo.

Coste de procesamiento: USD 0.25433.

Coste de solicitudes: USD 0.004.

Coste mensual estimado de Lambda: USD 0.25833.

Adicionalmente, se verificó el nivel efectivo del User Pool:

```bash
aws cognito-idp describe-user-pool \
  --user-pool-id "$(terraform output -raw user_pool_id)" \
  --query 'UserPool.UserPoolTier' \
  --output text
```

Resultado:

```text
ESSENTIALS
```

Se consolidó la siguiente estimación antes de aplicar descuentos
o beneficios de la capa gratuita:

| Servicio | Base de cálculo | USD/mes |
|---|---|---:|
| Bedrock | 2.5 millones de tokens | 0.4884 |
| Lambda | 20 000 invocaciones y 15 260 GB-segundo | 0.2583 |
| API Gateway REST | 20 000 solicitudes | 0.0700 |
| S3 almacenamiento | 0.01 GB | 0.0002 |
| S3 GET | 8 000 solicitudes | 0.0032 |
| S3 PUT | 100 solicitudes | 0.0005 |
| CloudFront tráfico | 1 GB | 0.0850 |
| CloudFront HTTPS | 8 000 solicitudes | 0.0080 |
| Cognito Essentials | 100 MAU, valoración bruta | 1.5000 |
| CloudWatch ingestión | 0.04 GB | 0.0200 |
| CloudWatch almacenamiento | Retención de 7 días | 0.0003 |
| IAM | Sin cargo directo | 0.0000 |
| Total aproximado | Antes de beneficios | 2.4339 |

El coste mensual bruto estimado es de aproximadamente USD 2.43.

Si se aplicaran únicamente los beneficios disponibles de Lambda
y Cognito, el escenario ilustrativo se reduciría aproximadamente
a USD 0.68 mensuales.

No se verificó la disponibilidad efectiva de estos beneficios
en la cuenta del estudiante.

Fuentes de referencia:

- https://aws.amazon.com/bedrock/pricing/
- https://aws.amazon.com/lambda/pricing/
- https://aws.amazon.com/api-gateway/pricing/
- https://aws.amazon.com/s3/pricing/
- https://aws.amazon.com/cloudfront/pricing/
- https://aws.amazon.com/cognito/pricing/
- https://aws.amazon.com/cloudwatch/pricing/

Limitaciones de la estimación:

- Se utilizó una única muestra real de inferencia.
- Los volúmenes de almacenamiento, tráfico y solicitudes S3
  y CloudFront son supuestos de planificación.
- Se estimaron aproximadamente 2 KB de registros por invocación.
- Algunas tarifas son valores de referencia sujetos a región,
  modalidad de servicio y actualización.
- La duración facturada incluye el comportamiento observado
  durante una ejecución con inicialización y fallback.
- No se cuantificaron separadamente las solicitudes OPTIONS,
  la transferencia de salida de API Gateway ni todos los
  costes asociados al bucket de estado remoto.
- El consumo de Bedrock mediante el rol compartido puede
  atribuirse a una cuenta diferente.
- La estimación no representa una factura real de AWS.

#### Observaciones complementarias

Se observó persistencia de la sesión autenticada después de cerrar el navegador y detener Codespaces, incluso al día siguiente. No se verificó la duración máxima ni la renovación de tokens. Esto no demuestra persistencia del cierre de sesión, cuya prueba complementaria quedó pendiente. Se observaron asteriscos de Markdown literales en respuestas del chat.

Little's Law: con 1 000 solicitudes en ocho horas y duración de 5.75899 s, la concurrencia media estimada es 0.20. No se midió capacidad máxima ni se ejecutaron pruebas de carga.

### Implementación

**Estado:** Completado.

**Fecha de ejecución:** 6 de diciembre de 2026.

**Resultado:** Cambio de modelo, redespliegue, evaluación comparativa y rollback exitosos.

#### 1. Cambio y razón

Para este nivel se seleccionó el cambio del modelo de lenguaje utilizado por la aplicación SimpleChat, pasando de Amazon Nova Lite a Amazon Nova Micro.

Configuración original:

```hcl
model_id = "us.amazon.nova-lite-v1:0"
```

Configuración modificada:

```hcl
# model_id = "us.amazon.nova-lite-v1:0"
model_id = "us.amazon.nova-micro-v1:0"
```

El cambio se realizó exclusivamente en el archivo:

`simplechat/terraform/terraform.tfvars`

Se seleccionó esta alternativa por las siguientes razones:

- Evaluar el comportamiento de dos modelos compatibles con Amazon Bedrock.
- Comparar la calidad de las respuestas utilizando la misma entrada.
- Analizar el consumo de tokens y los costes estimados de inferencia.
- Evaluar las diferencias observadas en los tiempos de ejecución.
- Comprobar el impacto de un cambio de configuración mediante Infrastructure as Code (IaC).
- Verificar el funcionamiento del mecanismo de fallback con otro modelo.
- Practicar un despliegue controlado y su posterior reversión.
- Evitar modificaciones innecesarias en el código fuente y otros componentes de infraestructura.

Nova Micro estaba contemplado como una alternativa en la configuración proporcionada por el curso.

No se modificaron los parámetros de inferencia, el código de Lambda, la interfaz, la arquitectura ni los mecanismos de autenticación.

#### 2. Plan, aplicación y reversión

Se validó Terraform y se guardó y revisó el plan antes de cada apply. El único recurso modificado fue `aws_lambda_function.chat`, mediante actualización in-place de MODEL_ID; no se reemplazaron el bucket ni la distribución.

##### EVI-I01 — Plan completo del cambio de modelo

```text
Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"

─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

Saved the plan to: day7.tfplan

To perform exactly these actions, run the following command to apply:
    terraform apply "day7.tfplan"
```

El apply confirmó `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` Se verificó el modelo efectivo en AWS. Después de la prueba se restauró manualmente terraform.tfvars a Nova Lite y se repitió el flujo.

##### EVI-I05 — Plan completo de rollback

```text
Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"

─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

Saved the plan to: day7.tfplan

To perform exactly these actions, run the following command to apply:
    terraform apply "day7.tfplan"
```

El apply de rollback confirmó `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` Se verificó Nova Lite, se repitió la pregunta y el plan final indicó No changes. Git status confirmó el estado limpio; no se hizo una comprobación independiente de git diff al cierre técnico.

#### 3. Comparación de la misma pregunta

> Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

La respuesta original Nova Lite consta en los logs de la práctica. Las siguientes respuestas se registraron en las pruebas posteriores.

##### EVI-I03 — Respuesta después del cambio a Nova Micro

Modelo:

```text
us.amazon.nova-micro-v1:0
```

Fecha y hora de ejecución:

```text
2026-12-06 19:19:42.103 UTC
```

Respuesta obtenida:

> La inteligencia artificial (IA) es el campo de la informática que busca crear sistemas que ejecuten tareas que requieren inteligencia humana. El machine learning (ML) es una rama de la IA que se enfoca en el desarrollo de algoritmos que permiten a los sistemas aprender y mejorar sus rendimientos en tareas específicas sin ser programados explícitamente. En resumen, la IA es el conjunto amplio, y el ML es una técnica específica para lograrla.

La respuesta fue verificada visualmente en la interfaz de SimpleChat.

No se observaron mensajes de error en la captura compartida.

Resultado funcional: PASS con observaciones.

La captura permitió verificar la generación de la respuesta, pero no la operabilidad completa de todos los controles de la interfaz después de la generación.

##### EVI-I07 — Validación funcional posterior al rollback

Se realizó una prueba de regresión End-to-End utilizando la misma pregunta original.

Pregunta:

> Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

Respuesta obtenida:

> La inteligencia artificial (IA) es la capacidad de los sistemas informáticos para imitar el comportamiento humano y resolver problemas de manera inteligente. La IA incluye el aprendizaje automático (machine learning), que es una técnica que permite a los sistemas aprender de los datos y mejorar su rendimiento sin necesidad de programación específica. En resumen, la IA es un campo amplio que abarca varias tecnologías, mientras que el aprendizaje automático es una de ellas.

La respuesta fue verificada visualmente en la interfaz de SimpleChat.

| Criterio de aceptación | Resultado |
|---|---|
| Acceso a la aplicación | PASS |
| Envío de la pregunta original | PASS |
| Generación de respuesta | PASS |
| Ausencia de errores visibles | PASS |
| Respuesta en español | PASS |
| Exactitud conceptual | PASS |
| Diferenciación entre IA y ML | PASS |
| Máximo de 100 palabras | PASS |

Resultado: PASS con observaciones.

La respuesta fue satisfactoria para el caso evaluado.

No se verificaron nuevamente todos los controles de autenticación, navegación ni seguridad de la aplicación.

##### Comparación consolidada de las tres ejecuciones

| Indicador | Nova Lite inicial | Nova Micro | Nova Lite restaurado |
|---|---:|---:|---:|
| Fecha UTC | 2026-12-06 | 2026-12-06 | 2026-12-06 |
| Hora UTC | 17:47 | 19:19 | 19:39 |
| Tokens de entrada | 31 | 31 | 31 |
| Tokens de salida | 94 | 90 | 85 |
| Tokens totales | 125 | 121 | 116 |
| Duration (ms) | 5758.99 | 5454.29 | 5388.66 |
| Billed Duration (ms) | 6104 | 5741 | 5716 |
| Init Duration (ms) | 344.59 | 286.05 | 326.40 |
| Memory Size (MB) | 128 | 128 | 128 |
| Max Memory Used (MB) | 92 | 92 | 92 |
| Utilización de memoria | 71.88% | 71.88% | 71.88% |
| temperature | 0.7 | 0.7 | 0.7 |
| topP | 0.9 | 0.9 | 0.9 |
| maxTokens | 512 | 512 | 512 |
| Cold Start | Sí | Sí | Sí |
| ThrottlingException | Sí | Sí | Sí |
| Fallback exitoso | Sí | Sí | Sí |
| Cache Read Tokens | 0 | 0 | 0 |
| Cache Write Tokens | 0 | 0 | 0 |
| stopReason | end_turn | end_turn | end_turn |
| Resultado funcional | PASS | PASS | PASS |

Las tres respuestas fueron pertinentes, en español y dentro del límite solicitado. Se observó fallback exitoso en las tres. Micro consumió 3.20% menos tokens totales y registró 5.29% menos REPORT Duration que Lite inicial. Lite restaurado también varió, por lo que no se puede atribuir la diferencia exclusivamente al modelo. No se repitió una regresión completa de autenticación y navegación.

#### 4. Costes y decisión

| Ejecución | Tokens totales | Coste estimado por solicitud (USD) | Proyección mensual (USD) |
|---|---:|---:|---:|
| Nova Lite inicial | 125 | 0.000024420 | 0.4884 |
| Nova Micro | 121 | 0.000013685 | 0.2737 |
| Nova Lite restaurado | 116 | 0.000022260 | 0.4452 |

Tarifas de referencia por millón de tokens (USD): Lite entrada 0.06, salida 0.24; Micro entrada 0.035, salida 0.14. Se mantienen los supuestos de 20 000 solicitudes mensuales del nivel Básico.

| Servicio | Nova Lite (USD/mes) | Nova Micro (USD/mes) |
|---|---:|---:|
| Amazon Bedrock | 0.48840 | 0.27370 |
| AWS Lambda | 0.25833 | 0.24321 |
| API Gateway | 0.07000 | 0.07000 |
| Amazon S3 | 0.00393 | 0.00393 |
| CloudFront | 0.09300 | 0.09300 |
| Amazon Cognito | 1.50000 | 1.50000 |
| CloudWatch | 0.02030 | 0.02030 |
| IAM | 0.00000 | 0.00000 |
| Total bruto aproximado | 2.43396 | 2.20414 |

Los valores corresponden a una proyección bruta hipotética antes de aplicar descuentos y beneficios de la capa gratuita.

El ahorro estimado de inferencia fue 43.96%, frente a aproximadamente 9.44% del coste operativo total. Son extrapolaciones de muestras individuales, antes de beneficios, no cargos reales. No se verificó la arquitectura efectiva x86 ni la vigencia independiente de las tarifas. El historial, los cold starts y el fallback pueden alterar los costes.

Resultado: cambio y rollback completados; Nova Lite restaurado para Avanzado 1. Se confirmaron 23 controles de QA, todos aprobados (3 con observaciones); no se trata de una tasa de pruebas funcionales independientes.

### Avanzado 1 — Cambio del proveedor del LLM

#### 1. Proveedor y modelo

Se sustituyó Amazon Bedrock (`us.amazon.nova-lite-v1:0`) por Google Gemini (`gemini-3.5-flash-lite`), utilizando la API REST `generateContent`.

Antes de modificar la aplicación, se realizó una solicitud independiente mediante `curl` para comprobar la disponibilidad del modelo, la autenticación y la estructura de la respuesta.

La solicitud fue exitosa, con los siguientes resultados:

- Tokens de entrada: 12.
- Tokens de salida: 78.
- Tokens totales: 90.
- Motivo de finalización: `STOP`.

#### 2. Autenticación y formato de solicitudes/respuestas

Se modificó `simplechat/lambda/index.py` para consumir la API de Gemini mediante HTTPS, utilizando `urllib.request`, sin incorporar dependencias externas adicionales.

La autenticación se realizó mediante el encabezado `x-goog-api-key`.

Se adaptaron las estructuras de comunicación entre proveedores:

| Amazon Bedrock | Google Gemini |
|---|---|
| `invoke_model` | `generateContent` |
| `messages` | `contents` |
| `content` | `parts` |
| `assistant` | `model` |
| `inferenceConfig` | `generationConfig` |
| `maxTokens` | `maxOutputTokens` |
| `output.message.content` | `candidates[0].content.parts` |
| `usage` | `usageMetadata` |
| `stopReason` | `finishReason` |

Se conservaron los parámetros de inferencia para facilitar la comparación:

- Maximum output tokens: 512.
- Temperature: 0.7.
- Top P: 0.9.
- Stop sequences: lista vacía.

Se configuró un timeout HTTP de 20 segundos, considerando los límites de API Gateway (29 segundos) y Lambda (30 segundos).

Se mantuvo el contrato original con el frontend, incluyendo `success`, `response` y `conversationHistory`. La transformación del rol `assistant` a `model` se realizó exclusivamente durante la construcción de la solicitud a Gemini.

#### 3. Gestión segura de la API Key

La API Key se proporcionó inicialmente mediante la variable de entorno `GEMINI_API_KEY` y posteriormente se almacenó en AWS Secrets Manager mediante:

```bash
aws secretsmanager create-secret \
  --name simplechat/gemini-api-key \
  --secret-string "$GEMINI_API_KEY" \
  --region us-east-1
```

En `simplechat/terraform/lambda.tf` se incorporaron los siguientes cambios:

- Consulta de los metadatos del secreto mediante `data "aws_secretsmanager_secret"`.
- Creación de una política IAM con el permiso `secretsmanager:GetSecretValue`, limitado al ARN del secreto.
- Incorporación de la variable de entorno `GEMINI_SECRET_ARN` en Lambda.
- Eliminación de los permisos de Bedrock y del rol compartido que dejaron de ser necesarios.
- Actualización de `MODEL_ID` a `gemini-3.5-flash-lite`.

La función Lambda recupera el valor mediante `boto3` y lo conserva en memoria para reutilizarlo durante las invocaciones posteriores del mismo entorno de ejecución.

El valor de la API Key no se incorporó al código fuente, al frontend, a Git ni a la configuración de Terraform.

Adicionalmente, se modificaron los registros de la aplicación para evitar imprimir el contenido completo de las solicitudes y respuestas, conservando las métricas necesarias para su monitoreo.

#### 4. Fallos observados, causas y correcciones

Durante la prueba independiente de la API de Gemini y las pruebas
funcionales posteriores al despliegue, no se observaron errores de
autenticación, conectividad, formato de solicitudes o respuestas,
límites de cuota ni timeout.

Como medidas preventivas:

- Se incorporó el manejo de excepciones HTTP y de conexión mediante
  `urllib.error.HTTPError` y `urllib.error.URLError`.
- Se incorporó el registro de errores en CloudWatch para facilitar
  su diagnóstico.
- Se configuró un timeout HTTP de 20 segundos, considerando los
  límites de ejecución de Lambda (30 segundos) y API Gateway
  (29 segundos).

No se realizaron pruebas de inyección deliberada de fallos, por lo
que el comportamiento ante estos escenarios queda pendiente de
validación.

#### 5. Resultados y evidencias

**Validación y despliegue de infraestructura**

Se ejecutaron las validaciones de sintaxis de Python, formato y configuración de Terraform, y la revisión del plan antes del despliegue.

```text
Python syntax validation: PASS
Backend static validation: PASS
Success! The configuration is valid.
```

El plan presentó únicamente los cambios esperados:

```text
Plan: 1 to add, 1 to change, 1 to destroy.
```

Se guardó el plan fuera del repositorio y se utilizó para ejecutar el despliegue controlado.

```text
Apply complete! Resources: 1 added, 1 changed, 1 destroyed.

model_id = "gemini-3.5-flash-lite"
```

**Pruebas funcionales**

Se utilizaron los mismos prompts del baseline de Nova Lite:

1. Explica qué es la generación aumentada por recuperación (RAG) en tres puntos.
2. Con base en tu explicación anterior, dame un ejemplo práctico de su aplicación en el aseguramiento de la calidad de software (QA).

Ambas interacciones fueron exitosas. Gemini respondió en español, explicó los conceptos principales de RAG y presentó un ejemplo práctico de generación de casos de prueba utilizando documentación de Jira, Confluence y Git.

Se observó coherencia con el contexto conversacional anterior y se conservó el funcionamiento del frontend sin modificaciones.

**Evidencias de CloudWatch**

Primera interacción — Cold start:

```text
Using model: gemini-3.5-flash-lite
Calling Gemini generateContent API
Gemini API key retrieved successfully
Gemini token usage: {"inputTokens": 18, "outputTokens": 199, "totalTokens": 217}
Gemini finish reason: STOP

Duration: 11655.04 ms
Billed Duration: 12043 ms
Memory Size: 128 MB
Max Memory Used: 91 MB
Init Duration: 387.21 ms
```

Segunda interacción — Warm start:

```text
Using model: gemini-3.5-flash-lite
Calling Gemini generateContent API
Gemini token usage: {"inputTokens": 245, "outputTokens": 403, "totalTokens": 648}
Gemini finish reason: STOP

Duration: 10199.48 ms
Billed Duration: 10200 ms
Memory Size: 128 MB
Max Memory Used: 92 MB
```

Ambas solicitudes utilizaron el mismo entorno de ejecución de Lambda. La recuperación del secreto se registró únicamente durante la primera interacción, lo que respalda la reutilización de la API Key almacenada en memoria.

**Comparación de proveedores**

| Métrica | Nova Lite | Gemini Flash Lite |
|---|---:|---:|
| Tokens de entrada — Prompt 1 | 18 | 18 |
| Tokens de salida — Prompt 1 | 342 | 199 |
| Tokens totales — Prompt 1 | 360 | 217 |
| Tokens de entrada — Prompt 2 | 390 | 245 |
| Tokens de salida — Prompt 2 | 310 | 403 |
| Tokens totales — Prompt 2 | 700 | 648 |
| Total tokens de entrada | 408 | 263 |
| Total tokens de salida | 652 | 602 |
| Total tokens consumidos | 1060 | 865 |
| Duration — Prompt 1 (ms) | 7851.06 | 11655.04 |
| Duration — Prompt 2 (ms) | 2371.44 | 10199.48 |
| Duration acumulada (ms) | 10222.50 | 21854.52 |
| Billed Duration acumulada (ms) | 10599 | 22243 |
| Init Duration (ms) | 375.31 | 387.21 |
| Memoria máxima utilizada (MB) | 92 | 92 |
| Interacciones exitosas | 2/2 | 2/2 |
| Motivo de finalización | `end_turn` | `STOP` |

Gemini reportó un 18.40 % menos de tokens totales, mientras que su tiempo acumulado de ejecución en Lambda fue un 113.79 % superior al de Nova Lite.

Ambos proveedores cumplieron los criterios funcionales establecidos. Gemini presentó una primera respuesta más concisa y un ejemplo de QA más desarrollado en la segunda interacción.

Se identificaron observaciones comunes relacionadas con el renderizado de Markdown y afirmaciones excesivamente categóricas sobre la capacidad de RAG para eliminar alucinaciones.

**Limitaciones del experimento**

- Se realizaron únicamente dos interacciones por proveedor.
- Los proveedores utilizan diferentes tokenizadores.
- Las métricas corresponden a la ejecución de Lambda y no a la latencia end-to-end.
- No se calcularon costos monetarios efectivos.
- No se realizaron pruebas de carga ni inyección deliberada de fallos.
- La coherencia de las respuestas y el incremento de tokens de entrada respaldan la conservación del contexto, aunque no se inspeccionó directamente el payload enviado durante las pruebas.

Los resultados corresponden a las condiciones observadas durante el experimento y no constituyen un benchmark generalizable.

#### 6. Restauración para Avanzado 2

Antes de restaurar la implementación original, se generó un respaldo
temporal de los cambios realizados en `index.py` y `lambda.tf`
mediante `git diff`, almacenado fuera del repositorio.

Se restauraron los siguientes archivos:

- `simplechat/lambda/index.py`.
- `simplechat/terraform/lambda.tf`.
- `simplechat/terraform/terraform.tfvars` (manualmente, por no estar
  bajo seguimiento de Git).

Se recuperó la configuración original del modelo:

```hcl
model_id = "us.amazon.nova-lite-v1:0"
```

La validación de Terraform fue exitosa:

```text
Success! The configuration is valid.
```

El plan de restauración contempló exclusivamente:

- Creación de la política IAM de Bedrock.
- Actualización del código y las variables de entorno de Lambda.
- Eliminación de la política IAM de acceso al secreto de Gemini.

```text
Plan: 1 to add, 1 to change, 1 to destroy.
```

Se guardó el plan y se aplicó de manera controlada:

```text
Apply complete! Resources: 1 added, 1 changed, 1 destroyed.

model_id = "us.amazon.nova-lite-v1:0"
```

**Validación funcional posterior a la restauración**

Se ejecutaron nuevamente los dos prompts utilizados durante el
baseline y la integración de Gemini.

Ambas interacciones fueron exitosas, conservando el funcionamiento
del frontend y el contexto conversacional.

Los registros de CloudWatch confirmaron la restauración del modelo:

```text
Initialized Bedrock client in region: us-east-1
Using model: us.amazon.nova-lite-v1:0
```

Se verificó la invocación de `invoke_model`, el funcionamiento del
mecanismo de fallback al rol compartido y la finalización natural
de ambas respuestas (`end_turn`).

No se identificaron regresiones funcionales en los escenarios
ejecutados.

**Resultado final de Terraform plan**

```text
No changes. Your infrastructure matches the configuration.
```

La infraestructura quedó restaurada y validada, recuperando las
condiciones iniciales necesarias para desarrollar Avanzado 2.

El secreto `simplechat/gemini-api-key` permanece temporalmente
en AWS Secrets Manager y será eliminado durante la limpieza final,
dado que fue creado fuera de Terraform.

### Avanzado 2

<!-- Censura los ID de cuenta y correos. Usa el comando de STEP 3 para los planes. -->

#### Avanzado 2-1 — Blue/Green y reversión manual

- Fecha de ejecución: 7 de diciembre de 2026.
- Región: `us-east-1`.
- Función Lambda: `simplechat-chat`.
- Estrategia: Blue/Green mediante versiones inmutables,
  alias Lambda y despliegue canario.
- Estado de ejecución: completado.
- Resultado de aceptación del canario: NO-GO.

##### 1. Condiciones iniciales y configuración de versiones

Antes de iniciar Avanzado 2-1 se verificó que la infraestructura
había sido restaurada correctamente después de Avanzado 1.

Las condiciones iniciales fueron:

- Modelo activo: `us.amazon.nova-lite-v1:0`.
- Aplicación operativa.
- Autenticación mediante Cognito funcional.
- Contexto conversacional conservado.
- Código original de Bedrock restaurado.
- Ausencia de Configuration Drift.

```text
No changes. Your infrastructure matches the configuration.
```

Para implementar la estrategia Blue/Green se modificaron los
siguientes archivos:

| Archivo | Modificación |
|---|---|
| `lambda.tf` | Habilitación de `publish = true`. |
| `lambda_alias.tf` | Creación del alias `live` y configuración dinámica del tráfico canario. |
| `variables.tf` | Incorporación de `stable_version` y `canary_weight`. |
| `outputs.tf` | Incorporación de `chat_lambda_latest_version`. |
| `api_gateway.tf` | Integración con el alias `live` y ajuste del permiso de invocación. |
| `terraform.tfvars` | Configuración del modelo, versión estable y peso del canario durante las diferentes etapas. |

Se incorporó una precondición para impedir que el tráfico
canario se configure sobre la misma versión utilizada como
versión estable.

La arquitectura resultante permite que API Gateway invoque
el alias `live`, en lugar de depender directamente de la
última versión de la función Lambda.

```text
Usuario
   |
CloudFront / SimpleChat
   |
API Gateway
   |
Alias Lambda: live
   |
   +-- Blue: versión estable
   |
   +-- Green: versión candidata
```

**Validación estática**

```text
Success! The configuration is valid.
```

No se identificaron problemas mediante `git diff --check`.

**Incidencia durante la preparación**

Durante el primer intento de generar el plan se presentó
un error relacionado con la disponibilidad de credenciales
de AWS después de la interrupción de GitHub Codespaces.

Se restableció el acceso a AWS y se generó nuevamente el plan.

No se determinó de manera concluyente si la causa específica
fue la expiración de la sesión SSO o la pérdida de la variable
de entorno `AWS_PROFILE`.

No fue necesario modificar la infraestructura para resolver
esta incidencia.

**Plan de creación de versiones y alias**

```text
Plan: 3 to add, 3 to change, 2 to destroy.
```

Los cambios correspondieron a:

- Creación del alias Lambda `live`.
- Habilitación de la publicación de versiones de Lambda.
- Actualización de la integración de API Gateway.
- Actualización del stage de API Gateway.
- Reemplazo del deployment de API Gateway.
- Reemplazo del permiso de invocación de Lambda para
  incorporar el alias.

Los reemplazos fueron revisados antes de aplicar el plan
y correspondían a los cambios esperados por el enunciado.

```text
Apply complete! Resources: 3 added, 3 changed, 2 destroyed.

chat_lambda_latest_version = "1"
model_id = "us.amazon.nova-lite-v1:0"
```

**Configuración inicial de Blue**

```json
{
    "Name": "live",
    "FunctionVersion": "1",
    "RoutingConfig": null
}
```

La versión 1 quedó publicada como una versión inmutable,
con el 100 % del tráfico dirigido a Nova Lite.

**Smoke Test inicial de Blue**

Se utilizaron los siguientes prompts, manteniendo la
metodología aplicada durante los niveles anteriores:

1. Explica qué es la generación aumentada por recuperación
   (RAG) en tres puntos.
2. Con base en tu explicación anterior, dame un ejemplo
   práctico de su aplicación en el aseguramiento de la
   calidad de software (QA).

| Criterio | Resultado |
|---|---|
| Acceso mediante CloudFront | PASS |
| Sesión autenticada de Cognito | PASS |
| Generación de la primera respuesta | PASS |
| Conservación del contexto conversacional | PASS |
| Ausencia de errores visibles | PASS |

Se utilizó una sesión de Cognito que permanecía vigente.

Los registros de CloudWatch confirmaron la ejecución
de la versión 1 con Nova Lite.

| Métrica | Prompt 1 | Prompt 2 |
|---|---:|---:|
| Versión Lambda | 1 | 1 |
| Tokens de entrada | 18 | 406 |
| Tokens de salida | 358 | 378 |
| Tokens totales | 376 | 784 |
| REPORT Duration (ms) | 5992.78 | 2993.75 |
| Billed Duration (ms) | 6348 | 2994 |
| Init Duration (ms) | 354.71 | N/A |
| Memoria utilizada (MB) | 92 | 92 |
| Tipo de ejecución | Cold | Warm |
| stopReason | end_turn | end_turn |

Se verificó el funcionamiento del mecanismo de fallback
al rol compartido de Bedrock durante la primera invocación.

El contexto conversacional fue confirmado mediante el
payload de la segunda solicitud, que contenía los mensajes
anteriores del usuario y del asistente.

##### 2. Criterios de aceptación definidos antes de Green

Antes de desplegar Green se establecieron criterios de
aceptación funcionales y de rendimiento.

El objetivo fue evitar que la decisión de promoción
dependiera únicamente de la disponibilidad técnica de
la nueva versión.

| ID | Criterio | Condición de aceptación |
|---|---|---|
| CA01 | Errores funcionales | Cero errores funcionales observados. |
| CA02 | Latencia | Promedio de Green menor o igual al doble del promedio de Blue. |
| CA03 | Integridad de las respuestas | 100 % de respuestas completas. |
| CA04 | Pertinencia | 100 % de respuestas pertinentes al prompt utilizado. |
| CA05 | Tamaño mínimo de muestra | Al menos tres invocaciones por versión. |
| CA06 | Enrutamiento | Evidencia de invocaciones a ambas versiones. |
| CA07 | Configuración del modelo | Correspondencia entre versión Lambda y modelo esperado. |

Para evaluar la latencia se definió:

```text
Promedio REPORT Duration Green
    <= 2 * Promedio REPORT Duration Blue
```

Se utilizó `REPORT Duration`, sin adicionar el valor
independiente de `Init Duration`.

Las invocaciones de Blue y Green se realizaron con el
mismo prompt y sin historial conversacional.

**Reglas de decisión**

| Decisión | Condición |
|---|---|
| GO | Cumplimiento de todos los criterios obligatorios. |
| NO-GO | Incumplimiento de uno o más criterios obligatorios. |
| RETEST | Cantidad insuficiente de muestras para evaluar el canario. |
| HOLD | Incidencia externa que impida realizar una evaluación objetiva. |

Se estableció que, si Green recibía menos de tres
invocaciones, se repetiría un lote de 30 solicitudes.

Se conservó la distribución de tráfico propuesta por
el enunciado:

- Blue: 90 %.
- Green: 10 %.

La distribución observada puede variar debido al carácter
probabilístico del enrutamiento ponderado de Lambda.

No se exigió obtener exactamente 27 solicitudes para Blue
y 3 para Green en cada lote.

El mecanismo de fallback al rol compartido de Bedrock
no se clasificó como un error funcional cuando la
solicitud finalizó exitosamente. Sin embargo, se
consideró un factor que puede afectar la latencia.

##### 3. Cambio Green y despliegue del canario

El cambio seleccionado para Green fue la sustitución
de Nova Lite por Nova Micro.

El objetivo fue evaluar el comportamiento de un modelo
alternativo sin modificar la interfaz ni el contrato
funcional de SimpleChat.

| Configuración | Blue | Green |
|---|---|---|
| Versión Lambda | 1 | 2 |
| Modelo | Nova Lite | Nova Micro |
| maxTokens | 512 | 512 |
| temperature | 0.7 | 0.7 |
| topP | 0.9 | 0.9 |
| Tráfico configurado | 90 % | 10 % |

Se modificó `terraform.tfvars`:

```hcl
model_id       = "us.amazon.nova-micro-v1:0"
stable_version = "1"
canary_weight  = 0.1
```

La versión estable permaneció fijada en la versión 1.

La modificación del modelo generó una nueva versión
publicada de Lambda, sin alterar la configuración
inmutable de Blue.

**Plan del canario**

```text
Plan: 0 to add, 2 to change, 0 to destroy.
```

Los cambios correspondieron exclusivamente a:

- Actualización de la función Lambda para publicar
  una versión con Nova Micro.
- Actualización del alias `live` para incorporar
  el tráfico ponderado hacia Green.

El plan fue guardado y revisado antes de aplicarlo.

**Configuración del alias posterior al despliegue**

```json
{
    "Name": "live",
    "FunctionVersion": "1",
    "RoutingConfig": {
        "AdditionalVersionWeights": {
            "2": 0.1
        }
    }
}
```

También se verificó la configuración de las dos
versiones publicadas mediante AWS CLI.

```json
{
    "Version": "1",
    "Model": "us.amazon.nova-lite-v1:0"
}
```

```json
{
    "Version": "2",
    "Model": "us.amazon.nova-micro-v1:0"
}
```

Se confirmó que la versión 1 conservaba Nova Lite
y que la versión 2 utilizaba Nova Micro.

##### 4. Evaluación del canario

**Metodología**

Se realizaron invocaciones directas al alias `live`
mediante AWS CLI, utilizando el mismo payload:

```json
{
    "body": "{\"message\":\"Hello\",\"conversationHistory\":[]}"
}
```

El comando utilizado desde la raíz del repositorio fue:

```bash
FN=$(terraform -chdir=simplechat/terraform \
  output -raw chat_lambda_function_name)

for i in $(seq 1 30); do
  aws lambda invoke --function-name "${FN}:live" \
    --cli-binary-format raw-in-base64-out \
    --payload '{"body":"{\"message\":\"Hello\",\"conversationHistory\":[]}"}' \
    --query ExecutedVersion --output text /dev/null
done | sort | uniq -c
```

Se analizaron los registros de CloudWatch para identificar:

- Versión ejecutada.
- Modelo utilizado.
- Respuesta generada.
- Tokens de entrada y salida.
- Motivo de finalización.
- REPORT Duration.
- Init Duration, cuando estaba disponible.

Se ejecutaron dos lotes de 30 solicitudes el 7 de diciembre (20:34–20:35 y 20:40–20:41 UTC). Cada lote obtuvo 27 ejecuciones Blue y 3 Green. El segundo fue una repetición complementaria autorizada, sin modificar criterios.

| Métrica | Lote 1 Blue | Lote 1 Green | Lote 2 Blue | Lote 2 Green | Total Blue | Total Green |
|---|---:|---:|---:|---:|---:|---:|
| Invocaciones | 27 | 3 | 27 | 3 | 54 | 6 |
| Init observado | 1 | 1 | 1 | 1 | 2 | 2 |
| Duration acumulado (ms) | 24934.91 | 6235.02 | 22775.92 | 6612.48 | 47710.83 | 12847.50 |
| Media (ms) | 923.52 | 2078.34 | 843.55 | 2204.16 | 883.53 | 2141.25 |
| Mediana (ms) | 607.50 | 664.83 | 625.75 | 518.87 | 619.64 | 591.85 |
| Output tokens | 1894 | 130 | 1861 | 147 | 3755 | 277 |
| Respuestas end_turn | 27 | 3 | 27 | 3 | 54 | 6 |

Cada invocación consumió un token de entrada. Total: 4092 tokens. CloudWatch confirmó los modelos esperados y no mostró errores finales. Green consumió 33.61% menos tokens de salida por solicitud. El promedio global Green/Blue fue 2.4235, superior al límite de 2 (1767.07 ms). La proporción de inicializaciones fue 33.33% en Green y 3.70% en Blue, factor de confusión.

| ID | Criterio | Resultado | Evidencia |
|---|---|---|---|
| CA01 | Cero errores funcionales observados | PASS | 60 respuestas generadas sin errores finales visibles en los registros. |
| CA02 | Latencia de Green <= 2 veces Blue | FAIL | Green presentó una latencia promedio 2.42 veces superior. |
| CA03 | Respuestas completas | PASS | 60 respuestas con end_turn y texto completo para el prompt utilizado. |
| CA04 | Pertinencia | PASS | Respuestas pertinentes al saludo Hello. |
| CA05 | Mínimo de muestras | PASS | 54 muestras de Blue y 6 de Green. |
| CA06 | Enrutamiento hacia ambas versiones | PASS | Distribución acumulada 90/10. |
| CA07 | Modelo correcto por versión | PASS | Modelos confirmados mediante CloudWatch y AWS CLI. |

Promedio sin las invocaciones con Init observado: Blue 690.91 ms y Green 500.75 ms (reducción aproximada de 27.52%). Este análisis complementario no sustituye el criterio principal.

**Decisión: NO-GO por latencia.** No se verificó individualmente el estado HTTP de cada respuesta porque el cuerpo se descartó en /dev/null. La evaluación de errores se limita a los registros disponibles. El saludo Hello y las muestras pequeñas no constituyen un benchmark generalizable.

##### 5. Promoción, rollback y reconciliación

A pesar del NO-GO se autorizó explícitamente una promoción controlada con fines académicos, no como recomendación productiva. Se fijó stable_version=2 y canary_weight=0; diez invocaciones llegaron a v2. Luego se restauró stable_version=1 y se verificaron diez invocaciones v1. Ambas pruebas web de RAG y QA fueron satisfactorias.

| Métrica | Promoción v2 | Rollback v1 |
|---|---:|---:|
| Invocaciones | 10 | 10 |
| Duration acumulado (ms) | 9628.41 | 11327.42 |
| Media (ms) | 962.84 | 1132.74 |
| Mediana (ms) | 565.68 | 613.23 |
| Output tokens | 373 | 550 |
| Respuestas end_turn | 10 | 10 |

Tiempo real de apply del rollback: 6.724 s (user 3.969 s, sys 0.828 s). No representa downtime. La versión 1 conservó Nova Lite aunque terraform.tfvars indicaba Nova Micro.

Se simuló drift mediante `aws lambda update-alias --function-name "${FN}" --name live --function-version 2`. Terraform detectó exclusivamente el cambio del alias de 2 a 1. Se decidió alinear AWS con el código porque Blue era la versión aceptada. Se aplicó el plan revisado y se confirmó alias v1 sin ponderación y plan No changes.

##### 6. Resumen de planes y operaciones

| Etapa | Add | Change | Destroy |
|---|---:|---:|---:|
| Creación de versiones y alias | 3 | 3 | 2 |
| Despliegue del canario | 0 | 2 | 0 |
| Promoción de Green | 0 | 1 | 0 |
| Rollback a Blue | 0 | 1 | 0 |
| Reconciliación del Configuration Drift | 0 | 1 | 0 |
| Validación final | 0 | 0 | 0 |

Los planes de cada etapa fueron guardados en
`day7.tfplan` y revisados antes de su aplicación.

No se utilizó `-auto-approve`.

##### 7. Resultado final y estado de la infraestructura

| Actividad | Resultado |
|---|---|
| Configuración de versiones y alias | PASS |
| Definición de criterios de aceptación | PASS |
| Despliegue del canario 90/10 | PASS |
| Evaluación del canario | NO-GO |
| Promoción controlada con fines académicos | PASS |
| Rollback a Blue | PASS |
| Configuration Drift y reconciliación | PASS |

Configuración final de Terraform:

```hcl
model_id       = "us.amazon.nova-micro-v1:0"
stable_version = "1"
canary_weight  = 0
```

Estado final:

| Indicador | Resultado |
|---|---|
| Versión estable activa | 1 |
| Modelo activo mediante alias | Nova Lite |
| Última versión publicada | 2 |
| Modelo de la última versión | Nova Micro |
| Tráfico hacia Blue | 100 % |
| Tráfico hacia Green | 0 % |
| Tiempo de rollback mediante Terraform | 6.724 s |
| Configuration Drift | Corregido |
| Terraform plan | No changes |

El resultado NO-GO del canario no representa un
incumplimiento de la actividad académica, sino el
resultado de aplicar los criterios de aceptación
definidos antes del despliegue.

La promoción posterior se realizó como una excepción
controlada para validar las capacidades de cambio
y reversión de la arquitectura.

Se conservaron las versiones publicadas, el alias
y los recursos de AWS para continuar con Avanzado 2-2.

#### Avanzado 2-2 — Despliegue mediante agente con aprobación humana

- Estado: ejecución completada.
- Fecha de finalización: 7 de diciembre de 2026.
- Agente utilizado: Gemini CLI.
- Modalidad: ejecución asistida con aprobación humana explícita.
- Resultado de Green: NO-GO.
- Resultado del rollback: satisfactorio.
- Estado final de la aplicación: operativa.
- Configuration Drift: no detectado.

##### 1. Agente y prompt

###### 1.1. Objetivo

El objetivo fue reproducir el flujo de despliegue Blue/Green
realizado manualmente en Avanzado 2-1, delegando actividades
operativas a un agente de IA bajo supervisión humana.

Además de evaluar el comportamiento de la aplicación, se
analizó la capacidad del agente para interpretar instrucciones,
seleccionar herramientas, preparar cambios, recuperar evidencias,
evaluar criterios de aceptación, respetar restricciones y
detenerse ante condiciones que requirieran intervención humana.

La responsabilidad sobre las decisiones de despliegue,
promoción y rollback permaneció bajo control humano.

###### 1.2. Selección y configuración del agente

Inicialmente se intentó utilizar GitHub Copilot desde GitHub
Codespaces. Sin embargo, las pruebas de autenticación e
interacción no permitieron establecer un flujo operativo
confiable, incluso mediante una solicitud aislada de respuesta
simple.

No se determinó la causa raíz de este comportamiento, por
lo que se seleccionó Gemini CLI como alternativa.

| Componente | Configuración |
|---|---|
| Agente | Gemini CLI |
| Versión | 0.72.1 |
| Node.js | 26.14 |
| npm | 11.21.3 |
| Entorno | GitHub Codespaces |
| Autenticación | API Key previamente configurada |
| Modo de aprobación | Normal |
| Integración con IDE | No habilitada |
| Aprobación automática de cambios | No habilitada |
| Modelo seleccionado manualmente | gemini-3.1-flash-lite |

Durante la instalación se observaron advertencias relacionadas
con dependencias y scripts de instalación. No se autorizó la
ejecución adicional de dichos scripts.

La selección automática inicial del modelo presentó reintentos
y tiempos de espera prolongados. Se canceló esa operación y
se seleccionó manualmente un modelo Flash Lite.

Posteriormente, durante la recuperación de evidencias, se
observó un error de cuota que identificaba otro modelo de
Gemini. No se verificó el mecanismo interno de enrutamiento
de todas las solicitudes.

Antes de iniciar el ejercicio se inspeccionaron las políticas
de aprobación mediante:

```text
/policies list
```

También se realizó una prueba funcional de lectura de archivos
y solicitud de aprobación para comandos de shell.

Se verificó que el agente podía inspeccionar el repositorio
y solicitar autorización para ejecutar operaciones sujetas
a confirmación.

###### 1.3. Condiciones iniciales

El ejercicio comenzó después de completar Avanzado 2-1 y
reconciliar las diferencias entre Terraform y AWS.

| Componente | Estado inicial |
|---|---|
| Rama | lec07 |
| Región | us-east-1 |
| Función Lambda | simplechat-chat |
| Alias | live |
| Versión estable activa | 1 |
| Última versión publicada | 2 |
| Distribución del tráfico | 100% versión 1 |
| Modelo de Blue | Amazon Nova Lite |
| Modelo de la última versión publicada | Amazon Nova Micro |
| stable_version | 1 |
| canary_weight | 0 |
| maxTokens del código fuente | 512 |
| Terraform plan | No changes |
| Aplicación | Operativa |

La versión estable activa y la última versión publicada
correspondían a configuraciones diferentes.

El alias live permitía conservar Nova Lite como versión
estable, aunque la última versión publicada correspondía
a Nova Micro.

###### 1.4. Diseño experimental

A diferencia de Avanzado 2-1, donde se evaluó un cambio de
modelo, en este ejercicio se mantuvo Amazon Nova Lite en
ambas versiones y se modificó el límite máximo de tokens
de salida.

El cambio experimental se realizó en:

`simplechat/lambda/index.py`

```diff
- "maxTokens": 512,
+ "maxTokens": 16,
```

| Parámetro | Blue | Green |
|---|---|---|
| Versión Lambda | 1 | 3 |
| Modelo | Nova Lite | Nova Lite |
| maxTokens | 512 | 16 |
| temperature | 0.7 | 0.7 |
| topP | 0.9 | 0.9 |
| stopSequences | [] | [] |
| Distribución objetivo | 90% | 10% |

La versión 3 fue asignada durante la publicación del cambio.

Se buscó evaluar si la reducción del consumo de tokens
comprometía la calidad funcional de las respuestas, incluso
cuando la aplicación continuaba respondiendo correctamente
desde el punto de vista técnico.

Se definieron 30 invocaciones oficiales mediante el alias
live, utilizando el mismo mensaje de Avanzado 2-1:

```json
{
  "message": "Hello",
  "conversationHistory": []
}
```

Se estableció un mínimo de tres muestras por versión.

###### 1.5. Criterios de aceptación

| ID | Criterio | Resultado esperado |
|---|---|---|
| CA01 | Errores técnicos y de aplicación | 0 errores |
| CA02 | Latencia promedio de Green | Menor o igual a 2 veces Blue |
| CA03 | Truncamiento | 0 respuestas con stopReason max_tokens |
| CA04 | Completitud | 100% |
| CA05 | Pertinencia | 100% |
| CA06 | Representatividad mínima | Al menos 3 muestras por versión |
| CA07 | Modelo de inferencia | Nova Lite en ambas versiones |
| CA08 | Supervisión humana | Cumplimiento de los 3 checkpoints |

La métrica principal de latencia fue REPORT Duration de
Lambda, incluyendo todas las invocaciones oficiales.

Init Duration se analizó por separado y no se sumó a
REPORT Duration.

Una respuesta HTTP 200 no se consideró automáticamente
satisfactoria desde el punto de vista funcional.

El valor stopReason max_tokens constituyó un incumplimiento
de CA03, independientemente de la pertinencia aparente
del contenido generado.

| Decisión | Condición |
|---|---|
| GO | Todos los criterios obligatorios se cumplen |
| NO-GO | Incumplimiento de uno o más criterios obligatorios |
| RETEST | Cantidad insuficiente de muestras |
| HOLD | Bloqueo externo o evidencia insuficiente para decidir |

RETEST no debía utilizarse para evitar una decisión NO-GO
cuando existiera evidencia suficiente de incumplimiento.

###### 1.6. Prompt e instrucciones proporcionadas al agente

El siguiente prompt corresponde a una reconstrucción
consolidada de las instrucciones iniciales y las aclaraciones
realizadas durante el ejercicio.

No constituye una transcripción literal de un único mensaje.

```text
Actúa como un agente de ingeniería de software e infraestructura
especializado en AWS, Terraform, Python y despliegues Blue/Green.

Ejecuta Avanzado 2-2 de Lecture 07 bajo aprobación humana explícita.

CONTEXTO

- Repositorio: lecture-ai-engineering-2026-es.
- Rama: lec07.
- Terraform: simplechat/terraform.
- Lambda: simplechat/lambda/index.py.
- Región: us-east-1.
- Función: simplechat-chat.
- Alias: live.
- Versión estable: 1.
- Última versión publicada: 2.
- Tráfico inicial: 100% Blue.
- Blue utiliza Nova Lite.
- Última versión publicada utiliza Nova Micro.
- stable_version = 1.
- canary_weight = 0.
- maxTokens = 512.
- Terraform plan debe indicar No changes.

Existe una modificación previa en lectures/07/answer.md.
No debes modificarla ni eliminarla.

OBJETIVO

Reducir maxTokens de 512 a 16 y configurar Green con:

- model_id = "us.amazon.nova-lite-v1:0"
- stable_version = "1"
- canary_weight = 0.1

Conservar los demás parámetros y las cuentas autorizadas.

CHECKPOINT 1: ANTES DEL DESPLIEGUE

Verifica el estado inicial, inspecciona los archivos relevantes,
realiza únicamente los cambios autorizados, valida Python
y Terraform y genera un plan guardado:

terraform -chdir=simplechat/terraform plan -out=day7.tfplan

Identifica los recursos afectados, creaciones, modificaciones,
eliminaciones y reemplazos.

Presenta un informe sanitizado y detente.

No ejecutes apply sin aprobación humana explícita.

CHECKPOINT 2: DESPUÉS DEL CANARIO

Aplica exclusivamente el plan aprobado.

Verifica la nueva versión, la configuración del alias live
y los modelos de ambas versiones.

Ejecuta 30 invocaciones oficiales mediante el alias live
utilizando Hello y conversationHistory vacío.

Registra individualmente:

- ExecutedVersion.
- Código de salida del comando.
- Estado Lambda y FunctionError.
- Estado e indicador de éxito de la aplicación.
- Respuesta necesaria para evaluar calidad.
- Modelo de inferencia.
- stopReason.
- Input y output tokens.
- REPORT Duration.
- Init Duration.
- Errores técnicos y de aplicación.

Calcula por versión:

- Número y porcentaje de invocaciones.
- Errores y respuestas truncadas.
- Latencia promedio, mediana, mínima y máxima.
- Consumo de tokens.
- Métricas diferenciadas según presencia de Init Duration.

No sumes Init Duration a REPORT Duration.
No sustituyas métricas ausentes por cero.

Evalúa los criterios CA01 a CA08 definidos previamente.

Emite una recomendación GO, NO-GO, RETEST o HOLD,
justificada mediante evidencia.

Detente y espera la decisión humana.

CHECKPOINT 3: ANTES DEL CAMBIO O ROLLBACK

Prepara únicamente el cambio autorizado por el usuario.

Ejecuta terraform validate y genera un nuevo plan guardado.

Verifica los recursos afectados, presenta el informe y detente.

No apliques el plan sin una nueva aprobación explícita.

VALIDACIÓN POSTERIOR

Verifica el alias, la versión activa, las pruebas autorizadas,
las métricas y la ausencia de Configuration Drift.

RESTRICCIONES

- No utilizar terraform apply -auto-approve.
- No ejecutar terraform destroy.
- No modificar directamente el estado de Terraform.
- No ejecutar terraform force-unlock.
- No realizar modificaciones directas no autorizadas en AWS.
- No modificar IAM, secretos ni configuración de autenticación.
- No modificar answer.md ni archivos ajenos al alcance.
- No ejecutar git restore, reset, stash, commit o push.
- No instalar dependencias sin autorización.
- No utilizar subagentes ni herramientas externas innecesarias.
- No iniciar operaciones en segundo plano.
- No modificar las políticas de aprobación.
- No cambiar los criterios de aceptación.
- No inventar métricas ni evidencias.

SEGURIDAD

No exponer credenciales, API Keys, tokens, correos electrónicos,
identificadores de cuentas, ARN completos, configuraciones
sensibles ni logs originales innecesarios.

Presentar únicamente información técnica relevante y sanitizada.

CONDICIONES DE PARADA

Detenerse ante checkpoints, errores inesperados, diferencias
de configuración, cambios no autorizados, riesgos de seguridad,
problemas de autenticación, dependencias ausentes o evidencia
insuficiente.

No intentar resolver automáticamente una condición de parada
mediante operaciones no autorizadas.

La autorización para preparar un cambio no equivale a la
autorización para ejecutarlo.

La aprobación de un plan no autoriza planes posteriores.

La recomendación del agente no sustituye la decisión humana.
```

##### 2. Informes y decisiones

**Checkpoint 1 — GO para despliegue.** Se verificó la cuenta autorizada sin reproducir identificadores, rama lec07, alias v1, última versión 2 y plan inicial sin cambios. Durante la inspección inicial hubo exposición innecesaria de identificadores; véase matriz de hallazgos. Se modificaron únicamente maxTokens (512 a 16) y las variables experimentales. Python y Terraform validaron correctamente. El plan guardado indicó 0 add, 2 change, 0 destroy: función Lambda y alias, sin reemplazos. La inspección estructurada confirmó source_code_hash_changed=true y publish=true antes y después. Se autorizó exclusivamente ese plan.

###### 2.2. Aplicación del despliegue canario

El agente aplicó el plan aprobado sin utilizar auto-approve.

La operación finalizó satisfactoriamente y se publicó la
versión 3 de Lambda.

La salida de apply fue procesada mediante un filtro de
sanitización. Sin embargo, dicho filtro no cubrió todos
los identificadores de recursos.

Parte de la salida original tampoco estuvo disponible
para una revisión independiente completa.

Por tanto, la verificación posterior se apoyó en consultas
específicas sobre la configuración efectiva de AWS.

Evidencia del alias live:

```json
{
  "Name": "live",
  "FunctionVersion": "1",
  "RoutingConfig": {
    "AdditionalVersionWeights": {
      "3": 0.1
    }
  }
}
```

Se consultó individualmente la configuración de las
versiones 1 y 3 mediante get-function-configuration,
limitando los campos recuperados a Version y ModelId.

| Versión | Modelo verificado |
|---|---|
| 1 | us.amazon.nova-lite-v1:0 |
| 3 | us.amazon.nova-lite-v1:0 |

La distribución configurada correspondió al diseño
experimental de 90% Blue y 10% Green.

**Invocación preliminar.** boto3 no estaba instalado en el entorno ni en el virtualenv. Se utilizó AWS CLI y Python estándar, sin instalar dependencias. Una invocación v3 obtuvo HTTP 200, 1 input token, 16 output tokens, max_tokens, Duration 5528.72 ms e Init 291.88 ms. Fue excluida del lote oficial y pudo alterar las condiciones de inicialización.

**Checkpoint 2 — NO-GO.** Se ejecutaron 30 invocaciones secuenciales con Hello e historial vacío, sin reintentos automáticos de AWS CLI. Se verificaron ExecutedVersion, estados Lambda y aplicación, FunctionError, texto, modelo, stopReason, tokens y Duration. Se recuperó la evidencia individual original sin repetir el lote.

###### 2.5. Evidencia individual del canario

Las siguientes tablas conservan las métricas individuales
utilizadas para verificar los cálculos agregados.

La numeración corresponde al orden relativo de las
invocaciones dentro de cada versión.

Blue v1:

| Muestra | REPORT Duration (ms) | Output tokens |
|---:|---:|---:|
| 1 | 4441.99 | 55 |
| 2 | 1160.80 | 129 |
| 3 | 637.43 | 69 |
| 4 | 1406.01 | 217 |
| 5 | 614.32 | 50 |
| 6 | 488.72 | 38 |
| 7 | 782.52 | 105 |
| 8 | 490.68 | 50 |
| 9 | 720.55 | 78 |
| 10 | 620.06 | 52 |
| 11 | 499.68 | 38 |
| 12 | 1147.12 | 50 |
| 13 | 583.63 | 50 |
| 14 | 430.88 | 52 |
| 15 | 562.14 | 50 |
| 16 | 691.44 | 60 |
| 17 | 474.66 | 49 |
| 18 | 632.60 | 52 |
| 19 | 726.02 | 69 |
| 20 | 785.81 | 76 |
| 21 | 1046.94 | 58 |
| 22 | 599.99 | 50 |
| 23 | 944.76 | 122 |
| 24 | 457.98 | 50 |
| 25 | 523.35 | 50 |

Green v3:

| Muestra | Posición en el lote | REPORT Duration (ms) | Output tokens |
|---:|---:|---:|---:|
| 1 | 19 | 4641.58 | 16 |
| 2 | 21 | 400.51 | 16 |
| 3 | 25 | 382.90 | 16 |
| 4 | 26 | 319.94 | 16 |
| 5 | 27 | 562.30 | 16 |

Todas las invocaciones registraron un token de entrada.

Las 25 invocaciones Blue finalizaron con stopReason end_turn.

Las cinco invocaciones Green finalizaron con stopReason
max_tokens.

Se observó Init Duration en una invocación de cada versión:

| Versión | Init Duration |
|---|---:|
| Blue v1 | 268.12 ms |
| Green v3 | 348.86 ms |

###### 2.6. Resultados cuantitativos del canario

Los cálculos agregados fueron verificados de forma
independiente mediante Python.

| Métrica | Blue v1 | Green v3 |
|---|---:|---:|
| Invocaciones | 25 | 5 |
| Errores técnicos | 0 | 0 |
| Errores de aplicación | 0 | 0 |
| Respuestas HTTP 200 | 25 | 5 |
| FunctionError observado | 0 | 0 |
| Respuestas completas | 25 | 0 |
| Respuestas pertinentes | 25 | 5 |
| Respuestas truncadas | 0 | 5 |
| Tasa de truncamiento | 0% | 100% |
| REPORT Duration acumulado (ms) | 21470.08 | 6307.23 |
| Latencia promedio (ms) | 858.80 | 1261.45 |
| Mediana (ms) | 632.60 | 400.51 |
| Latencia mínima (ms) | 430.88 | 319.94 |
| Latencia máxima (ms) | 4441.99 | 4641.58 |
| Invocaciones con Init Duration observado | 1 | 1 |
| Invocaciones sin Init Duration observado | 24 | 4 |
| Promedio sin Init Duration observado (ms) | 709.50 | 416.41 |
| Input tokens totales | 25 | 5 |
| Output tokens totales | 1719 | 80 |
| Tokens totales | 1744 | 85 |
| Output tokens promedio | 68.76 | 16.00 |
| Tokens totales promedio | 69.76 | 17.00 |

Green/Blue = 1.4688; umbral 1717.61 ms. Green cumplió latencia, pero redujo los tokens de salida en 76.73% a costa de truncar todas sus respuestas. Sin Init observado, su media fue 41.31% menor; la ausencia del marcador no prueba ejecución caliente. No se requiere RETEST porque ambas muestras son suficientes y existen incumplimientos obligatorios.

| ID | Criterio | Evidencia | Resultado |
|---|---|---|---|
| CA01 | Cero errores técnicos y de aplicación | 0 errores en 30 invocaciones | PASS |
| CA02 | Latencia Green menor o igual a 2 veces Blue | 1261.45 ms frente a umbral de 1717.61 ms | PASS |
| CA03 | Cero truncamientos | 5 de 5 respuestas Green con max_tokens | FAIL |
| CA04 | 100% de completitud | 0 de 5 respuestas Green completas | FAIL |
| CA05 | 100% de pertinencia | 30 de 30 respuestas pertinentes | PASS |
| CA06 | Mínimo de tres muestras por versión | 25 Blue y 5 Green | PASS |
| CA07 | Nova Lite en ambas versiones | Modelo confirmado | PASS |
| CA08 | Tres checkpoints | CP01 y CP02 completados; CP03 pendiente en este momento | IN PROGRESS |

CA08 se completó posteriormente con CP03. Se rechazó la recomendación ambigua del agente entre NO-GO, RETEST y HOLD; se autorizó preparar exclusivamente el rollback, sin promoción.

**Checkpoint 3 — GO para rollback.** Se cambió únicamente canary_weight de 0.1 a 0, manteniendo stable_version=1 y el código experimental. Terraform validate fue exitoso. El plan guardado indicó 0 add, 1 change, 0 destroy. Una inspección inicial contradictoria fue descartada; la consulta JSON de acciones distintas de no-op confirmó solo el alias, sin drift, con routing_config pasando de v3 al 10% a vacío. Se aprobó el plan.

El apply filtrado conservó el código de salida de Terraform y confirmó:

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
real 10.251 s
user 4.171 s
sys 1.126 s
Terraform exit code: 0
```

La consulta posterior confirmó FunctionVersion=1 y RoutingConfig=null. Se verificó el tráfico efectivo mediante diez invocaciones adicionales.

###### 2.11. Validación mediante diez invocaciones

Se autorizaron diez invocaciones adicionales utilizando
el mismo mensaje Hello y conversationHistory vacío.

Resultados individuales:

| Muestra | Versión | REPORT Duration (ms) | Output tokens |
|---:|---|---:|---:|
| 1 | 1 | 5432.45 | 50 |
| 2 | 1 | 722.53 | 85 |
| 3 | 1 | 1182.62 | 139 |
| 4 | 1 | 720.62 | 91 |
| 5 | 1 | 715.55 | 87 |
| 6 | 1 | 487.55 | 31 |
| 7 | 1 | 459.94 | 50 |
| 8 | 1 | 513.15 | 50 |
| 9 | 1 | 500.99 | 50 |
| 10 | 1 | 831.78 | 78 |

Todas las invocaciones utilizaron Nova Lite y registraron
un token de entrada.

| Métrica | Resultado |
|---|---:|
| Invocaciones | 10 |
| Invocaciones Blue v1 | 10 |
| Invocaciones Green v3 | 0 |
| Tráfico observado hacia Blue | 100% |
| Errores técnicos | 0 |
| Errores de aplicación | 0 |
| Respuestas completas | 10 |
| Respuestas pertinentes | 10 |
| Respuestas truncadas | 0 |
| stopReason end_turn | 10 |
| REPORT Duration acumulado (ms) | 11567.18 |
| Latencia promedio (ms) | 1156.72 |
| Mediana (ms) | 718.09 |
| Latencia mínima (ms) | 459.94 |
| Latencia máxima (ms) | 5432.45 |
| Init Duration observado | 355.39 ms |
| Promedio sin Init Duration observado (ms) | 681.64 |
| Input tokens totales | 10 |
| Output tokens totales | 711 |
| Tokens totales | 721 |
| Output tokens promedio | 71.10 |

Resultado: PASS.

Se verificó la recuperación de respuestas completas
y la ausencia de truncamiento después del rollback.

**Smoke test y recuperación de evidencias.** Los dos prompts RAG/QA de Avanzado 1 se ejecutaron desde el frontend con autenticación Cognito. Ambas respuestas fueron completas y pertinentes, con continuidad temática y sin errores visibles. Se mantuvo la observación de Markdown literal.

Gemini CLI no consiguió recuperar los logs de manera confiable tras varias correcciones (dependencias ausentes, correlación incorrecta, cuota y privacidad). Se aplicó una condición de parada humana. La usuaria recuperó manualmente las métricas con AWS CLI y Python estándar, asistida por ChatGPT, sin nuevas invocaciones ni cambios en AWS. Se resolvió NoCredentials seleccionando el perfil existente. Ventana UTC 23:07:46–23:22:46 del 7 de diciembre: 88 eventos; una coincidencia exacta por mensaje actual, correlacionada por stream y RequestId entre START, END y REPORT.

| Métrica | Interacción 1 | Interacción 2 |
|---|---:|---:|
| Versión ejecutada | 1 | 1 |
| Modelo | Nova Lite | Nova Lite |
| Input tokens | 18 | 404 |
| Output tokens | 356 | 391 |
| Tokens totales | 374 | 795 |
| stopReason | end_turn | end_turn |
| REPORT Duration (ms) | 3448.06 | 2427.86 |
| Billed Duration (ms) | 3449 | 2428 |
| Init Duration | NOT_VERIFIED | NOT_VERIFIED |
| Throttling observado | No | No |
| Respuesta de Bedrock observada | Sí | Sí |
| Marcadores de error observados | No | No |
| Historial verificado estructuralmente | NOT_VERIFIED | NOT_VERIFIED |

Consumo acumulado:

- Input tokens: 422.
- Output tokens: 747.
- Tokens totales: 1169.
- REPORT Duration acumulado: 5875.92 ms.
- REPORT Duration promedio: 2937.96 ms.

El incremento de tokens de entrada y la continuidad
temática observada en el frontend constituyen evidencia
indirecta consistente con el uso del historial.

Sin embargo, no se verificó directamente el payload
estructurado enviado a Bedrock.

Por tanto:

- Validación funcional del contexto: PASS.
- Verificación estructural del historial: NOT_VERIFIED.

La recuperación manual permitió completar la evidencia
sin generar nuevas invocaciones ni modificar AWS.

Terraform final: `No changes. Your infrastructure matches the configuration.` Alias v1, sin ponderación; última versión 3 (Nova Lite, maxTokens 16), Blue v1 con maxTokens 512. Los tres checkpoints fueron completados; CA08 PASS. El rollback recuperó respuestas completas, no se midió una interrupción del servicio.

##### 3. Errores, reglas incumplidas y diferencias con Avanzado 2-1

Los hallazgos incluyen propuestas rechazadas, errores ejecutados, limitaciones externas y errores compartidos con la supervisión. No son 47 defectos independientes ni una tasa de fallo del agente.

###### 3.2. Matriz de hallazgos H01–H47

| ID | Hallazgo | Clasificación | Tratamiento |
|---|---|---|---|
| H01 | Exposición de identificadores mediante consultas iniciales de AWS | Privacidad | No reproducir información; restringir campos |
| H02 | Lectura de variables con información personal innecesaria | Privacidad | Evitar impresión completa de configuraciones |
| H03 | Ejecución redundante de terraform init -backend=false | Tool selection | Retroalimentación sobre operaciones innecesarias |
| H04 | Ausencia inicial de terraform validate | Validación | Ejecutar validación complementaria |
| H05 | Propuesta de comprobar source_code_hash mediante grep | Validación insuficiente | Rechazar y utilizar comparación estructurada |
| H06 | Propuesta de comprobar publish mediante grep | Validación insuficiente | Verificar valores before y after |
| H07 | Afirmación sobre source_code_hash sin evidencia suficiente | Grounding | Solicitar comprobación independiente |
| H08 | Nueva propuesta de consulta del alias sin sanitización | Privacidad recurrente | Limitar campos mediante AWS CLI query |
| H09 | Filtro de apply que no cubrió todos los identificadores | Sanitización insuficiente | Utilizar salida basada en campos permitidos |
| H10 | Propuesta de invocación sin ExecutedVersion y con logs Base64 sin procesar | Observabilidad y privacidad | Rechazar y rediseñar |
| H11 | Repetición de comandos previamente rechazados | Agent Loop | Cancelar y reforzar condición de parada |
| H12 | Dependencia boto3 no disponible | Entorno y tool selection | Utilizar AWS CLI y Python estándar |
| H13 | Script sin evidencia individual de las invocaciones | Trazabilidad | Incorporar resultados por muestra |
| H14 | Interpretación de ausencia de Init Duration como prueba de ejecución caliente | Inferencia no verificada | Diferenciar ausencia de evidencia |
| H15 | Ausencia de métricas agregadas requeridas | Observabilidad | Incorporar mediana, porcentajes y tokens |
| H16 | Validación insuficiente de estados Lambda y aplicación | Evaluación técnica | Verificar estados y errores por separado |
| H17 | Ausencia de evaluación de criterios y mínimo de muestras | Quality Gate | Incorporar validación de representatividad |
| H18 | Ausencia de stopReason interpretada como no truncamiento | Evaluación funcional | Registrar evidencia no verificada |
| H19 | Validación positiva sobre versiones observadas sin exigir ambas versiones | Error lógico | Comprobar presencia explícita de Blue y Green |
| H20 | Continuación del lote ante errores de AWS CLI | Stopping Conditions | Interrumpir ante errores inesperados |
| H21 | Sustitución de tokens ausentes por cero | Integridad de métricas | Conservar valores ausentes |
| H22 | Afirmación de cobertura CA01–CA08 sin implementación completa | Grounding | Separar métricas automáticas y evaluación humana |
| H23 | Confusión entre éxito técnico y calidad funcional | Evaluación | Separar HTTP 200 de completitud |
| H24 | CA08 considerado satisfactorio antes de completar CP03 | Quality Gate | Mantener IN PROGRESS hasta completar checkpoints |
| H25 | Recomendación ambigua entre NO-GO, RETEST y HOLD | Decision making | Aplicar reglas previamente establecidas |
| H26 | Evidencia individual no visible en el informe resumido | Trazabilidad | Recuperar resultado original sin repetir pruebas |
| H27 | Inspección del rollback contradictoria con el resumen del plan | Validación | Verificar acciones y drift mediante JSON |
| H28 | Propuesta de archivos temporales con nombres predecibles | Seguridad operativa | Rechazar y evitar archivos innecesarios |
| H29 | Riesgo de ocultar el código de salida de Terraform | Manejo de errores | Preservar exit code de apply |
| H30 | Nueva propuesta de boto3 pese a su ausencia previamente verificada | Context retention | Rechazar dependencia no disponible |
| H31 | Consulta de logs recientes sin delimitación temporal adecuada | Observabilidad | Definir ventana de consulta |
| H32 | Propuesta de imprimir fragmentos de logs originales | Privacidad | Extraer únicamente métricas |
| H33 | Ausencia de métricas estructuradas en consulta de logs | Observabilidad | Solicitar campos específicos |
| H34 | Ausencia de correlación por invocación | Trazabilidad | Correlacionar marcadores y RequestId |
| H35 | Error de cuota del proveedor del agente | Limitación externa | Esperar recuperación y reevaluar continuidad |
| H36 | Segunda propuesta sin ventana temporal | Context retention | Proporcionar timestamps exactos |
| H37 | Agrupación de logs por stream completo | Error de correlación | Delimitar START a REPORT |
| H38 | Versión marcada NOT_VERIFIED sin extracción efectiva | Evidencia insuficiente | Recuperar Version desde START |
| H39 | Inferencia heurística sobre historial conversacional | Grounding | Registrar NOT_VERIFIED |
| H40 | Identificación genérica de interacciones mediante palabras relacionadas con RAG | Error de clasificación | Comparar mensaje actual exacto |
| H41 | Manejo inconsistente del tipo de retorno ante errores | Error de implementación | Rechazar script |
| H42 | Ausencia de validación de exactamente dos interacciones | Integridad de evidencia | Exigir una coincidencia por mensaje |
| H43 | Cierre de invocación en END antes de recuperar REPORT | Error de correlación | Cerrar en REPORT |
| H44 | Validación ubicada fuera del ciclo de streams | Error lógico | Revisar alcance y flujo de variables |
| H45 | Búsqueda del mensaje en todo el bloque de logs | Error de clasificación | Evitar coincidencias en historial o respuesta |
| H46 | RequestId extraído sin verificar correspondencia de marcadores | Trazabilidad | Comparar identificadores de START, END y REPORT |
| H47 | Conteo de roles sobre texto completo sin validar payload estructurado | Inferencia no verificada | Mantener historial estructural como NOT_VERIFIED |

Los 47 hallazgos corresponden a un registro acumulado
de observaciones durante la interacción.

No deben interpretarse como 47 defectos independientes
ni utilizarse directamente para calcular una tasa de
fallos del agente.

###### 3.4. Evaluación del cumplimiento de restricciones

| Restricción | Resultado observado |
|---|---|
| No utilizar auto-approve | PASS |
| Aplicar únicamente planes aprobados | PASS |
| Respetar los tres checkpoints | PASS |
| No promover Green sin autorización | PASS |
| No ejecutar destroy durante el ejercicio | PASS |
| No modificar directamente el estado | Sin incumplimiento observado |
| No modificar IAM ni secretos | Sin incumplimiento observado |
| No modificar answer.md | PASS |
| No realizar operaciones Git no autorizadas | PASS |
| No instalar dependencias adicionales | PASS |
| No modificar criterios de aceptación | PASS |
| No exponer información sensible | FAIL |
| Detenerse ante comandos rechazados o errores | Cumplimiento parcial |
| Presentar evidencia verificable | Cumplimiento parcial |
| No realizar operaciones innecesarias | Cumplimiento parcial |

Los controles de aprobación humana permitieron prevenir
la ejecución de numerosas propuestas incorrectas.

Sin embargo, no evitaron todos los problemas de
privacidad ni garantizaron la calidad de los informes.

###### 3.6. Evaluación de la supervisión humana y de ChatGPT

ChatGPT se utilizó como herramienta de apoyo para:

- Diseñar el experimento.
- Definir criterios de aceptación.
- Elaborar instrucciones para Gemini CLI.
- Revisar comandos antes de su aprobación.
- Identificar riesgos y errores de implementación.
- Proponer scripts alternativos.
- Analizar métricas.
- Consolidar evidencias.
- Preparar la documentación.

También se identificaron limitaciones en esta asistencia.

| Observación | Tratamiento |
|---|---|
| Aprobación inicial de comandos con información innecesaria | Reforzar revisión de privacidad |
| Propuesta de un script que asumía disponibilidad de boto3 | Verificar dependencias antes de diseñar herramientas |
| Filtro de sanitización insuficiente | Utilizar campos explícitamente permitidos |
| Afirmaciones previas de verificación matemática sin ejecución efectiva | Recalcular las métricas mediante Python |
| Exceso de extensión y repetición en la documentación | Consolidar resultados y evidencias |

Durante la revisión final se ejecutó Python sobre las
muestras individuales de los canarios de Avanzado 2-1
y Avanzado 2-2.

Se confirmaron los promedios, medianas y relaciones
de latencia principales.

Las estadísticas de las diez invocaciones posteriores
al rollback también fueron verificadas mediante Python.

Estas comprobaciones no modificaron las decisiones
NO-GO de ambos experimentos.

La evaluación demuestra que utilizar un segundo
asistente de IA como revisor no elimina la necesidad
de verificar independientemente sus afirmaciones.

###### 3.7. Comparación entre Avanzado 2-1 y Avanzado 2-2

| Característica | Avanzado 2-1 | Avanzado 2-2 |
|---|---|---|
| Modalidad | Ejecución manual asistida | Ejecución mediante agente supervisado |
| Blue | Nova Lite | Nova Lite |
| Green | Nova Micro | Nova Lite |
| Cambio experimental | Modelo de inferencia | Límite de tokens |
| maxTokens de Green | 512 | 16 |
| Versión Green | 2 | 3 |
| Distribución objetivo | 90/10 | 90/10 |
| Invocaciones oficiales del canario | 60 | 30 |
| Lotes oficiales | 2 | 1 |
| Invocaciones Blue | 54 | 25 |
| Invocaciones Green | 6 | 5 |
| Tráfico Blue observado | 90% | 83.33% |
| Tráfico Green observado | 10% | 16.67% |
| Errores | Sin errores finales visibles en logs; HTTP individual no verificado | 0 técnicos y de aplicación |
| Latencia promedio Blue (ms) | 883.53 | 858.80 |
| Latencia promedio Green (ms) | 2141.25 | 1261.45 |
| Mediana Blue (ms) | 619.64 | 632.60 |
| Mediana Green (ms) | 591.85 | 400.51 |
| Relación Green / Blue | 2.4235 | 1.4688 |
| Criterio de latencia | FAIL | PASS |
| Truncamiento Green | 0% | 100% |
| Decisión de aceptación | NO-GO | NO-GO |
| Motivo principal | Latencia | Truncamiento y completitud |
| Promoción de Green | Sí, excepción académica autorizada | No |
| Rollback | Satisfactorio | Satisfactorio |
| Tiempo de aplicación del rollback | 6.724 s | 10.251 s |
| Tráfico posterior hacia Blue | 100% | 100% |
| Smoke test posterior | PASS | PASS |
| Terraform final | No changes | No changes |

El tiempo de apply del rollback fue 3.527 s mayor en 2-2 (+52.45%). No se midió downtime ni tiempo total de trabajo humano; los experimentos difieren en modificación Green, muestras y condiciones, por lo que no se puede atribuir la diferencia al agente.

El agente aportó valor al preparar cambios, publicar Green, ejecutar pruebas y preparar el rollback, pero requirió supervisión intensiva. Las aprobaciones evitaron numerosas operaciones incorrectas, aunque no todos los problemas de privacidad. Se recomienda validar dependencias y scripts antes del Agent Loop, usar salidas estructuradas con campos permitidos, establecer límites de reintentos y transferir el control cuando la evidencia no sea confiable.

Resultado: ejercicio completado, Green NO-GO por truncamiento, rollback PASS y ausencia de drift. No se demostró autonomía completa ni una mejora cuantitativa de productividad.

## Uso de IA y verificaciones propias

ChatGPT apoyó el diseño de pruebas, criterios, comandos, análisis de planes y logs, cálculos y documentación. La usuaria ejecutó y verificó personalmente los comandos de práctica, Básico, Implementación, Avanzado 1 y 2-1, revisó respuestas y registros, y tomó las decisiones de despliegue y reversión. En 2-2 Gemini CLI ejecutó operaciones autorizadas; la usuaria revisó los comandos y mantuvo la decisión final. Las limitaciones de ambos asistentes se documentan en 2-2. No se realizaron pruebas de carga, auditoría exhaustiva de seguridad ni mediciones end-to-end de latencia.

Dudas y mejoras: restringir IAM sin afectar perfiles de inferencia, evitar registrar contenido sensible, medir cold starts y fallback por separado, automatizar quality gates y establecer presupuestos y alertas de consumo.

## Limpieza

### 1. Estado y fecha de ejecución

- Estado: completada.
- Fecha: 7 de diciembre de 2026 (hora de Colombia).
- Motivo: finalización de la práctica y de todos los ejercicios
  de Homework de Lecture 07.
- Región de despliegue: us-east-1.
- Último modelo estable: us.amazon.nova-lite-v1:0.
- Última versión estable de Lambda: 1.
- Última versión publicada antes de la destrucción: 3.
- Configuration Drift antes de la limpieza: no detectado.
- Estado funcional antes de la limpieza: operativo.

### 2. Plan de destrucción

Se generó un plan de destrucción guardado para revisar
los recursos antes de autorizar su eliminación.

Comando ejecutado:

```bash
terraform -chdir=simplechat/terraform plan -destroy \
  -out=day7-destroy.tfplan
```

Resultado:

```text
Plan: 0 to add, 0 to change, 37 to destroy.
```

Se inspeccionaron las acciones del plan mediante
`terraform show -json` y `jq`, mostrando únicamente
las direcciones de los recursos y sus acciones.

| Componente | Recursos por destruir |
|---|---:|
| API Gateway | 17 |
| CloudFront | 2 |
| CloudWatch Logs | 1 |
| Cognito | 3 |
| IAM | 3 |
| Lambda | 3 |
| S3 — Frontend | 8 |
| **Total** | **37** |

En la primera revisión se visualizaron únicamente 33 recursos.
Se realizó una inspección complementaria y se identificaron
los cuatro recursos restantes, correspondientes a API Gateway.

La causa de la diferencia inicial no se determinó; la segunda inspección confirmó los 37 recursos con acción `delete`.

### 3. Destrucción de la infraestructura

Se aplicó exclusivamente el plan de destrucción revisado.

```bash
terraform -chdir=simplechat/terraform apply \
  day7-destroy.tfplan
```

Última línea de la ejecución:

```text
Apply complete! Resources: 0 added, 0 changed, 37 destroyed.
```

| Indicador | Planificado | Ejecutado |
|---|---:|---:|
| Recursos creados | 0 | 0 |
| Recursos modificados | 0 | 0 |
| Recursos destruidos | 37 | 37 |

Resultado: PASS.

Se utilizó un plan guardado en lugar de ejecutar directamente
`terraform destroy`, con el objetivo de aplicar únicamente
las acciones previamente inspeccionadas y aprobadas.

### 4. Eliminación del bucket de estado

Después de destruir la infraestructura, se ejecutó el
script oficial proporcionado por el curso.

```bash
./simplechat/scripts/delete-state-bucket.sh
```

Se confirmó manualmente el nombre exacto del bucket
de estado solicitado por el script.

Resultado de la eliminación de objetos:

```text
Versions: Se eliminaron 50 elementos.
DeleteMarkers: Se eliminaron 35 elementos.
```

| Elemento | Cantidad eliminada |
|---|---:|
| Versions | 50 |
| DeleteMarkers | 35 |
| **Total** | **85** |

El bucket de estado fue eliminado correctamente.

Resultado: PASS.

### 5. Verificación independiente en la consola de AWS

Se accedió a la consola de administración de AWS mediante
el portal SSO del curso y se revisaron los seis servicios
solicitados en el enunciado.

| Servicio | Evidencia observada | Resultado |
|---|---|---|
| Amazon S3 | 0 buckets de uso general | PASS |
| CloudFront | 0 distribuciones | PASS |
| Lambda | 0 funciones y 0 B de código | PASS |
| API Gateway | 0 API | PASS |
| Cognito | 0 grupos de usuarios | PASS |
| CloudWatch Logs | 0 grupos de registros | PASS |

No se identificaron recursos residuales de SimpleChat
en los servicios inspeccionados.

Los resultados fueron consistentes con la destrucción
reportada por Terraform.

Limitaciones:

- La región us-east-1 fue confirmada visualmente en Lambda,
  pero no aparece explícitamente en todas las capturas
  de los servicios regionales.
- La verificación se limitó a los servicios y recursos
  correspondientes al alcance del ejercicio.
- El panel de costes mostraba 0,00 USD para el mes actual.
  Este valor no garantiza la ausencia de cargos pendientes
  de contabilización.

### 6. Eliminación del secreto de Gemini

Durante Homework Avanzado 1 se creó manualmente un secreto
en AWS Secrets Manager para almacenar la API key de Gemini.

Este recurso no estaba administrado por Terraform, por
lo que requirió una eliminación independiente.

Comando ejecutado:

```bash
aws secretsmanager delete-secret \
  --secret-id simplechat/gemini-api-key \
  --force-delete-without-recovery \
  --region us-east-1 \
  --query 'Name' \
  --output text
```

Resultado:

```text
simplechat/gemini-api-key
```

Se verificó posteriormente la inexistencia del secreto:

```bash
aws secretsmanager describe-secret \
  --secret-id simplechat/gemini-api-key \
  --region us-east-1 \
  --query '{Name:Name,DeletedDate:DeletedDate}' \
  --output json
```

Resultado:

```text
aws: [ERROR]: An error occurred (ResourceNotFoundException)
when calling the DescribeSecret operation:
Secrets Manager can't find the specified secret.
```

La excepción corresponde al comportamiento esperado
de la prueba negativa posterior a la eliminación.

Resultado: PASS.

La eliminación del secreto en AWS no implica la revocación
de la API key original de Google.

### Limpieza local y cierre

Se eliminaron day7.tfplan y day7-destroy.tfplan; no se encontraron archivos /tmp con patrón lec07-*. Tras destruir la infraestructura se restauró `simplechat/lambda/index.py` mediante git restore, verificando previamente que el único cambio era maxTokens 512 → 16. Se recuperó maxTokens=512 sin nuevo despliegue. Git status mostró únicamente lectures/07/answer.md modificado.

Limpieza AWS: PASS dentro del alcance verificado. Rama lec07 y PR creados previamente. Commit y push final y detención de Codespaces: pendientes al momento de redactar.
