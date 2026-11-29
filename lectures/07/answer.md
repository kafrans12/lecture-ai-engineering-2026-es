# Respuestas de la clase 07

## Práctica

<!-- Deja vacíos los pasos incompletos. Quita ID de cuenta, correo, tokens, contraseñas y URL pública. El ARN de STS contiene el correo. Usa el comando censurado de STEP 3, punto 5. -->

Usa el comando de STEP 3, punto 5, para los fragmentos del plan.

- STEP 3 última línea de plan
- STEP 3 bloque de `# aws_lambda_function.chat will be created` hasta la llave de cierre

```text

```

- STEP 4 última línea de apply
- STEP 4 `cloudfront_distribution_id`
- STEP 5 primera línea de curl sin autenticar
- STEP 5 registros de Lambda filtrados según la práctica

```text

```

- Observaciones y preguntas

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
