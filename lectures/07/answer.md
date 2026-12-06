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
