# Plan: reglas de inscripción y disponibilidad

Estado: Realizado

## Problema

La API permite inscribir el mismo correo varias veces y superar `max_participants`. Además, la interfaz conserva la disponibilidad anterior después de una inscripción correcta.

## Grupo funcional propuesto

Implementar un único flujo coherente de inscripción:

1. Rechazar un correo ya registrado en una actividad.
2. Rechazar una inscripción si la actividad está llena.
3. Recargar la información de actividades después de una inscripción correcta para mostrar una plaza menos.

## Alcance

### Backend

- Mantener las rutas y la forma de respuesta existentes.
- Conservar el comportamiento 404 para actividades desconocidas.
- Antes de modificar participantes:
  - devolver HTTP 400 con detalle `Student is already signed up` si el correo ya existe;
  - devolver HTTP 400 con detalle `Activity is full` si `len(participants) >= max_participants`.
- Solo añadir el correo cuando ambas validaciones pasan.
- Mantener el mensaje de éxito actual.

### Frontend

- Después de una respuesta exitosa:
  - conservar el mensaje de éxito;
  - reiniciar el formulario;
  - volver a cargar las actividades para actualizar la disponibilidad.
- Evitar opciones duplicadas en el selector al recargar: limpiar las opciones existentes y conservar únicamente el placeholder antes de añadirlas.
- Mantener el manejo actual de errores del servidor.

### Fuera de alcance

- Cambiar el modelo de datos in-memory.
- Añadir persistencia, autenticación o nuevos endpoints.
- Modificar archivos bajo `.github/workflows/` o `.github/steps/`.
- Añadir dependencias nuevas.

## Pruebas con la skill `generate-tests`

Crear `tests/test_signup.py` con `pytest`, `TestClient` y `from src.app import app`.

Casos mínimos:

- Inscripción nueva: HTTP 200, mensaje exacto y el correo aparece una sola vez.
- Duplicado: HTTP 400, detalle exacto y participantes sin cambios.
- Actividad llena: HTTP 400, detalle exacto y participantes sin cambios.
- Última plaza disponible: la inscripción se acepta y la actividad alcanza el límite.
- Actividad desconocida: HTTP 404 con el detalle existente y estado sin cambios.

Cada prueba debe copiar/restaurar `src.app.activities` para aislar el estado mutable. Usar Arrange-Act-Assert y respuestas concretas.

## Validación

1. Ejecutar `python -m pytest tests/test_signup.py`.
2. Ejecutar `python -m pytest`.
3. Ejecutar la aplicación y comprobar manualmente que una inscripción correcta actualiza la tarjeta de disponibilidad.
4. Comprobar que no aparecen opciones duplicadas en el selector tras recargar.

## Revisión

Después de implementar y pasar las pruebas, invocar al agente `code-review` para revisar el diff de los archivos modificados. Corregir únicamente bugs concretos encontrados por esa revisión y volver a ejecutar las pruebas afectadas.

## Archivos previstos

- `src/app.py`: validaciones de duplicado y capacidad.
- `src/static/app.js`: recarga de actividades y limpieza del selector.
- `tests/test_signup.py`: pruebas enfocadas del contrato de inscripción.
- `src/README.md`: actualizar la documentación pública solo si el contrato de errores se considera parte de la documentación.
