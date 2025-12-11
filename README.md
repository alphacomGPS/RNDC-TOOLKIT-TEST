# RNDC-TOOLKIT-TEST
Ambiente de pruebas con el link: plc.mintransporte.gov.co:8080

Prerequisitos:
Tener instalado el ambiente de dockers:https://docs.docker.com/desktop/setup/install/windows-install/

Como usar:

1. Abre la terminal dentro de la carpeta y ejequita los siguientes comandos en este orden.
* docker build -t rndc-tester .
* docker run -p 8000:8000 rndc-tester

2. En el navegador pondras el siguiente link: http://localhost:8000/
