# simplechat — Chat con Bedrock (clase 07)

La aplicación usa Terraform y permite acceder solo a usuarios autenticados por Cognito. Consulta [la práctica y tarea](../lectures/07/problem.md).

## Arquitectura

![Arquitectura](architecture.png)

CloudFront distribuye desde S3 `index.html`, JavaScript y `config.js`. Cognito crea los usuarios de `allowed_emails` con contraseña temporal. La interfaz envía el token a `POST /chat`. API Gateway comprueba el token y llama a Lambda, que usa Bedrock y CloudWatch Logs. Terraform genera la configuración con los identificadores de API y Cognito.

## Archivos

```text
simplechat/
├── architecture.png
├── frontend/
├── lambda/
│   └── index.py
├── scripts/
│   ├── setup-state-bucket.sh
│   └── delete-state-bucket.sh
└── terraform/
    ├── versions.tf
    ├── providers.tf
    ├── variables.tf
    ├── terraform.tfvars.example
    ├── backend.hcl.example
    ├── cognito.tf
    ├── frontend_hosting.tf
    ├── frontend_upload.tf
    ├── lambda.tf
    ├── api_gateway.tf
    ├── outputs.tf
    ├── templates/config.js.tftpl
    └── .terraform.lock.hcl
```

## Configuración

`aws_region`: `us-east-1`. Limita `allowed_account_ids` a tu cuenta. `allowed_emails` es obligatorio y rechaza `@example.com`. `project_name` empieza como `simplechat`; cámbialo para otro despliegue. `model_id` usa Nova Lite y `shared_bedrock_role_arn` es el [rol temporal](../lectures/07/problem.md#shared-bedrock). Tiempo límite Lambda: 30 segundos. Retención: siete días.

## Comandos

Accede a AWS y ejecuta desde la raíz. Edita `terraform.tfvars` antes de revisar y aplicar un plan.

```bash
aws sts get-caller-identity

./simplechat/scripts/setup-state-bucket.sh

(cd simplechat/frontend && npm ci && npm run build)

cd simplechat/terraform
cp terraform.tfvars.example terraform.tfvars
terraform init -backend-config=backend.hcl
terraform fmt -check
terraform validate
terraform plan -out=day7.tfplan
terraform apply day7.tfplan
terraform output

```

Elimina el bucket de estado después de los recursos de la app. Detener Codespaces no detiene los cobros de AWS.

```bash
terraform plan -destroy
terraform destroy
cd ../..
./simplechat/scripts/delete-state-bucket.sh
```

## Estado

El bucket de S3 guarda `simplechat/terraform.tfstate` con versionado, cifrado y HTTPS obligatorio. Mantén estado y planes fuera de Git. No los edites a mano. `terraform.tfstate.tflock` impide operaciones simultáneas. El script del bucket también rechaza las solicitudes HTTP sin cifrar.

## Solución de problemas

Verifica `cloudfront_url`. Para 401/403 revisa el token Cognito; para 400, `error` y formato (máximo 4000 caracteres); para 500, revisa `Error:` en Lambda, permisos y modelo. Si hay timeout, revisa el tiempo de Lambda y del modelo.

### Registros Lambda

```bash
cd simplechat/terraform
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m
aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --follow
```

### Prueba de API Gateway

En tu cuenta abre **API Gateway → simplechat-api → /chat → POST → Test**. Prueba desde la consola con estas cabeceras y cuerpo.

```text
Content-Type: application/json
```

```json
{
  "message": "Tell me about AI and Machine learning",
  "conversationHistory": []
}
```

### Prueba de Lambda

Abre la pestaña **Test** de `simplechat-chat` y usa este evento:

```json
{
  "body": "{\"message\":\"Resume la historia de Momotaro en tres líneas.\",\"conversationHistory\":[]}",
  "resource": "/chat",
  "path": "/chat",
  "httpMethod": "POST",
  "headers": {
    "Content-Type": "application/json"
  }
}
```

O desde `simplechat/terraform`:

```bash
aws lambda invoke \
  --function-name "$(terraform output -raw chat_lambda_function_name)" \
  --cli-binary-format raw-in-base64-out \
  --payload '{"body":"{\"message\":\"Resume la historia de Momotaro en tres líneas.\",\"conversationHistory\":[]}"}' \
  response.json && cat response.json
```

### Inicio de sesión

Comprueba el correo en `allowed_emails`. Reenvía al usuario invitado si caducó la contraseña:

```bash
aws cognito-idp admin-create-user --user-pool-id "$(terraform output -raw user_pool_id)" \
  --username "YOUR_EMAIL" --message-action RESEND
```

### Bloqueo

Espera a que termine Terraform. Si una ejecución se interrumpió y confirmaste que no queda ningún proceso activo, libera únicamente el ID de bloqueo notificado:

```bash
terraform force-unlock "LOCK_ID"
```
