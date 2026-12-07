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

#### 6. Aplicación de conceptos de Lecture 07

Se realizó un ejercicio teórico de concurrencia mediante
Little's Law:

L = lambda × W.

Suponiendo ocho horas de actividad diaria:

- Solicitudes diarias: 1 000.
- Tasa media de llegada: 0.03472 solicitudes por segundo.
- Duración Lambda observada: 5.75899 segundos.
- Concurrencia media estimada: aproximadamente 0.20.

Este resultado representa una estimación bajo condiciones
estables y no permite determinar la concurrencia máxima,
los picos de demanda ni la capacidad efectiva del sistema.

No se ejecutaron pruebas de carga.

#### 7. Resultados de QA del nivel Básico

| ID | Validación | Estado |
|---|---|---|
| TC-B01 | Acceso sin autenticación | PASS |
| TC-B02 | Restricción de autorregistro en Cognito | PASS |
| TC-B03 | Arquitectura frente al estado Terraform | PASS |
| TC-B04 | Estimación mensual de inferencia | PASS con observaciones |
| TC-B05 | Estimación de costes de infraestructura | PASS con observaciones |
| TC-B06 | Nivel efectivo de Cognito | PASS |
| TC-B07 | Autenticación con credenciales inválidas | PASS |
| TC-B08 | Cierre de sesión | PASS con observaciones |
| TC-B09 | Persistencia del cierre de sesión | Pendiente de confirmación |

Métricas del nivel Básico:

- Validaciones diseñadas: 9.
- Validaciones con resultado confirmado: 8.
- Validaciones aprobadas: 8.
- Validaciones fallidas: 0.
- Validaciones pendientes de confirmación: 1.
- Tasa de aprobación sobre resultados confirmados: 100 %.
- Nuevas inferencias ejecutadas: 0.
- Nuevos defectos funcionales confirmados: 0.
- Cobertura de requisitos obligatorios del nivel Básico: 100 %.

La validación pendiente corresponde a una prueba complementaria
de seguridad y no impide completar los requisitos obligatorios
del nivel Básico.

#### 8. Métricas acumuladas de Lecture 07

| Indicador | Práctica | Básico | Acumulado |
|---|---:|---:|---:|
| Validaciones con resultado confirmado | 71 | 8 | 79 |
| Aprobadas | 70 | 8 | 78 |
| Fallidas | 1 | 0 | 1 |
| Ejecuciones con resultado registrado | 72 | 8 | 80 |
| Tasa de aprobación | 98.59 % | 100 % | 98.73 % |
| Defectos funcionales confirmados | 0 | 0 | 0 |
| Hallazgos de seguridad IAM | 1 | 0 | 1 |
| Consultas exitosas de la aplicación | 1 | 0 | 1 |
| Tokens de consultas exitosas | 125 | 0 | 125 |

Las validaciones incluyen controles de configuración, infraestructura,
seguridad, funcionamiento y análisis de costes. No corresponden
exclusivamente a pruebas funcionales automatizadas.

Los controles de entrega mediante Git y GitHub se contabilizan
separadamente.

#### 9. Uso de IA y verificaciones propias

Se utilizó ChatGPT como asistente para:

- Diseñar escenarios de validación desde la perspectiva de QA.
- Relacionar los resultados con los conceptos de Lecture 07.
- Interpretar configuraciones de AWS y salidas de Terraform.
- Analizar registros de CloudWatch y consumo de tokens.
- Construir estimaciones de costes operativos.
- Identificar riesgos, limitaciones y oportunidades de mejora.
- Organizar la documentación y trazabilidad de las evidencias.

Las pruebas funcionales, consultas de configuración y comandos
fueron ejecutados personalmente por la estudiante.

Los resultados observados fueron contrastados con las evidencias
obtenidas durante la práctica y el Homework Básico.

Se diferenciaron los resultados observados, las estimaciones
teóricas, los supuestos y las validaciones pendientes.

No se realizaron modificaciones de infraestructura durante
el nivel Básico.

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

##### 1.1. Línea base de configuración

| Componente | Configuración inicial |
|---|---|
| Proveedor LLM | Amazon Bedrock |
| Modelo | us.amazon.nova-lite-v1:0 |
| Región | us-east-1 |
| Función Lambda | simplechat-chat |
| Runtime | Python 3.14 |
| Memoria asignada | 128 MB |
| Timeout Lambda | 30 segundos |
| maxTokens | 512 |
| temperature | 0.7 |
| topP | 0.9 |
| stopSequences | [] |
| Recursos administrados por Terraform | 36 |
| Rama Git | lec07 |

##### 1.2. Alcance de las pruebas

Se aplicó un enfoque de cambio controlado, manteniendo constantes las condiciones de inferencia que podían configurarse.

El alcance incluyó:

- Verificación de la línea base.
- Validación de configuración.
- Análisis del plan de Terraform.
- Revisión del impacto del cambio.
- Despliegue controlado.
- Verificación de la configuración efectiva en AWS.
- Validación funcional End-to-End.
- Evaluación cualitativa de las respuestas.
- Análisis de observabilidad.
- Comparación de tokens, duración y costes.
- Validación del mecanismo de fallback.
- Rollback.
- Pruebas de regresión posteriores al rollback.
- Verificación de Configuration Drift.
- Verificación de integridad del repositorio.

No se ejecutaron pruebas de carga, estrés, concurrencia, resistencia prolongada ni evaluaciones estadísticas de rendimiento.

##### 1.3. Criterios de aceptación y condiciones de parada

Antes de aplicar el cambio se establecieron los siguientes controles:

| ID | Criterio de aceptación |
|---|---|
| CA-I01 | La configuración de Terraform debe ser válida. |
| CA-I02 | El plan debe identificar el cambio esperado de MODEL_ID. |
| CA-I03 | La actualización debe realizarse in-place. |
| CA-I04 | No deben crearse recursos adicionales. |
| CA-I05 | No deben eliminarse recursos existentes. |
| CA-I06 | No deben reemplazarse el bucket S3 ni la distribución CloudFront. |
| CA-I07 | No deben reportarse modificaciones inesperadas de IAM. |
| CA-I08 | No debe modificarse el código fuente de Lambda. |
| CA-I09 | El modelo desplegado debe coincidir con el configurado. |
| CA-I10 | La aplicación debe generar una respuesta a la pregunta original. |
| CA-I11 | La respuesta debe ser pertinente, comprensible y conceptualmente correcta. |
| CA-I12 | La respuesta debe estar en español y contener un máximo de 100 palabras. |
| CA-I13 | Los registros deben permitir identificar el modelo, los tokens y la duración. |
| CA-I14 | El mecanismo de fallback debe continuar funcionando ante la restricción observada. |
| CA-I15 | Debe ser posible restaurar el modelo original. |
| CA-I16 | La aplicación debe funcionar después del rollback. |
| CA-I17 | Terraform no debe detectar cambios pendientes después de la restauración. |
| CA-I18 | No deben quedar modificaciones accidentales en los archivos versionados. |

Condiciones de parada:

- Eliminación o reemplazo inesperado de recursos.
- Reemplazo del bucket S3.
- Reemplazo de la distribución CloudFront.
- Cambios inesperados de permisos.
- Modificaciones fuera del alcance establecido.
- Errores de validación o planificación.
- Inconsistencia entre el modelo esperado y el modelo configurado.
- Fallos funcionales que requieran diagnóstico antes de continuar.

El plan fue revisado manualmente antes de autorizar su aplicación.

#### 2. Diferencias en el plan (línea final y recursos)

##### 2.1. Verificación inicial

Antes de modificar la configuración se comprobó el estado del repositorio:

```bash
git status --short --branch
```

Resultado:

```text
## lec07...origin/lec07
```

Se verificó el modelo configurado efectivamente en AWS:

```bash
aws lambda get-function-configuration \
  --function-name "$(terraform output -raw chat_lambda_function_name)" \
  --query 'Environment.Variables.MODEL_ID' \
  --output text
```

Resultado:

```text
us.amazon.nova-lite-v1:0
```

Se comprobó la configuración local:

```text
21:model_id = "us.amazon.nova-lite-v1:0"
```

Después de modificar `terraform.tfvars`, se obtuvo:

```text
21:# model_id = "us.amazon.nova-lite-v1:0"
22:model_id = "us.amazon.nova-micro-v1:0"
```

Se ejecutó la validación estática:

```bash
terraform validate
```

Resultado:

```text
Success! The configuration is valid.
```

La validación confirma la consistencia sintáctica y estructural de la configuración, pero no garantiza por sí sola los permisos efectivos ni el funcionamiento de la aplicación.

##### 2.2. Generación del plan

Desde el directorio `simplechat/terraform` se ejecutó:

```bash
terraform plan -out=day7.tfplan
```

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

##### 2.3. Análisis de impacto

| Indicador | Resultado |
|---|---|
| Recursos agregados | 0 |
| Recursos modificados | 1 |
| Recursos eliminados | 0 |
| Recurso afectado | aws_lambda_function.chat |
| Tipo de actualización | In-place |
| Variable modificada | MODEL_ID |
| Atributos sin cambios ocultos | 32 |
| Elementos de entorno sin cambios ocultos | 1 |
| Bloques sin cambios ocultos | 3 |
| Cambio de source_code_hash reportado | No |
| Reemplazo de S3 | No |
| Reemplazo de CloudFront | No |
| Cambios de IAM reportados | No |
| Cambios de Cognito reportados | No |
| Cambios de API Gateway reportados | No |
| Actualización del output model_id | Sí |

El cambio afectó exclusivamente la configuración del modelo de Lambda según el plan presentado.

Esto demuestra la utilidad de Infrastructure as Code para identificar el alcance de una modificación antes de aplicarla.

No se activaron las condiciones de parada.

**Decisión del Quality Gate previo al despliegue: GO.**

##### 2.4. Aplicación del plan

Después de revisar el plan, se ejecutó:

```bash
terraform apply day7.tfplan
```

##### EVI-I02 — Resultado del despliegue

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

Outputs:
aws_region = "us-east-1"
chat_lambda_function_name = "simplechat-chat"
model_id = "us.amazon.nova-micro-v1:0"
```

Se omitieron los outputs que contienen identificadores y datos del entorno.

##### 2.5. Comparación entre plan y apply

| Operación | Plan | Apply | Estado |
|---|---:|---:|---|
| Creación | 0 | 0 | PASS |
| Modificación | 1 | 1 | PASS |
| Eliminación | 0 | 0 | PASS |

La ejecución coincidió con el impacto previamente aprobado.

##### 2.6. Verificación efectiva del despliegue

Se consultó directamente la configuración de Lambda:

```bash
aws lambda get-function-configuration \
  --function-name "$(terraform output -raw chat_lambda_function_name)" \
  --query 'Environment.Variables.MODEL_ID' \
  --output text
```

Resultado:

```text
us.amazon.nova-micro-v1:0
```

| Fuente | Modelo confirmado |
|---|---|
| terraform.tfvars | Nova Micro |
| Terraform Plan | Nova Micro |
| Terraform Apply | Nova Micro |
| Configuración efectiva de Lambda | Nova Micro |

Resultado: PASS.

#### 3. Resultados de la misma pregunta antes y después

##### 3.1. Diseño de la prueba comparativa

Se reutilizó la pregunta ejecutada durante la práctica y utilizada como línea base del nivel Básico.

Pregunta:

> Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

Se utilizaron conversaciones sin historial previo, verificadas mediante los payloads registrados en CloudWatch.

Los parámetros de inferencia permanecieron constantes:

```json
{
  "maxTokens": 512,
  "stopSequences": [],
  "temperature": 0.7,
  "topP": 0.9
}
```

El único cambio declarativo intencional fue el modelo.

Las condiciones externas del servicio, los tiempos de inicialización y la disponibilidad de Bedrock no se controlaron experimentalmente.

##### 3.2. Respuesta original — Nova Lite

Modelo:

```text
us.amazon.nova-lite-v1:0
```

Fecha y hora de ejecución:

```text
2026-12-06 17:47:50.388 UTC
```

Respuesta obtenida:

> La inteligencia artificial es una rama de la informática que se centra en la creación de sistemas capaces de realizar tareas que requieren inteligencia humana. La diferencia entre inteligencia artificial y machine learning es que la primera es un campo amplio que abarca muchas técnicas, mientras que el segundo se refiere a un enfoque específico que implica el uso de algoritmos para que los sistemas aprendan de los datos. En resumen, el machine learning es una técnica dentro del campo de la inteligencia artificial.

Métricas de referencia obtenidas durante la práctica:

```json
{
  "inputTokens": 31,
  "outputTokens": 94,
  "totalTokens": 125,
  "cacheReadInputTokenCount": 0,
  "cacheWriteInputTokenCount": 0
}
```

```text
Duration: 5758.99 ms
Billed Duration: 6104 ms
Memory Size: 128 MB
Max Memory Used: 92 MB
Init Duration: 344.59 ms
```

Resultado funcional: PASS.

Esta ejecución se reutilizó como línea base y no se contabilizó nuevamente como una consulta de Implementación.

##### 3.3. EVI-I03 — Respuesta después del cambio a Nova Micro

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

##### 3.4. EVI-I04 — Registros de Nova Micro

Comando utilizado:

```bash
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 15m
```

Registros de CloudWatch, con identificadores censurados:

```text
2026-12-06T19:19:40.039000+00:00 [LOG_STREAM] INIT_START Runtime Version: python:3.14.mainline.v118 Runtime Version ARN: [RUNTIME_ARN]

2026-12-06T19:19:40.329000+00:00 [LOG_STREAM] START RequestId: [REQUEST_ID] Version: $LATEST

2026-12-06T19:19:42.103000+00:00 [LOG_STREAM] Initialized Bedrock client in region: us-east-1

2026-12-06T19:19:42.103000+00:00 [LOG_STREAM] Processing message: Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

2026-12-06T19:19:42.103000+00:00 [LOG_STREAM] Using model: us.amazon.nova-micro-v1:0

2026-12-06T19:19:42.103000+00:00 [LOG_STREAM] Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras."}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}

2026-12-06T19:19:44.117000+00:00 [LOG_STREAM] This account cannot use Bedrock yet: ThrottlingException

2026-12-06T19:19:44.117000+00:00 [LOG_STREAM] Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock

2026-12-06T19:19:45.781000+00:00 [LOG_STREAM] Bedrock response: {"output": {"message": {"content": [{"text": "La inteligencia artificial (IA) es el campo de la informática que busca crear sistemas que ejecuten tareas que requieren inteligencia humana. El machine learning (ML) es una rama de la IA que se enfoca en el desarrollo de algoritmos que permiten a los sistemas aprender y mejorar sus rendimientos en tareas específicas sin ser programados explícitamente. En resumen, la IA es el conjunto amplio, y el ML es una técnica específica para lograrla."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 31, "outputTokens": 90, "totalTokens": 121, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

2026-12-06T19:19:45.783000+00:00 [LOG_STREAM] END RequestId: [REQUEST_ID]

2026-12-06T19:19:45.783000+00:00 [LOG_STREAM] REPORT RequestId: [REQUEST_ID] Duration: 5454.29 ms Billed Duration: 5741 ms Memory Size: 128 MB Max Memory Used: 92 MB Init Duration: 286.05 ms
```

Los registros confirman:

- Uso efectivo de Nova Micro durante la solicitud.
- Conservación de la pregunta original.
- Ausencia de historial previo en el payload.
- Conservación de los parámetros de inferencia.
- Persistencia de la restricción de acceso directo a Bedrock.
- Activación del mecanismo de fallback.
- Generación exitosa de la respuesta.
- Registro de tokens de entrada y salida.
- Finalización mediante `end_turn`.
- Disponibilidad de métricas de ejecución y memoria.

##### 3.5. Comparación cualitativa

Se aplicó una evaluación basada en criterios de aceptación funcionales y semánticos, con apoyo de IA.

| Criterio | Nova Lite | Nova Micro |
|---|---|---|
| Generación de respuesta | PASS | PASS |
| Pertinencia respecto a la pregunta | PASS | PASS |
| Exactitud conceptual | PASS | PASS |
| Diferenciación entre IA y ML | PASS | PASS |
| Claridad y coherencia | PASS | PASS |
| Respuesta en español | PASS | PASS |
| Máximo de 100 palabras | PASS | PASS |
| Ausencia de errores visibles | PASS | PASS |

Ambos modelos identificaron correctamente el machine learning como una técnica o rama de la inteligencia artificial.

Nova Lite destacó explícitamente el aprendizaje a partir de los datos.

Nova Micro destacó el aprendizaje sin necesidad de programar explícitamente el comportamiento específico.

No se identificaron alucinaciones factuales en las respuestas evaluadas.

La evaluación corresponde a un caso de uso introductorio de generación de texto. No constituye una evaluación humana independiente, una medición de factualidad general ni una demostración de equivalencia entre los modelos para otros casos de uso.

##### 3.6. Comparación cuantitativa inicial

| Indicador | Nova Lite | Nova Micro | Variación |
|---|---:|---:|---:|
| Tokens de entrada | 31 | 31 | 0% |
| Tokens de salida | 94 | 90 | -4.26% |
| Tokens totales | 125 | 121 | -3.20% |
| Duration (ms) | 5758.99 | 5454.29 | -5.29% |
| Billed Duration (ms) | 6104 | 5741 | -5.95% |
| Init Duration (ms) | 344.59 | 286.05 | -16.99% |
| Memory Size (MB) | 128 | 128 | 0% |
| Max Memory Used (MB) | 92 | 92 | 0% |
| Utilización de memoria | 71.88% | 71.88% | 0 pp |
| Cache Read Tokens | 0 | 0 | Sin cambios |
| Cache Write Tokens | 0 | 0 | Sin cambios |
| stopReason | end_turn | end_turn | Sin cambios |
| Cold Start | Sí | Sí | Sin cambios |
| Fallback | Exitoso | Exitoso | Sin cambios |

En esta comparación inicial, Nova Micro presentó un menor consumo de tokens y una menor duración de ejecución.

Sin embargo, las diferencias observadas no pueden atribuirse exclusivamente al modelo debido a la variabilidad de las condiciones de ejecución de Lambda y Bedrock.

##### 3.7. Análisis de latencia

Se calcularon intervalos aproximados utilizando las marcas temporales de CloudWatch.

| Etapa | Nova Lite (ms) | Nova Micro (ms) |
|---|---:|---:|
| Preparación e inicialización del cliente | 1819 | 1774 |
| Intento inicial fallido de Bedrock | 2267 | 2014 |
| Fallback hasta respuesta exitosa | 1670 | 1664 |
| Finalización | 3 | 2 |

La reducción de 253 ms en el intento inicial fallido explica una parte importante de la diferencia observada en la duración total.

El intervalo comprendido entre la activación del fallback y la respuesta fue prácticamente equivalente.

Estos intervalos no representan exclusivamente la latencia de inferencia del modelo, ya que incluyen operaciones adicionales del backend.

Tampoco corresponden a la latencia End-to-End percibida por el usuario, porque no incluyen una medición completa desde el navegador.

##### 3.8. Análisis de resiliencia y manejo de fallos

En ambas ejecuciones se observó:

```text
This account cannot use Bedrock yet: ThrottlingException
```

Posteriormente se activó:

```text
Switching to the shared Bedrock role (temporary, for lecture 7)
```

El cambio de modelo no eliminó la restricción de acceso directo a Bedrock.

No obstante, el mecanismo de recuperación permitió completar satisfactoriamente ambas solicitudes.

| Control | Nova Lite | Nova Micro |
|---|---|---|
| Detección de ThrottlingException | PASS | PASS |
| Activación del fallback | PASS | PASS |
| Uso del rol compartido | PASS | PASS |
| Recuperación de la solicitud | PASS | PASS |
| Generación de respuesta | PASS | PASS |

La restricción de acceso directo se considera una dependencia externa previamente identificada y mitigada mediante el mecanismo proporcionado por el curso.

No se identificó un nuevo defecto funcional de la aplicación asociado al cambio de modelo.

Riesgos identificados:

- Dependencia de un rol compartido temporal.
- Posible agotamiento de las cuotas compartidas.
- Incremento de latencia debido al intento inicial fallido.
- Dependencia de permisos externos a la cuenta de despliegue.
- Posible indisponibilidad futura del mecanismo de recuperación.

No se verificó la cuota exacta disponible ni se realizó una prueba de agotamiento de cuota.

Tampoco se verificó la reutilización del cliente Bedrock en una instancia Lambda caliente.

##### 3.9. Comparación de costes de inferencia

Se mantuvo el escenario de uso definido en el nivel Básico:

- Usuarios: 100.
- Preguntas por usuario al día: 10.
- Días de actividad mensual: 20.
- Solicitudes mensuales estimadas: 20 000.

Fórmula:

```text
Solicitudes mensuales = usuarios × preguntas diarias × días

100 × 10 × 20 = 20 000
```

Tarifas de referencia utilizadas:

| Modelo | USD por millón de tokens de entrada | USD por millón de tokens de salida |
|---|---:|---:|
| Nova Lite | 0.060 | 0.240 |
| Nova Micro | 0.035 | 0.140 |

Referencia para consultar las tarifas:

https://aws.amazon.com/bedrock/pricing/

Las tarifas se utilizaron como valores de referencia para el ejercicio. No se verificó independientemente su vigencia exacta durante esta ejecución ni se consultaron cargos reales de facturación.

###### Coste estimado por solicitud

Nova Lite:

```text
Coste de entrada = (31 × 0.060) / 1 000 000
Coste de entrada = USD 0.00000186

Coste de salida = (94 × 0.240) / 1 000 000
Coste de salida = USD 0.00002256

Coste total = USD 0.00002442
```

Nova Micro:

```text
Coste de entrada = (31 × 0.035) / 1 000 000
Coste de entrada = USD 0.000001085

Coste de salida = (90 × 0.140) / 1 000 000
Coste de salida = USD 0.00001260

Coste total = USD 0.000013685
```

###### Proyección mensual

| Indicador | Nova Lite | Nova Micro |
|---|---:|---:|
| Solicitudes mensuales | 20 000 | 20 000 |
| Tokens mensuales de entrada | 620 000 | 620 000 |
| Tokens mensuales de salida | 1 880 000 | 1 800 000 |
| Tokens mensuales totales | 2 500 000 | 2 420 000 |
| Coste mensual de entrada (USD) | 0.0372 | 0.0217 |
| Coste mensual de salida (USD) | 0.4512 | 0.2520 |
| Coste mensual de inferencia (USD) | 0.4884 | 0.2737 |

Ahorro mensual estimado de inferencia:

```text
0.4884 - 0.2737 = USD 0.2147
```

Reducción porcentual:

```text
((0.4884 - 0.2737) / 0.4884) × 100 = 43.96%
```

Nova Micro presentó una reducción estimada del coste de inferencia del 43.96% para las muestras iniciales evaluadas.

La reducción se explica principalmente por la diferencia de tarifas unitarias y, en menor medida, por la cantidad de tokens de salida.

##### 3.10. Comparación de costes de ejecución Lambda

Supuestos:

- Arquitectura de referencia: x86.
- Memoria: 128 MB, equivalente a 0.125 GB.
- Solicitudes mensuales: 20 000.
- Tarifa de referencia: USD 0.0000166667 por GB-segundo.
- Tarifa de solicitudes: USD 0.20 por millón.

No se verificó independientemente la arquitectura efectiva de Lambda para esta estimación.

Nova Lite:

```text
Duración facturada = 6.104 segundos

GB-segundos mensuales =
0.125 × 6.104 × 20 000 = 15 260

Coste de ejecución =
15 260 × 0.0000166667 = USD 0.25433

Coste de solicitudes =
20 000 × 0.20 / 1 000 000 = USD 0.004

Coste mensual Lambda = USD 0.25833
```

Nova Micro:

```text
Duración facturada = 5.741 segundos

GB-segundos mensuales =
0.125 × 5.741 × 20 000 = 14 352.5

Coste de ejecución =
14 352.5 × 0.0000166667 = USD 0.23921

Coste de solicitudes =
20 000 × 0.20 / 1 000 000 = USD 0.004

Coste mensual Lambda = USD 0.24321
```

##### 3.11. Proyección de costes operativos totales

Se conservaron los supuestos de infraestructura definidos durante el nivel Básico.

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

```text
Ahorro mensual aproximado:

2.43396 - 2.20414 = USD 0.22982

Reducción del coste operativo:

(0.22982 / 2.43396) × 100 = 9.44%
```

| Indicador | Nova Lite | Nova Micro |
|---|---:|---:|
| Coste mensual bruto aproximado | USD 2.4339 | USD 2.2041 |
| Coste anual bruto aproximado | USD 29.21 | USD 26.45 |
| Ahorro mensual estimado | - | USD 0.23 |
| Ahorro anual estimado | - | USD 2.76 |

La diferencia entre los valores mostrados con cuatro o cinco decimales corresponde al redondeo utilizado en las estimaciones.

El ahorro estimado de inferencia del 43.96% se traduce en una reducción aproximada del 9.44% del coste operativo total bajo los supuestos utilizados.

Este resultado demuestra que la optimización de un LLM debe analizarse considerando todos los componentes de la arquitectura.

Limitaciones de la estimación:

- No corresponde a una factura real de AWS.
- Se extrapolaron muestras individuales a un escenario mensual hipotético.
- No se modeló la variación de longitud del historial de conversación.
- Se asumió una duración facturada constante por modelo.
- No se estimó una distribución real de cold starts y warm starts.
- No se verificaron descuentos efectivos de Lambda, Cognito u otros servicios.
- El coste bruto de Cognito es hipotético antes de considerar su franquicia gratuita aplicable.
- No se verificó la atribución de costes entre la cuenta propia y la cuenta del rol compartido.
- No se incluyeron exhaustivamente todos los costes del bucket de estado, solicitudes OPTIONS ni transferencias adicionales.
- Los precios y supuestos deben revisarse antes de utilizar la estimación para producción.

##### 3.12. Decisión posterior a la implementación

Nova Micro cumplió los criterios funcionales del caso evaluado.

Presentó una ventaja económica estimada para esta tarea de generación de texto.

Sin embargo, no existe evidencia suficiente para establecer una superioridad general de rendimiento o calidad respecto a Nova Lite.

La decisión fue ejecutar el rollback previsto por las instrucciones del Homework, independientemente del resultado satisfactorio de Nova Micro.

El objetivo era recuperar la línea base requerida para los niveles avanzados.

#### 4. Reversión y resultado

##### 4.1. Preparación del rollback

Se restauró manualmente el archivo:

`simplechat/terraform/terraform.tfvars`

Configuración restaurada:

```hcl
model_id = "us.amazon.nova-lite-v1:0"
#model_id = "us.amazon.nova-micro-v1:0"
```

Se verificó mediante:

```bash
grep -nE '^[[:space:]]*#?[[:space:]]*model_id[[:space:]]*=' terraform.tfvars
```

Resultado:

```text
21:model_id = "us.amazon.nova-lite-v1:0"
22:#model_id = "us.amazon.nova-micro-v1:0"
```

Se restauró el valor funcional original de `model_id`.

La ausencia de un espacio después del carácter de comentario no afecta su interpretación por Terraform.

No fue necesario revertir archivos versionados porque el cambio se realizó exclusivamente en el archivo local `terraform.tfvars`, excluido del control de versiones.

##### 4.2. Generación del plan de rollback

Se ejecutó:

```bash
terraform plan -out=day7.tfplan
```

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

##### 4.3. Comparación de los planes

| Criterio | Implementación | Rollback |
|---|---|---|
| Modelo inicial | Nova Lite | Nova Micro |
| Modelo destino | Nova Micro | Nova Lite |
| Recurso afectado | aws_lambda_function.chat | aws_lambda_function.chat |
| Tipo de actualización | In-place | In-place |
| Recursos agregados | 0 | 0 |
| Recursos modificados | 1 | 1 |
| Recursos eliminados | 0 | 0 |
| Atributos sin cambios ocultos | 32 | 32 |
| Elementos de entorno sin cambios ocultos | 1 | 1 |
| Bloques sin cambios ocultos | 3 | 3 |
| Actualización del output | Sí | Sí |
| Reemplazo de S3 | No | No |
| Reemplazo de CloudFront | No | No |
| Cambios inesperados de IAM reportados | No | No |
| Plan guardado | day7.tfplan | day7.tfplan |

El rollback presentó un impacto simétrico respecto al despliegue inicial.

El archivo de plan anterior fue sustituido por el nuevo plan de rollback. La evidencia textual de ambos planes se conservó por separado.

##### 4.4. Quality Gate previo al rollback

| Control | Resultado |
|---|---|
| Configuración original restaurada | PASS |
| Cambio inverso de MODEL_ID identificado | PASS |
| Impacto limitado a Lambda | PASS |
| Sin creación de recursos | PASS |
| Sin eliminación de recursos | PASS |
| Sin reemplazos inesperados | PASS |
| Plan de rollback guardado | PASS |

Decisión: GO.

##### 4.5. Aplicación del rollback

Se ejecutó:

```bash
terraform apply day7.tfplan
```

##### EVI-I06 — Resultado de ejecución del rollback

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

Outputs:
aws_region = "us-east-1"
chat_lambda_function_name = "simplechat-chat"
model_id = "us.amazon.nova-lite-v1:0"
```

Se omitieron los outputs que contienen identificadores y datos del entorno.

La ejecución coincidió con el plan previamente revisado.

##### 4.6. Verificación efectiva en AWS

Se ejecutó:

```bash
aws lambda get-function-configuration \
  --function-name "$(terraform output -raw chat_lambda_function_name)" \
  --query 'Environment.Variables.MODEL_ID' \
  --output text
```

Resultado:

```text
us.amazon.nova-lite-v1:0
```

| Fuente de verificación | Modelo | Estado |
|---|---|---|
| terraform.tfvars | Nova Lite | PASS |
| Terraform Plan | Nova Lite | PASS |
| Terraform Apply | Nova Lite | PASS |
| Configuración efectiva de Lambda | Nova Lite | PASS |

##### 4.7. EVI-I07 — Validación funcional posterior al rollback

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

##### 4.8. EVI-I08 — Registros posteriores al rollback

Se ejecutó:

```bash
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 15m
```

Registros de CloudWatch, con identificadores censurados:

```text
2026-12-06T19:39:19.449000+00:00 [LOG_STREAM] INIT_START Runtime Version: python:3.14.mainline.v118 Runtime Version ARN: [RUNTIME_ARN]

2026-12-06T19:39:19.779000+00:00 [LOG_STREAM] START RequestId: [REQUEST_ID] Version: $LATEST

2026-12-06T19:39:22.047000+00:00 [LOG_STREAM] Initialized Bedrock client in region: us-east-1

2026-12-06T19:39:22.047000+00:00 [LOG_STREAM] Processing message: Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras.

2026-12-06T19:39:22.047000+00:00 [LOG_STREAM] Using model: us.amazon.nova-lite-v1:0

2026-12-06T19:39:22.047000+00:00 [LOG_STREAM] Calling Bedrock invoke_model API with payload: {"messages": [{"role": "user", "content": [{"text": "Explica qué es la inteligencia artificial y cuál es la diferencia entre inteligencia artificial y machine learning. Responde en un máximo de 100 palabras."}]}], "inferenceConfig": {"maxTokens": 512, "stopSequences": [], "temperature": 0.7, "topP": 0.9}}

2026-12-06T19:39:23.442000+00:00 [LOG_STREAM] This account cannot use Bedrock yet: ThrottlingException

2026-12-06T19:39:23.442000+00:00 [LOG_STREAM] Switching to the shared Bedrock role (temporary, for lecture 7): arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock

2026-12-06T19:39:25.165000+00:00 [LOG_STREAM] Bedrock response: {"output": {"message": {"content": [{"text": "La inteligencia artificial (IA) es la capacidad de los sistemas informáticos para imitar el comportamiento humano y resolver problemas de manera inteligente. La IA incluye el aprendizaje automático (machine learning), que es una técnica que permite a los sistemas aprender de los datos y mejorar su rendimiento sin necesidad de programación específica. En resumen, la IA es un campo amplio que abarca varias tecnologías, mientras que el aprendizaje automático es una de ellas."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 31, "outputTokens": 85, "totalTokens": 116, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

2026-12-06T19:39:25.168000+00:00 [LOG_STREAM] END RequestId: [REQUEST_ID]

2026-12-06T19:39:25.168000+00:00 [LOG_STREAM] REPORT RequestId: [REQUEST_ID] Duration: 5388.66 ms Billed Duration: 5716 ms Memory Size: 128 MB Max Memory Used: 92 MB Init Duration: 326.40 ms
```

Los registros confirman la recuperación efectiva del modelo original y la continuidad del mecanismo de fallback.

##### 4.9. Comparación consolidada de las tres ejecuciones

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

Representación del consumo de tokens:

```text
Nova Lite inicial      125 | #########################
Nova Micro             121 | ########################
Nova Lite restaurado   116 | #######################
```

Representación aproximada de la duración Lambda:

```text
Nova Lite inicial      5758.99 ms | #############################
Nova Micro             5454.29 ms | ###########################
Nova Lite restaurado   5388.66 ms | ###########################
```

##### 4.10. Variabilidad del mismo modelo

Las dos ejecuciones de Nova Lite utilizaron la misma pregunta y los mismos parámetros de inferencia.

Sin embargo, produjeron respuestas diferentes, manteniendo el cumplimiento de los criterios funcionales.

| Indicador | Nova Lite inicial | Nova Lite restaurado | Variación |
|---|---:|---:|---:|
| Tokens de entrada | 31 | 31 | 0% |
| Tokens de salida | 94 | 85 | -9.57% |
| Tokens totales | 125 | 116 | -7.20% |
| Duration (ms) | 5758.99 | 5388.66 | -6.43% |
| Billed Duration (ms) | 6104 | 5716 | -6.36% |
| Init Duration (ms) | 344.59 | 326.40 | -5.28% |

La segunda ejecución de Nova Lite fue incluso más rápida que la ejecución de Nova Micro.

Este resultado refuerza la importancia de no establecer conclusiones generales de rendimiento a partir de una única muestra.

Las diferencias textuales son consistentes con el comportamiento no determinista de los LLM y con el uso de una temperatura de 0.7.

No se puede atribuir la variabilidad exclusivamente a la temperatura porque también existen otros factores de ejecución no controlados.

##### 4.11. Análisis consolidado de tiempos

| Etapa | Lite inicial (ms) | Micro (ms) | Lite restaurado (ms) |
|---|---:|---:|---:|
| Preparación del cliente | 1819 | 1774 | 2268 |
| Intento inicial fallido | 2267 | 2014 | 1395 |
| Fallback hasta respuesta | 1670 | 1664 | 1723 |
| Finalización | 3 | 2 | 3 |

Los intervalos fueron calculados a partir de las marcas temporales de los registros.

Las pequeñas diferencias respecto a `Duration` corresponden a la precisión y al redondeo de las marcas temporales.

El intento inicial fallido presentó una variación importante entre las tres ejecuciones.

La duración del fallback exitoso se mantuvo relativamente estable.

Los resultados demuestran la necesidad de separar:

- Inicialización de Lambda.
- Preparación del cliente.
- Intentos fallidos.
- Recuperación mediante fallback.
- Inferencia del modelo.
- Finalización del procesamiento.

Los registros disponibles permiten aproximar algunos de estos intervalos, pero no aislar completamente el tiempo puro de inferencia.

##### 4.12. Coste de la ejecución posterior al rollback

Aplicando las mismas tarifas de referencia de Nova Lite:

```text
Coste de entrada =
(31 × 0.060) / 1 000 000
= USD 0.00000186

Coste de salida =
(85 × 0.240) / 1 000 000
= USD 0.00002040

Coste estimado por solicitud =
USD 0.00002226
```

Proyección mensual hipotética:

```text
20 000 × 0.00002226 = USD 0.4452
```

| Ejecución | Tokens totales | Coste estimado por solicitud (USD) | Proyección mensual (USD) |
|---|---:|---:|---:|
| Nova Lite inicial | 125 | 0.000024420 | 0.4884 |
| Nova Micro | 121 | 0.000013685 | 0.2737 |
| Nova Lite restaurado | 116 | 0.000022260 | 0.4452 |

La diferencia de costes entre las dos ejecuciones de Nova Lite se debe a la cantidad de tokens de salida, manteniendo la misma tarifa de referencia.

El coste estimado de las tres inferencias exitosas fue:

```text
0.000024420 + 0.000013685 + 0.000022260
= USD 0.000060365
```

Este valor representa únicamente una estimación del coste de inferencia asociado a los tokens registrados en las respuestas exitosas.

No incluye otros componentes de infraestructura ni constituye un cargo real atribuido a la cuenta propia.

##### 4.13. EVI-I09 — Verificación de ausencia de Configuration Drift

Después del rollback se ejecutó:

```bash
terraform plan -detailed-exitcode; echo "Exit code: $?"
```

Resultado:

```text
No changes. Your infrastructure matches the configuration.

Terraform has compared your real infrastructure against your configuration and found no differences, so no changes are needed.
Exit code: 0
```

| Criterio | Resultado |
|---|---|
| Plan ejecutado correctamente | PASS |
| Sin creación pendiente de recursos | PASS |
| Sin modificación pendiente de recursos | PASS |
| Sin eliminación pendiente de recursos | PASS |
| Exit code 0 | PASS |

No se detectaron diferencias entre la infraestructura desplegada y la configuración declarativa administrada por Terraform.

La ausencia de drift se limita a los recursos y atributos contemplados en la configuración y evaluados por Terraform.

No representa una auditoría completa de todos los recursos existentes en la cuenta AWS.

##### 4.14. EVI-I10 — Verificación de integridad del repositorio

Se ejecutó:

```bash
git status --short --branch
```

Resultado:

```text
## lec07...origin/lec07
```

| Criterio | Resultado |
|---|---|
| Rama lec07 | PASS |
| Sin modificaciones pendientes en archivos versionados | PASS |
| Sin archivos no rastreados visibles | PASS |
| Sin divergencia reportada respecto a origin/lec07 | PASS |

No quedaron modificaciones accidentales visibles en los archivos versionados.

El estado limpio de Git no implica que no existan archivos ignorados, como `terraform.tfvars`, los planes guardados o archivos de trabajo de Terraform.

No fue necesario ejecutar comandos de restauración de archivos versionados.

##### 4.15. Resultado final del rollback

| Control | Estado |
|---|---|
| Restauración manual de terraform.tfvars | PASS |
| Verificación de configuración local | PASS |
| Generación del plan de rollback | PASS |
| Inspección del impacto | PASS |
| Aplicación del rollback | PASS |
| Verificación efectiva en AWS | PASS |
| Validación funcional | PASS |
| Verificación de CloudWatch | PASS |
| Verificación de ausencia de drift | PASS |
| Verificación de integridad de Git | PASS |

Resultado: rollback exitoso.

La aplicación quedó operativa con Amazon Nova Lite y preparada para continuar con los niveles avanzados.

No se midió el tiempo total de ejecución del rollback mediante un cronómetro o registros específicos de inicio y fin del apply.

#### 5. Validaciones de QA — Homework Implementación

##### 5.1. Matriz de trazabilidad

| ID | Categoría | Objetivo | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|---|
| TC-I01 | Configuration Management | Verificar línea base de Git | Rama lec07 limpia | Sin cambios pendientes | PASS |
| TC-I02 | Deployment | Verificar modelo efectivo inicial | Nova Lite | Nova Lite confirmado en AWS | PASS |
| TC-I03 | Configuration Management | Verificar configuración local inicial | Nova Lite activo | Valor original confirmado | PASS |
| TC-I04 | Change Management | Modificar exclusivamente model_id | Nova Micro seleccionado | Cambio realizado en tfvars | PASS |
| TC-I05 | Configuration Management | Verificar configuración modificada | Nova Micro activo y Lite comentado | Configuración esperada | PASS |
| TC-I06 | Static Validation | Validar Terraform | Configuración válida | Success! | PASS |
| TC-I07 | Infrastructure as Code | Generar plan de implementación | 0 add, 1 change, 0 destroy | Impacto esperado | PASS |
| TC-I08 | Secure Release | Inspeccionar alcance del plan | Solo actualización de MODEL_ID | Actualización in-place | PASS |
| TC-I09 | Deployment | Aplicar plan aprobado | 0 add, 1 change, 0 destroy | Apply exitoso | PASS |
| TC-I10 | Post-Deployment | Verificar modelo efectivo | Nova Micro | Confirmado mediante AWS CLI | PASS |
| TC-I11 | Functional / E2E | Generar respuesta con Nova Micro | Respuesta pertinente y válida | Respuesta satisfactoria | PASS con observaciones |
| TC-I12 | Observability | Verificar registros y métricas | Modelo, tokens y duración disponibles | Registros completos | PASS |
| TC-I13 | LLM Evaluation / FinOps | Comparar modelos | Comparación funcional y cuantitativa | Diferencias analizadas | PASS con observaciones |
| TC-I14 | Rollback | Restaurar configuración local | Nova Lite seleccionado | Cambio confirmado | PASS |
| TC-I15 | Configuration Management | Verificar configuración restaurada | Nova Lite activo | Configuración esperada | PASS |
| TC-I16 | Infrastructure as Code | Generar plan de rollback | 0 add, 1 change, 0 destroy | Impacto esperado | PASS |
| TC-I17 | Secure Release | Inspeccionar plan de rollback | Cambio inverso de MODEL_ID | Reversión simétrica | PASS |
| TC-I18 | Rollback | Aplicar plan de rollback | 0 add, 1 change, 0 destroy | Apply exitoso | PASS |
| TC-I19 | Post-Deployment | Verificar modelo restaurado | Nova Lite | Confirmado mediante AWS CLI | PASS |
| TC-I20 | Regression / E2E | Validar funcionamiento restaurado | Respuesta pertinente y válida | Respuesta satisfactoria | PASS con observaciones |
| TC-I21 | Observability | Verificar registros posteriores al rollback | Nova Lite, tokens y duración | Registros completos | PASS |
| TC-I22 | Configuration Drift | Verificar consistencia de infraestructura | Exit code 0 | No changes | PASS |
| TC-I23 | Repository Integrity | Verificar estado final de Git | Rama lec07 limpia | Sin cambios pendientes | PASS |

##### 5.2. Trazabilidad de evidencias

| Evidencia | Descripción | Casos relacionados |
|---|---|---|
| EVI-I01 | Plan completo del cambio a Nova Micro | TC-I07, TC-I08 |
| EVI-I02 | Resultado del apply de implementación | TC-I09 |
| EVI-I03 | Respuesta de Nova Micro en la interfaz | TC-I11 |
| EVI-I04 | Registros de Nova Micro en CloudWatch | TC-I12, TC-I13 |
| EVI-I05 | Plan completo de rollback | TC-I16, TC-I17 |
| EVI-I06 | Resultado del apply de rollback | TC-I18 |
| EVI-I07 | Respuesta posterior al rollback | TC-I20 |
| EVI-I08 | Registros posteriores al rollback | TC-I21 |
| EVI-I09 | Plan sin cambios y exit code 0 | TC-I22 |
| EVI-I10 | Estado final de Git | TC-I23 |

Los resultados de las verificaciones de configuración local y efectiva se encuentran registrados en los apartados correspondientes.

##### 5.3. Cobertura de criterios de aceptación

| Criterio | Casos relacionados | Estado |
|---|---|---|
| CA-I01 | TC-I06 | PASS |
| CA-I02 | TC-I07, TC-I08 | PASS |
| CA-I03 | TC-I08, TC-I17 | PASS |
| CA-I04 | TC-I07, TC-I09, TC-I16, TC-I18 | PASS |
| CA-I05 | TC-I07, TC-I09, TC-I16, TC-I18 | PASS |
| CA-I06 | TC-I08, TC-I17 | PASS |
| CA-I07 | TC-I08, TC-I17 | PASS |
| CA-I08 | TC-I08, TC-I17, TC-I23 | PASS |
| CA-I09 | TC-I10, TC-I12 | PASS |
| CA-I10 | TC-I11 | PASS |
| CA-I11 | TC-I11, TC-I13, TC-I20 | PASS |
| CA-I12 | TC-I11, TC-I20 | PASS |
| CA-I13 | TC-I12, TC-I21 | PASS |
| CA-I14 | TC-I12, TC-I21 | PASS |
| CA-I15 | TC-I14 a TC-I19 | PASS |
| CA-I16 | TC-I20, TC-I21 | PASS |
| CA-I17 | TC-I22 | PASS |
| CA-I18 | TC-I23 | PASS |

Cobertura de los criterios definidos para el alcance evaluado:

```text
18 / 18 × 100 = 100%
```

Este porcentaje representa la cobertura de los criterios definidos para este ejercicio y no la cobertura total de la aplicación.

##### 5.4. Quality Gates operativos

| Quality Gate | Controles principales | Decisión |
|---|---|---|
| Baseline Review | Configuración inicial y estado de Git | GO |
| Pre-Deployment Review | Validación estática, plan e impacto | GO |
| Post-Deployment Review | Configuración efectiva y funcionamiento | GO |
| Comparative Evaluation | Respuestas, métricas y limitaciones | GO |
| Pre-Rollback Review | Configuración restaurada y plan inverso | GO |
| Post-Rollback Review | Modelo efectivo, regresión y logs | GO |
| Infrastructure Consistency | Ausencia de drift detectado | GO |
| Repository Integrity | Estado final de Git | GO |

Los Quality Gates agrupan controles de los casos existentes y no se contabilizan como nuevas pruebas independientes.

Los Quality Gates de publicación de la documentación se ejecutarán por separado.

##### 5.5. Hallazgos y observaciones

| ID | Hallazgo | Clasificación |
|---|---|---|
| OBS-I01 | Línea base de Git sin modificaciones pendientes | Configuration Management |
| OBS-I02 | Modelo Nova Lite confirmado inicialmente en AWS | Deployment |
| OBS-I03 | Consistencia entre configuración local y efectiva | Configuration Management |
| OBS-I04 | Nova Micro disponible como alternativa en la configuración del curso | Model Selection |
| OBS-I05 | Conservación de Nova Lite como alternativa comentada durante el cambio | Rollback Preparation |
| OBS-I06 | Validación estática de Terraform exitosa | Static Validation |
| OBS-I07 | Impacto cuantitativo limitado a un recurso | Infrastructure as Code |
| OBS-I08 | Plan de implementación guardado antes de aplicar | Change Management |
| OBS-I09 | Cambio limitado a la configuración de Lambda | Deployment |
| OBS-I10 | Sin activación de condiciones de parada | Secure Release |
| OBS-I11 | Consistencia entre plan y apply | Deployment |
| OBS-I12 | Sin creación ni eliminación de recursos | Infrastructure as Code |
| OBS-I13 | Nova Micro confirmado en la configuración efectiva | Post-Deployment |
| OBS-I14 | Sin regresiones identificadas en el flujo funcional evaluado | Functional Testing |
| OBS-I15 | Respuesta conceptualmente satisfactoria de Nova Micro | LLM Evaluation |
| OBS-I16 | Modelo efectivo confirmado mediante CloudWatch | Observability |
| OBS-I17 | Fallback exitoso con Nova Micro | Resilience |
| OBS-I18 | Latencia afectada por el intento inicial fallido | Performance |
| OBS-I19 | Menor coste estimado de inferencia de Nova Micro | FinOps |
| OBS-I20 | Diferencia entre coste de inferencia y coste total | FinOps |
| OBS-I21 | Misma utilización de memoria en ambas muestras iniciales | Resource Utilization |
| OBS-I22 | Sin utilización de caché en las muestras iniciales | Observability |
| OBS-I23 | Parámetros de inferencia equivalentes | Experimental Control |
| OBS-I24 | Una única muestra inicial por modelo | Methodological Limitation |
| OBS-I25 | Persistencia de la dependencia del rol compartido | Operational Risk |
| OBS-I26 | Restauración manual de terraform.tfvars | Rollback |
| OBS-I27 | Valor funcional original de model_id restaurado | Configuration Management |
| OBS-I28 | Plan de rollback generado y guardado | Infrastructure as Code |
| OBS-I29 | Cambio inverso de MODEL_ID identificado | Rollback |
| OBS-I30 | Sin modificaciones de código fuente reportadas en el plan | Change Management |
| OBS-I31 | Sin reemplazo de S3 ni CloudFront | Secure Release |
| OBS-I32 | Sin activación de condiciones de parada durante el rollback | Secure Release |
| OBS-I33 | Consistencia entre plan y apply del rollback | Deployment |
| OBS-I34 | Restauración sin creación ni eliminación de recursos | Infrastructure as Code |
| OBS-I35 | Nova Lite confirmado en la configuración efectiva | Post-Deployment |
| OBS-I36 | Recuperación funcional exitosa | Regression Testing |
| OBS-I37 | Respuestas diferentes del mismo modelo ante la misma entrada | LLM Behavior |
| OBS-I38 | Sin regresiones identificadas en el flujo posterior al rollback | Regression Testing |
| OBS-I39 | Nova Lite confirmado durante la inferencia posterior al rollback | Observability |
| OBS-I40 | Fallback exitoso en las tres ejecuciones | Resilience |
| OBS-I41 | Variabilidad de tokens con el mismo modelo y prompt | LLM Behavior |
| OBS-I42 | Variabilidad de latencia entre ejecuciones del mismo modelo | Performance |
| OBS-I43 | Cold start identificado en las tres ejecuciones | Serverless |
| OBS-I44 | Memoria utilizada estable en 92 MB | Resource Utilization |
| OBS-I45 | Recuperación funcional y técnica confirmada | Rollback |
| OBS-I46 | Evidencia insuficiente para establecer superioridad de rendimiento | Methodological Limitation |
| OBS-I47 | Sin diferencias detectadas por Terraform | Configuration Drift |
| OBS-I48 | Línea base declarativa de Nova Lite restablecida | Configuration Management |
| OBS-I49 | Criterios técnicos y funcionales de rollback cumplidos | Rollback |
| OBS-I50 | Sin acciones adicionales de reconciliación requeridas | Infrastructure as Code |
| OBS-I51 | Sin modificaciones accidentales visibles en archivos versionados | Repository Integrity |
| OBS-I52 | Integridad del repositorio conservada | Repository Integrity |

Las observaciones representan resultados, riesgos, limitaciones y oportunidades de mejora.

No deben interpretarse como 52 defectos de software.

##### 5.6. Riesgos y oportunidades de mejora

| ID | Riesgo u oportunidad | Impacto potencial | Recomendación |
|---|---|---|---|
| R-I01 | Dependencia del rol compartido temporal | Indisponibilidad futura | Validar acceso propio a Bedrock antes de producción |
| R-I02 | Restricciones de cuota | Fallos de inferencia o incremento de latencia | Revisar cuotas y capacidad disponible |
| R-I03 | Intento inicial fallido antes del fallback | Latencia adicional | Evaluar una estrategia de recuperación adecuada al entorno |
| R-I04 | Muestras limitadas | Conclusiones de rendimiento no representativas | Diseñar un benchmark controlado |
| R-I05 | Registro completo de prompts y respuestas | Exposición de información sensible | Aplicar redacción y minimización de logs |
| R-I06 | Estimaciones basadas en muestras individuales | Desviación del coste real | Utilizar métricas representativas de producción |
| R-I07 | Ausencia de pruebas de concurrencia | Capacidad máxima desconocida | Evaluar carga dentro de límites autorizados |
| R-I08 | Ausencia de pruebas warm start | Comportamiento de reutilización desconocido | Comparar ejecuciones frías y calientes |
| R-I09 | Permisos amplios de Bedrock identificados en la práctica | Riesgo de acceso y consumo no previsto | Evaluar restricciones de mínimo privilegio |
| R-I10 | Archivos de configuración y planes ignorados por Git | Exposición accidental de datos locales | Mantener exclusiones y controles de publicación |

No se realizaron modificaciones adicionales para resolver estos riesgos porque estaban fuera del alcance del cambio controlado.

#### 6. Relación con los contenidos teóricos

##### 6.1. Part 1 — Application Delivery

Se verificó que un cambio de configuración puede propagarse hasta una aplicación desplegada y ser comprobado mediante una prueba funcional.

Se aplicaron conceptos de:

- Application Delivery.
- Deployment Verification.
- End-to-End Testing.
- Regression Testing.
- Change Management.

La validación no se limitó a comprobar que Terraform ejecutó correctamente el cambio.

También se verificó que la aplicación generó una respuesta satisfactoria utilizando el modelo configurado.

##### 6.2. Part 2 — Deployment

Se evaluó el comportamiento de una arquitectura serverless basada en servicios administrados de AWS.

El cambio de modelo no requirió modificar la interfaz, API Gateway, Cognito, S3 ni CloudFront según el plan observado.

La separación de componentes permitió modificar el modelo utilizado por Lambda sin reemplazar otros recursos.

Se aplicaron conceptos de:

- Serverless Computing.
- Managed Services.
- Infrastructure Configuration.
- Separación de responsabilidades.
- Cold Start.
- Resource Utilization.

##### 6.3. Part 3 — LLM Characteristics

Se analizaron:

- Tokens de entrada.
- Tokens de salida.
- Parámetros de inferencia.
- Variabilidad de respuestas.
- Latencia.
- Cuotas del proveedor.
- Caché.
- Manejo del historial de conversación.

Las tres ejecuciones conservaron 31 tokens de entrada.

Los tokens de salida variaron entre 85 y 94.

Esto demuestra que mantener la misma entrada no garantiza una salida textual idéntica ni una cantidad constante de tokens.

La evaluación debe basarse en criterios funcionales y semánticos, además de métricas cuantitativas.

No se ejecutaron pruebas de concurrencia ni se estimó capacidad máxima a partir de estas tres solicitudes.

##### 6.4. Part 4 — Secure Releases and Changes

Se aplicaron los conceptos de:

- Infrastructure as Code.
- Configuration Management.
- Plan Review.
- Quality Gates.
- Human-in-the-Loop.
- Controlled Deployment.
- Rollback.
- Configuration Drift.

Se utilizó el flujo:

```text
Verificar línea base
        |
        v
Modificar configuración
        |
        v
Validar Terraform
        |
        v
Generar plan
        |
        v
Revisar impacto y aprobar
        |
        v
Aplicar plan
        |
        v
Verificar configuración efectiva
        |
        v
Ejecutar prueba funcional
        |
        v
Analizar logs y métricas
        |
        v
Restaurar configuración
        |
        v
Generar y revisar plan de rollback
        |
        v
Aplicar rollback
        |
        v
Ejecutar regresión
        |
        v
Verificar ausencia de drift
```

Se aplicó exclusivamente el archivo de plan previamente revisado.

No se ejecutaron operaciones destructivas ni se realizaron cambios directos de infraestructura fuera del flujo establecido.

Este nivel corresponde a una actualización in-place, no a una estrategia Blue/Green o Canary Deployment.

Las estrategias de despliegue progresivo se abordarán en Avanzado 2.

##### 6.5. Part 5 — Operations and Costs

Se aplicaron conceptos de:

- Observability.
- Logs.
- Metrics.
- Incident Analysis.
- Failure Recovery.
- Resource Monitoring.
- FinOps.
- Cost Estimation.

Los registros de CloudWatch permitieron identificar el modelo utilizado, los errores del proveedor, la activación del fallback, la respuesta generada y las métricas de ejecución.

Se diferenciaron los costes de inferencia de los costes de infraestructura.

También se identificó que la reducción de costes del modelo no necesariamente representa una reducción proporcional del coste total de la aplicación.

##### 6.6. Relación con clases anteriores

| Lecture | Concepto aplicado |
|---|---|
| Lecture 02 | Tokens, selección de modelos y parámetros de inferencia |
| Lecture 03 | Condiciones de parada, límites operativos y comportamiento ante fallos |
| Lecture 04 | Evaluación basada en criterios funcionales, semánticos y cuantitativos |
| Lecture 05 | Identificación de posibles alucinaciones y limitaciones de la evaluación |
| Lecture 06 | Diagnóstico de fallos y análisis de mecanismos de recuperación |
| Lecture 07 | Despliegue, observabilidad, costes, rollback e Infrastructure as Code |

No se implementaron mecanismos RAG, MCP, A2A ni sistemas multiagente porque no eran necesarios para el alcance de este nivel.

#### 7. Métricas de ejecución

##### 7.1. Métricas de Homework Implementación

| Indicador | Resultado |
|---|---:|
| Validaciones confirmadas | 23 |
| Validaciones aprobadas sin observaciones | 20 |
| Validaciones aprobadas con observaciones | 3 |
| Total de validaciones aprobadas | 23 |
| Validaciones fallidas | 0 |
| Tasa de aprobación | 100% |
| Criterios de aceptación cubiertos | 18 de 18 |
| Evidencias identificadas | 10 |
| Hallazgos y observaciones | 52 |
| Riesgos y oportunidades documentados | 10 |
| Cambios de modelo desplegados | 1 |
| Rollbacks ejecutados | 1 |
| Recursos agregados durante el cambio | 0 |
| Recursos eliminados durante el cambio | 0 |
| Recursos modificados durante el cambio | 1 |
| Recursos modificados durante el rollback | 1 |
| Consultas exitosas nuevas | 2 |
| Tokens de entrada nuevos | 62 |
| Tokens de salida nuevos | 175 |
| Tokens totales nuevos | 237 |
| Fallbacks exitosos nuevos | 2 |
| Nuevos defectos funcionales confirmados | 0 |
| Drift detectado al finalizar | No |

Cálculo de la tasa de aprobación:

```text
23 / 23 × 100 = 100%
```

##### 7.2. Métricas acumuladas de Lecture 07

| Indicador | Práctica | Básico | Implementación | Total |
|---|---:|---:|---:|---:|
| Validaciones confirmadas | 71 | 8 | 23 | 102 |
| PASS | 70 | 8 | 23 | 101 |
| FAIL | 1 | 0 | 0 | 1 |
| Tasa de aprobación | 98.59% | 100% | 100% | 99.02% |
| Consultas exitosas | 1 | 0 | 2 | 3 |
| Tokens de entrada | 31 | 0 | 62 | 93 |
| Tokens de salida | 94 | 0 | 175 | 269 |
| Tokens totales | 125 | 0 | 237 | 362 |

Tasa de aprobación acumulada:

```text
101 / 102 × 100 = 99.02%
```

Distribución acumulada de tokens:

```text
Tokens de entrada = 93 / 362 × 100 = 25.69%

Tokens de salida = 269 / 362 × 100 = 74.31%
```

Se mantienen 102 validaciones únicas confirmadas y 103 ejecuciones considerando el retest realizado durante la práctica.

La validación fallida acumulada corresponde a la restricción externa de acceso directo a Bedrock identificada durante la práctica.

Los mecanismos de fallback permitieron completar las tres consultas realizadas mediante la aplicación.

Las validaciones contabilizadas incluyen controles de entorno, configuración, seguridad, infraestructura, funcionalidad, observabilidad y análisis técnico.

No representan exclusivamente pruebas funcionales automatizadas.

La validación pendiente del nivel Básico relacionada con la recarga posterior al cierre de sesión no se incorporó a los resultados confirmados.

#### 8. Uso de IA y verificaciones propias

Se utilizó ChatGPT como herramienta de apoyo durante la ejecución de Homework Implementación.

##### 8.1. Actividades asistidas por IA

- Diseño de la estrategia de validación.
- Definición de criterios de aceptación.
- Identificación de condiciones de parada.
- Organización de los casos de prueba.
- Propuesta de comandos de verificación.
- Interpretación de los planes de Terraform.
- Análisis comparativo de los registros de CloudWatch.
- Evaluación cualitativa asistida de las respuestas.
- Cálculo de diferencias porcentuales.
- Estimación de costes de inferencia e infraestructura.
- Identificación de riesgos y limitaciones.
- Organización de la matriz de trazabilidad.
- Consolidación de hallazgos.
- Preparación de la documentación Markdown.

##### 8.2. Actividades ejecutadas y verificadas personalmente

- Verificación del estado inicial del repositorio.
- Consulta del modelo configurado en AWS.
- Edición manual de terraform.tfvars.
- Validación de Terraform.
- Generación del plan de implementación.
- Revisión del alcance del cambio.
- Ejecución del apply.
- Verificación del modelo desplegado.
- Acceso a la aplicación.
- Envío de la pregunta de prueba.
- Verificación visual de la respuesta.
- Consulta de registros de CloudWatch.
- Restauración manual de terraform.tfvars.
- Generación y revisión del plan de rollback.
- Aplicación del rollback.
- Verificación del modelo original restaurado.
- Ejecución de la prueba funcional posterior al rollback.
- Consulta de los registros posteriores al rollback.
- Verificación de ausencia de drift.
- Verificación del estado final de Git.

La IA no tuvo acceso directo a la cuenta AWS ni ejecutó autónomamente comandos de infraestructura.

Las acciones fueron realizadas manualmente y sus resultados se compartieron para análisis.

Las decisiones de aplicación y reversión se mantuvieron bajo control humano.

##### 8.3. Limitaciones y actividades no verificadas

- No se realizó un benchmark estadístico.
- No se ejecutaron pruebas de carga, estrés o concurrencia.
- No se realizó una evaluación humana independiente de las respuestas.
- No se midió la latencia completa desde el navegador.
- No se aisló completamente la latencia pura de inferencia.
- No se verificó la reutilización de instancias Lambda calientes.
- No se verificó la cuota exacta del proveedor.
- No se verificaron cargos reales de AWS.
- No se verificó independientemente la vigencia exacta de las tarifas utilizadas.
- No se midió el tiempo total del rollback.
- No se realizó una regresión completa de todos los componentes de la aplicación.
- No se ejecutó una comprobación independiente de git diff al cierre técnico; se verificó el estado limpio mediante git status.
- No se realizó una auditoría de recursos AWS fuera del alcance administrado por Terraform.
- No se eliminó la infraestructura porque será utilizada en los niveles avanzados.

Estas limitaciones se registran para evitar conclusiones que excedan la evidencia disponible.

#### 9. Conclusión de Homework Implementación

Se completó satisfactoriamente el cambio controlado de Amazon Nova Lite a Amazon Nova Micro mediante Terraform.

El despliegue afectó exclusivamente la configuración de Lambda según el plan revisado, sin crear, eliminar ni reemplazar recursos.

Se comprobó que Nova Micro generó una respuesta pertinente y mantuvo operativo el mecanismo de fallback.

La comparación inicial mostró un menor consumo de tokens y un menor coste estimado de inferencia para Nova Micro.

Sin embargo, la ejecución posterior al rollback demostró que las métricas de rendimiento y consumo también varían entre solicitudes realizadas con el mismo modelo.

Por esta razón, no se estableció una superioridad general de un modelo sobre el otro.

Se restauró manualmente la configuración original, se generó y aplicó el plan de rollback, se verificó Nova Lite directamente en AWS y se confirmó su utilización efectiva mediante CloudWatch.

La prueba funcional posterior al rollback fue satisfactoria.

Terraform no detectó cambios pendientes y el repositorio no presentó modificaciones accidentales visibles en los archivos versionados.

Se completaron 23 validaciones de QA, todas aprobadas dentro del alcance establecido.

**Resultado técnico final: PASS.**

**Rollback: exitoso.**

**Modelo final desplegado: us.amazon.nova-lite-v1:0.**

**Configuration Drift detectado: ninguno.**

**Estado: Homework Implementación completado técnicamente.**

**Infraestructura disponible para continuar con Homework Avanzado 1.**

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
- Memoria utilizada.
- Errores observados.

**Primer lote de 30 invocaciones**

Fecha: 7 de diciembre de 2026.
Intervalo aproximado: 20:34:14 a 20:35:06 UTC.

```text
     27 1
      3 2
```

| Versión | Modelo | Invocaciones | Distribución |
|---|---|---:|---:|
| Blue — v1 | Nova Lite | 27 | 90 % |
| Green — v2 | Nova Micro | 3 | 10 % |
| Total | | 30 | 100 % |

| Métrica | Blue | Green |
|---|---:|---:|
| Invocaciones | 27 | 3 |
| Cold starts | 1 | 1 |
| Warm starts | 26 | 2 |
| Duración acumulada (ms) | 24934.91 | 6235.02 |
| Duración promedio (ms) | 923.52 | 2078.34 |
| Mediana (ms) | 607.50 | 664.83 |
| Duración mínima (ms) | 444.37 | 440.41 |
| Duración máxima (ms) | 6486.69 | 5129.78 |
| Promedio warm (ms) | 709.55 | 552.62 |
| Tokens de entrada | 27 | 3 |
| Tokens de salida | 1894 | 130 |
| Tokens totales | 1921 | 133 |
| Promedio de tokens de salida | 70.15 | 43.33 |
| Memoria máxima utilizada (MB) | 92 | 92 |
| Respuestas con end_turn | 27 | 3 |

**Evaluación de latencia**

```text
Umbral de aceptación = 2 * 923.5152
                     = 1847.03 ms

Promedio Green       = 2078.34 ms

Relación Green/Blue  = 2.25
```

Green superó el límite de latencia establecido.

Resultado preliminar: NO-GO.

Aunque se alcanzó el mínimo de tres muestras para Green,
se decidió ejecutar un segundo lote para obtener evidencia
complementaria y analizar la estabilidad del resultado.

Esta repetición fue una decisión experimental adicional,
no una modificación de los criterios de aceptación.

**Segundo lote de 30 invocaciones**

Fecha: 7 de diciembre de 2026.
Intervalo aproximado: 20:40:46 a 20:41:37 UTC.

```text
     27 1
      3 2
```

| Versión | Modelo | Invocaciones | Distribución |
|---|---|---:|---:|
| Blue — v1 | Nova Lite | 27 | 90 % |
| Green — v2 | Nova Micro | 3 | 10 % |
| Total | | 30 | 100 % |

| Métrica | Blue | Green |
|---|---:|---:|
| Invocaciones | 27 | 3 |
| Cold starts | 1 | 1 |
| Warm starts | 26 | 2 |
| Duración acumulada (ms) | 22775.92 | 6612.48 |
| Duración promedio (ms) | 843.55 | 2204.16 |
| Mediana (ms) | 625.75 | 518.87 |
| Duración mínima (ms) | 454.63 | 378.89 |
| Duración máxima (ms) | 5296.89 | 5714.72 |
| Promedio warm (ms) | 672.27 | 448.88 |
| Tokens de entrada | 27 | 3 |
| Tokens de salida | 1861 | 147 |
| Tokens totales | 1888 | 150 |
| Promedio de tokens de salida | 68.93 | 49.00 |
| Memoria máxima utilizada (MB) | 92 | 92 |
| Respuestas con end_turn | 27 | 3 |

**Evaluación de latencia**

```text
Umbral de aceptación = 2 * 843.5526
                     = 1687.11 ms

Promedio Green       = 2204.16 ms

Relación Green/Blue  = 2.61
```

El segundo lote confirmó el incumplimiento del criterio
de latencia.

Resultado: NO-GO.

**Resultados acumulados del canario**

| Métrica | Blue — Nova Lite | Green — Nova Micro |
|---|---:|---:|
| Invocaciones | 54 | 6 |
| Distribución observada | 90 % | 10 % |
| Cold starts | 2 | 2 |
| Warm starts | 52 | 4 |
| Proporción de cold starts | 3.70 % | 33.33 % |
| Duración acumulada (ms) | 47710.83 | 12847.50 |
| Duración promedio (ms) | 883.53 | 2141.25 |
| Mediana (ms) | 619.64 | 591.85 |
| Duración mínima (ms) | 444.37 | 378.89 |
| Duración máxima (ms) | 6486.69 | 5714.72 |
| Promedio warm (ms) | 690.91 | 500.75 |
| Tokens de entrada | 54 | 6 |
| Tokens de salida | 3755 | 277 |
| Tokens totales | 3809 | 283 |
| Promedio de tokens de salida | 69.54 | 46.17 |
| Memoria máxima utilizada (MB) | 92 | 92 |
| Respuestas completas observadas | 54 | 6 |
| Respuestas pertinentes observadas | 54 | 6 |

Total de invocaciones evaluadas: 60.

Total de tokens de entrada: 60.

Total de tokens de salida: 4032.

Total de tokens procesados: 4092.

**Diferencias observadas en CloudWatch**

Los registros permitieron identificar las versiones
mediante los prefijos de los log streams:

```text
[1] -> Blue
Using model: us.amazon.nova-lite-v1:0

[2] -> Green
Using model: us.amazon.nova-micro-v1:0
```

Las 60 respuestas observadas finalizaron con:

```text
stopReason: end_turn
```

No se identificaron errores finales de inferencia
en los registros analizados.

Nova Micro generó aproximadamente un 33.61 % menos
de tokens de salida por invocación que Nova Lite.

Al analizar únicamente las ejecuciones warm, Nova Micro
presentó una duración promedio aproximadamente un
27.52 % inferior a Nova Lite.

Sin embargo, al considerar todas las invocaciones,
incluidas las primeras ejecuciones de cada entorno,
Green presentó una duración promedio superior.

La proporción de cold starts fue considerablemente
mayor para Green debido al menor tamaño de su muestra.

Esta diferencia puede afectar la comparación de los
promedios globales.

**Evaluación final de criterios de aceptación**

| ID | Criterio | Resultado | Evidencia |
|---|---|---|---|
| CA01 | Cero errores funcionales observados | PASS | 60 respuestas generadas sin errores finales visibles en los registros. |
| CA02 | Latencia de Green <= 2 veces Blue | FAIL | Green presentó una latencia promedio 2.42 veces superior. |
| CA03 | Respuestas completas | PASS | 60 respuestas con end_turn y texto completo para el prompt utilizado. |
| CA04 | Pertinencia | PASS | Respuestas pertinentes al saludo Hello. |
| CA05 | Mínimo de muestras | PASS | 54 muestras de Blue y 6 de Green. |
| CA06 | Enrutamiento hacia ambas versiones | PASS | Distribución acumulada 90/10. |
| CA07 | Modelo correcto por versión | PASS | Modelos confirmados mediante CloudWatch y AWS CLI. |

```text
Umbral acumulado = 2 * 883.5339
                 = 1767.07 ms

Promedio Green   = 2141.25 ms

Relación         = 2.42
```

Green superó el umbral de aceptación aproximadamente
en un 21.18 %.

Resultado de criterios: 6 de 7 aprobados.

**Decisión final del canario: NO-GO.**

En un entorno productivo, bajo los criterios definidos,
no se recomendaría promover Green al 100 % del tráfico.

No se modificaron los criterios de aceptación después
de conocer los resultados.

**Limitaciones de la evaluación**

- El tamaño de la muestra de Green fue reducido.
- La distribución desigual del tráfico produjo diferentes
  proporciones de cold starts.
- Las duraciones corresponden a REPORT Duration de Lambda,
  no a latencia end-to-end percibida por el usuario.
- El prompt Hello permite validar disponibilidad,
  enrutamiento y respuestas simples, pero no constituye
  una evaluación integral de calidad del modelo.
- El cuerpo de las respuestas de Lambda se descartó
  mediante `/dev/null` durante las invocaciones directas.
  Por tanto, no se verificó individualmente el código
  de estado HTTP de cada respuesta.
- La ausencia de errores se evaluó a partir de los
  registros disponibles, no mediante una prueba
  exhaustiva de escenarios negativos.
- Los registros filtrados del canario no permiten
  atribuir de manera concluyente la duración de cada
  primera invocación al mecanismo de fallback.
- No se realizó una evaluación estadística suficiente
  para generalizar los resultados a otros volúmenes
  de tráfico o cargas de trabajo.

##### 5. Promoción controlada de Green

Aunque Green no superó el criterio de latencia, se
autorizó una promoción controlada con fines académicos
para completar el ejercicio de Blue/Green y verificar
el mecanismo de reversión solicitado por el enunciado.

Esta decisión no representa una aprobación de Green
para un despliegue productivo.

Se modificó `terraform.tfvars`:

```hcl
model_id       = "us.amazon.nova-micro-v1:0"
stable_version = "2"
canary_weight  = 0
```

**Plan de promoción**

```text
Plan: 0 to add, 1 to change, 0 to destroy.
```

El único recurso afectado fue `aws_lambda_alias.live`.

Los cambios consistieron en:

- Actualización de `function_version` de 1 a 2.
- Eliminación de `routing_config`.
- Asignación del 100 % del tráfico a Green.

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
```

**Validación del alias**

```json
{
    "Name": "live",
    "FunctionVersion": "2",
    "RoutingConfig": null
}
```

**Validación del enrutamiento real**

Se realizaron diez invocaciones directas utilizando
el mismo prompt Hello.

```text
     10 2
```

El 100 % de las solicitudes observadas fue procesado
por la versión 2.

La cantidad de diez invocaciones fue seleccionada
como verificación funcional adicional de la promoción,
dado que el enunciado no establece una cantidad
específica para esta etapa.

**Resultados de CloudWatch**

| Métrica | Green — Nova Micro |
|---|---:|
| Invocaciones | 10 |
| Cold starts | 1 |
| Warm starts | 9 |
| Duración acumulada (ms) | 9628.41 |
| Duración promedio (ms) | 962.84 |
| Mediana (ms) | 565.68 |
| Duración mínima (ms) | 327.53 |
| Duración máxima (ms) | 4997.19 |
| Promedio warm (ms) | 514.58 |
| Tokens de entrada | 10 |
| Tokens de salida | 373 |
| Tokens totales | 383 |
| Promedio de tokens de salida | 37.30 |
| Memoria máxima utilizada (MB) | 92 |
| Respuestas con end_turn | 10 |

Los registros completos permitieron confirmar que
la primera invocación presentó el ThrottlingException
conocido y activó correctamente el mecanismo de
fallback al rol compartido de Bedrock.

Las siguientes invocaciones reutilizaron el entorno
de ejecución sin repetir este proceso.

**Smoke Test de Green**

Se ejecutaron nuevamente los dos prompts en español
utilizados durante el baseline de Blue.

Los cinco criterios funcionales del Smoke Test
fueron aprobados.

| Métrica | Prompt 1 — RAG | Prompt 2 — QA |
|---|---:|---:|
| Versión Lambda | 2 | 2 |
| Modelo | Nova Micro | Nova Micro |
| Tokens de entrada | 18 | 350 |
| Tokens de salida | 302 | 498 |
| Tokens totales | 320 | 848 |
| REPORT Duration (ms) | 1883.18 | 2856.89 |
| Billed Duration (ms) | 1884 | 2857 |
| Memoria utilizada (MB) | 92 | 92 |
| Tipo de ejecución | Warm | Warm |
| stopReason | end_turn | end_turn |

Consumo acumulado del Smoke Test: 1168 tokens.

Se confirmó mediante el payload de la segunda solicitud
que el historial conversacional continuaba enviándose
correctamente al modelo.

**Observaciones cualitativas**

Nova Micro proporcionó una explicación de RAG en tres
puntos y un ejemplo práctico relacionado con pruebas
de regresión en un sistema de gestión de contenidos.

Las respuestas fueron completas, pertinentes y
generadas en español.

Sin embargo, la segunda respuesta atribuyó a RAG
la ejecución automatizada de pruebas, una capacidad
que requeriría herramientas o componentes adicionales.

También presentó afirmaciones demasiado categóricas
sobre la cobertura y actualización de los casos
de prueba.

Estas observaciones no constituyeron fallos funcionales
de la aplicación, pero representan limitaciones
en la precisión conceptual de la respuesta.

**Resultado de la promoción controlada: PASS.**

La promoción fue técnicamente exitosa.

Se conserva la decisión NO-GO obtenida durante
la evaluación previa del canario.

##### 6. Rollback a Blue

El objetivo fue comprobar que era posible regresar
a la versión estable sin modificar el código de Lambda,
las variables de entorno de la última versión publicada
ni la configuración de API Gateway.

Se modificó únicamente `stable_version`:

```hcl
model_id       = "us.amazon.nova-micro-v1:0"
stable_version = "1"
canary_weight  = 0
```

Se conservó intencionalmente Nova Micro como modelo
configurado en Terraform para demostrar que la versión
1 mantenía su configuración inmutable.

**Plan de reversión**

```text
Plan: 0 to add, 1 to change, 0 to destroy.
```

```diff
~ resource "aws_lambda_alias" "live" {
-   function_version = "2"
+   function_version = "1"
}
```

Se aplicó exclusivamente el plan previamente revisado.

```bash
time terraform -chdir=simplechat/terraform \
  apply day7.tfplan
```

**Resultado del rollback**

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

real    0m6.724s
user    0m3.969s
sys     0m0.828s
```

| Indicador | Resultado |
|---|---:|
| Tiempo real de ejecución | 6.724 s |
| Tiempo de CPU en espacio de usuario | 3.969 s |
| Tiempo de CPU en espacio de sistema | 0.828 s |
| Recursos creados | 0 |
| Recursos modificados | 1 |
| Recursos eliminados | 0 |

El tiempo de 6.724 segundos corresponde a la duración
del comando Terraform Apply, incluyendo su comunicación
con AWS y la actualización del alias.

No representa exclusivamente el tiempo interno de
conmutación de Lambda ni un tiempo de indisponibilidad
del servicio.

**Validación del alias**

```json
{
    "Name": "live",
    "FunctionVersion": "1",
    "RoutingConfig": null
}
```

**Validación del enrutamiento**

Se realizaron diez invocaciones directas al alias
utilizando el mismo prompt Hello.

```text
     10 1
```

El 100 % de las solicitudes observadas fue procesado
por la versión 1.

**Resultados de CloudWatch**

| Métrica | Blue — Nova Lite |
|---|---:|
| Invocaciones | 10 |
| Cold starts | 1 |
| Warm starts | 9 |
| Duración acumulada (ms) | 11327.42 |
| Duración promedio (ms) | 1132.74 |
| Mediana (ms) | 613.23 |
| Duración mínima (ms) | 400.16 |
| Duración máxima (ms) | 5822.95 |
| Promedio warm (ms) | 611.61 |
| Tokens de entrada | 10 |
| Tokens de salida | 550 |
| Tokens totales | 560 |
| Promedio de tokens de salida | 55.00 |
| Memoria máxima utilizada (MB) | 92 |
| Respuestas con end_turn | 10 |

Los registros confirmaron que todas las invocaciones
utilizaron Nova Lite.

```text
Version: 1
Using model: us.amazon.nova-lite-v1:0
```

La primera invocación presentó el ThrottlingException
conocido, seguido de la activación exitosa del rol
compartido de Bedrock.

**Smoke Test posterior al rollback**

Se ejecutaron nuevamente los dos prompts en español.

| Criterio | Resultado |
|---|---|
| Acceso mediante CloudFront | PASS |
| Sesión autenticada de Cognito | PASS |
| Generación de la primera respuesta | PASS |
| Conservación del contexto conversacional | PASS |
| Ausencia de errores visibles | PASS |

| Métrica | Prompt 1 — RAG | Prompt 2 — QA |
|---|---:|---:|
| Versión Lambda | 1 | 1 |
| Modelo | Nova Lite | Nova Lite |
| Tokens de entrada | 18 | 423 |
| Tokens de salida | 375 | 386 |
| Tokens totales | 393 | 809 |
| REPORT Duration (ms) | 2471.99 | 2643.04 |
| Billed Duration (ms) | 2472 | 2644 |
| Memoria utilizada (MB) | 92 | 92 |
| Tipo de ejecución | Warm | Warm |
| stopReason | end_turn | end_turn |

Consumo acumulado del Smoke Test: 1202 tokens.

Los registros confirmaron la conservación del historial
conversacional mediante el payload de la segunda
solicitud.

**Observaciones cualitativas**

Nova Lite proporcionó una explicación de RAG en tres
puntos y un ejemplo relacionado con el análisis
automatizado de reportes de defectos.

El ejemplo distinguió la recuperación de documentación
técnica de la generación de recomendaciones.

Sin embargo, la recomendación de aumentar el límite
de tamaño de archivo no necesariamente resuelve el
defecto descrito. También sería necesario investigar
por qué la aplicación se bloquea al superar el límite.

Esta observación corresponde a una respuesta individual
y no permite establecer una superioridad general de
Nova Lite sobre Nova Micro.

**Comparación complementaria de promoción y rollback**

Se compararon exclusivamente las diez invocaciones
directas realizadas en cada etapa con el prompt Hello.

| Métrica | Blue — Nova Lite | Green — Nova Micro |
|---|---:|---:|
| Invocaciones | 10 | 10 |
| Cold starts | 1 | 1 |
| Warm starts | 9 | 9 |
| Duración promedio (ms) | 1132.74 | 962.84 |
| Mediana (ms) | 613.23 | 565.68 |
| Promedio warm (ms) | 611.61 | 514.58 |
| Tokens de entrada | 10 | 10 |
| Tokens de salida | 550 | 373 |
| Tokens totales | 560 | 383 |
| Memoria máxima utilizada (MB) | 92 | 92 |
| Respuestas completas observadas | 10 | 10 |

En estas muestras, Nova Micro presentó aproximadamente:

- 15.00 % menos de duración promedio global.
- 15.86 % menos de duración promedio warm.
- 32.18 % menos de tokens de salida.

La comparación resulta más equilibrada que la del
canario debido a que ambas versiones tuvieron la misma
cantidad de invocaciones y cold starts.

Sin embargo, las pruebas se realizaron en momentos
diferentes y con un tamaño de muestra reducido.

Estos resultados constituyen evidencia complementaria
y no modifican retroactivamente la decisión NO-GO
obtenida durante el canario.

**Resultado del rollback: PASS.**

Se demostró que:

- El alias permite cambiar la versión activa sin
  redesplegar el código de Lambda.
- Las versiones publicadas conservan su configuración.
- La versión estable puede ser diferente de la última
  versión publicada.
- El rollback conserva el funcionamiento de la aplicación
  y el contexto conversacional.
- No fue necesario crear o eliminar recursos.

##### 7. Configuration Drift y reconciliación

**Estado inicial**

Después del rollback, el alias `live` apuntaba a la
versión 1, mientras que la última versión publicada
continuaba siendo la versión 2.

Se simuló una modificación externa a Terraform
mediante AWS CLI.

```bash
FN=$(terraform -chdir=simplechat/terraform \
  output -raw chat_lambda_function_name)

aws lambda update-alias \
  --function-name "${FN}" \
  --name live \
  --function-version 2 \
  --region us-east-1 \
  --query '{Name:Name,FunctionVersion:FunctionVersion,RoutingConfig:RoutingConfig}' \
  --output json
```

**Resultado de la modificación externa**

```json
{
    "Name": "live",
    "FunctionVersion": "2",
    "RoutingConfig": null
}
```

Se produjo intencionalmente una divergencia entre
la configuración declarada y el estado real de AWS.

| Atributo | Terraform | AWS |
|---|---|---|
| Versión estable | 1 | 2 |
| Tráfico hacia Blue | 100 % | 0 % |
| Tráfico hacia Green | 0 % | 100 % |
| RoutingConfig | Sin ponderación | Sin ponderación |

No se modificaron los archivos de Terraform para
provocar esta divergencia.

**Detección del Configuration Drift**

```bash
terraform -chdir=simplechat/terraform \
  plan -out=day7.tfplan
```

Terraform detectó la diferencia y propuso restaurar
la versión estable definida en la configuración.

```diff
~ resource "aws_lambda_alias" "live" {
-   function_version = "2"
+   function_version = "1"
}
```

```text
Plan: 0 to add, 1 to change, 0 to destroy.
```

| Criterio | Resultado |
|---|---|
| Detección de la modificación externa | PASS |
| Identificación del recurso afectado | PASS |
| Propuesta de restauración del estado deseado | PASS |
| Ausencia de cambios en recursos no relacionados | PASS |
| Ausencia de creaciones o eliminaciones | PASS |

**Decisión de reconciliación**

Se consideraron dos alternativas:

1. Alinear Terraform con AWS, modificando la versión
   estable declarada a la versión 2.
2. Alinear AWS con Terraform, restaurando la versión 1
   mediante el plan generado.

Se seleccionó la segunda alternativa.

Justificación:

- La versión 1 corresponde a Blue, nuestra versión
  estable.
- Green no superó los criterios de aceptación
  establecidos durante el canario.
- La modificación externa fue intencional y temporal.
- Se buscó conservar Infrastructure as Code como
  fuente de verdad de la configuración.

**Aplicación de la reconciliación**

```bash
terraform -chdir=simplechat/terraform \
  apply day7.tfplan
```

```text
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

chat_lambda_latest_version = "2"
model_id = "us.amazon.nova-micro-v1:0"
```

**Validación independiente del alias**

```json
{
    "Name": "live",
    "FunctionVersion": "1",
    "RoutingConfig": null
}
```

**Validación final de Terraform**

```text
No changes. Your infrastructure matches the configuration.
```

Resultado: Configuration Drift corregido.

La reconciliación no requirió publicar una nueva versión
ni modificar los archivos de configuración.

No se repitió el Smoke Test completo después de esta
reconciliación. La validación se limitó a comprobar
el alias y la ausencia de cambios pendientes en
Terraform, dado que el funcionamiento de Blue había
sido verificado previamente durante el rollback.

##### 8. Resumen de planes y operaciones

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

##### 9. Resultado final y estado de la infraestructura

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

##### 10. Uso de IA y validación humana

Durante Avanzado 2-1 se utilizó ChatGPT como herramienta
de acompañamiento técnico para:

- Interpretar los requisitos del enunciado.
- Organizar la ejecución paso a paso.
- Revisar los cambios de Terraform.
- Definir criterios de aceptación.
- Analizar los planes antes de aplicarlos.
- Interpretar los registros de CloudWatch.
- Calcular y comparar métricas.
- Evaluar los resultados funcionales.
- Documentar las decisiones y limitaciones.

La modificación de archivos, ejecución de comandos,
autenticación en AWS, aplicación de planes y
validaciones funcionales fueron realizadas manualmente
por la estudiante.

ChatGPT no ejecutó directamente comandos sobre
la infraestructura de AWS.

Las decisiones de despliegue, repetición del canario,
promoción controlada, rollback y reconciliación
fueron revisadas y autorizadas por la estudiante.

Se mantuvo la separación entre las recomendaciones
generadas mediante IA y las evidencias obtenidas
directamente de Terraform, AWS CLI, CloudWatch y
SimpleChat.

##### 11. Aprendizajes y conclusiones

La actividad permitió comprobar experimentalmente
que la disponibilidad técnica de una nueva versión
no garantiza que cumpla los criterios de calidad
necesarios para su promoción.

El canario permitió identificar un incumplimiento
de latencia antes de asignar el 100 % del tráfico
a Green.

También se observó que una distribución desigual
del tráfico puede producir diferentes proporciones
de cold starts y afectar la interpretación de
las métricas de rendimiento.

La comparación complementaria de promoción y rollback
mostró la importancia de analizar tanto los promedios
globales como las ejecuciones warm, sin modificar
retroactivamente los criterios de aceptación.

La estrategia Blue/Green mediante versiones inmutables
y alias permitió cambiar y revertir la versión activa
sin redesplegar la aplicación.

Finalmente, Terraform permitió detectar y reconciliar
una modificación realizada fuera de Infrastructure
as Code, recuperando el estado deseado.

Desde la perspectiva de Quality Assurance, esta
práctica demuestra la importancia de establecer
criterios de aceptación antes del despliegue,
conservar evidencias, distinguir resultados técnicos
de decisiones de calidad y mantener la supervisión
humana durante las operaciones de infraestructura.

#### Avanzado 2-2 — Despliegue mediante agente con aprobación humana

- Estado: pendiente de ejecución.

- 2-2 agente y prompt
- 2-2 informe y decisión para despliegue, canario y cambio
- 2-2 errores o reglas incumplidas y diferencias con 2-1

## Limpieza

- Estado (hecha / prevista, con fecha)
- Última línea de `terraform destroy`
- Última línea de eliminación del bucket de estado (oculta el ID de cuenta)
