# Generador de Reportes de Pull Requests de Jira

Este script en Python se conecta a la API de Jira, busca las incidencias del sprint actual y genera un archivo CSV agrupando los repositorios, ramas y URLs de los Pull Requests asociados a cada ticket.

## Requisitos Previos

- Python 3.x instalado.
- Acceso a una cuenta de Jira con permisos para ver los proyectos y el estado de desarrollo.

## 1. Obtener el Token de API de Jira

Para autenticarte de forma segura, necesitas un Token de API. No utilices tu contraseña personal.

1. Inicia sesión en tu cuenta de Jira desde el navegador.
2. Ve a la configuración de seguridad de tu perfil de Atlassian: https://id.atlassian.com/manage-profile/security
3. Busca la sección "Tokens de API" y haz clic en "Crear y gestionar tokens de API".
4. Haz clic en "Crear token de API".
5. Asignale un nombre descriptivo (ej. Script Reportes Jira).
6. Copia el token generado y guardalo en un lugar seguro (solo se mostrara una vez).

## 2. Configurar Variables de Entorno

Este proyecto utiliza un archivo `.env` para proteger la informacion sensible. 

1. En la raiz del proyecto, crea un archivo llamado exactamente `.env`.
2. Agrega las siguientes variables con tus datos reales (sin comillas):

JIRA_DOMAIN=tu_dominio (ej: epayco)
JIRA_EMAIL=tu_correo@dominio.com
JIRA_API_TOKEN=tu_token_generado_en_el_paso_anterior

Nota: Asegurate de que el archivo `.env` este incluido en tu `.gitignore` para no subir credenciales al repositorio.

## 3. Configuracion del Entorno Virtual e Instalacion

Para evitar conflictos de dependencias en tu sistema operativo, es altamente recomendado ejecutar este script dentro de un entorno virtual.

### Crear el entorno virtual
En la terminal, ubicado en la carpeta del proyecto, ejecuta:

```bash
python3 -m venv venv
```

### Activar el entorno virtual
Dependiendo de tu sistema operativo, el comando varia:

- En Linux / macOS:
```bash
source venv/bin/activate
```
- En Windows (Command Prompt):
```cmd
venv\Scripts\activate.bat
```
- En Windows (PowerShell):
```powershell
.\venv\Scripts\Activate.ps1
```

Sabras que esta activado porque veras `(venv)` al inicio de tu linea de comandos en la terminal.

### Instalar dependencias
Con el entorno virtual activado, instala las librerias necesarias:

```bash
pip install requests python-dotenv
```

## 4. Ejecutar el Script

Una vez que el entorno virtual este activado, las dependencias instaladas y el archivo `.env` configurado, ejecuta el script con el siguiente comando:

```bash
python3 reporte_prs.py
```

El script consultara la API y generara un archivo llamado `reporte_pull_requests.csv` en este mismo directorio.

## 5. Salir del Entorno Virtual

Cuando termines de usar el script, puedes desactivar el entorno virtual ejecutando:

```bash
deactivate
```