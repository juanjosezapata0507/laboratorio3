# Taller 3 - API con FastAPI (JWT, CRUD, Relaciones)

## Integrantes
- Juan Jose Zapata Villada


## Descripción
Se desarrolló una API utilizando FastAPI que permite gestionar:

- Usuarios
- Laboratorios
- Servicios
- Tickets

Se implementaron relaciones entre entidades usando PostgreSQL y SQLAlchemy.

## Funcionalidades implementadas

✅ CRUD completo de:
- Usuarios
- Laboratorios
- Servicios
- Tickets

✅ Relaciones entre tablas (Foreign Keys)

✅ Documentación automática con Swagger (/docs)

⚠️ Autenticación (JWT):
Se implementó parcialmente, sin embargo presenta errores en el manejo del hash de contraseñas (bcrypt), los cuales no se lograron corregir completamente por limitaciones de tiempo.

## Tecnologías usadas

- FastAPI
- PostgreSQL
- SQLAlchemy
- Uvicorn

## Cómo ejecutar

1. Crear entorno virtual:
   python -m venv venv

2. Activar entorno:
   venv\Scripts\activate

3. Instalar dependencias:
   pip install -r requirements.txt

4. Ejecutar servidor:
   uvicorn main:app --reload

5. Abrir en navegador:
   http://127.0.0.1:8000/docs

## Nota

El desarrollo fue realizado principalmente por un solo integrante debido a limitaciones de tiempo del equipo.