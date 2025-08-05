Agente RAG sobre Guía Turística de Tenerife

El proyecto consiste en desarrollar un agente conversacional turístico basado en RAG, que responde a preguntas sobre Tenerife usando información estática de una guía turística y añadiendo datos a tiempo real del clima en Tenerife.

Descripción general

El objetivo principal del proyecto ha sido desarrollar un agente capaz de:
- Responder preguntas sobre Tenerife usando una guía turística como base.
- Consultar el tiempo actual o futuro en Tenerife usando APIs externas.
- Mantener diálogos multiturno de hasta 3 interacciones.

Estructura del proyecto

data/Tenerife.pdf             # Guía turística base del RAG
main.py                       # Script principal con lógica del agente
.env                          # Variables de entorno (API Key de Google)
requirements.txt              # Librerías necesarias para ejecutar el proyecto
FunctionCalls.log             # Logs de uso de la tool meteorológica
informe_final.pdf             # Informe técnico del proyecto

Requisitos de instalación

1. Clona el repositorio.
2. Crea un entorno virtual y actívalo:
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
3. Instala los requisitos:
pip install -r requirements.txt
4. Añade tu clave de API de Google en el archivo .env:
GOOGLE_API_KEY=tu_clave_api

Ejecución
Lanza el agente con:
python main.py
Y podrás mantener una conversación de hasta 3 turnos sobre Tenerife o consultar el tiempo actual en Tenerife.
