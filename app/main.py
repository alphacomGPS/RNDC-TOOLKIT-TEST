from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import requests
import html
import os

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

RNDC_URL = os.getenv("RNDC_URL", "http://plc.mintransporte.gov.co:8080/")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/enviar")
async def enviar(xml_body: str = Form(...)):
    # Escape the XML input
    escaped_xml = html.escape(xml_body)

    # Build the SOAP envelope
    soap_envelope = f"""<?xml version="1.0" encoding="ISO-8859-1"?>
<SOAP-ENV:Envelope
    xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/"
    xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:SOAP-ENC="http://schemas.xmlsoap.org/soap/encoding/"
    xmlns:urn="urn:BPMServicesIntf-IBPMServices">
  <SOAP-ENV:Body SOAP-ENV:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/">
    <urn:AtenderMensajeRNDC>
      <Request xsi:type="xsd:string">{escaped_xml}</Request>
    </urn:AtenderMensajeRNDC>
  </SOAP-ENV:Body>
</SOAP-ENV:Envelope>"""

    headers = {
        "SOAPAction": "urn:BPMServicesIntf-IBPMServices#AtenderMensajeRNDC",
        "Content-Type": "text/xml; charset=ISO-8859-1"
    }

    try:
        response = requests.post(RNDC_URL, data=soap_envelope.encode('iso-8859-1'), headers=headers, timeout=30)
        response_text = response.text
        success = True
    except Exception as e:
        response_text = str(e)
        success = False

    return {"success": success, "response_text": response_text}