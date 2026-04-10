import requests
from requests.auth import HTTPBasicAuth
import urllib3
import csv
import config

# 1. Silenciamos la advertencia del certificado SSL local
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. Configuramos las fechas y la URL de Tempo
# Ajusta estas fechas según lo que quieras probar para tu beta
FECHA_INICIO = "2026-04-01"
FECHA_FIN = "2026-04-30"

# Endpoint clásico de Tempo Timesheets en Jira Server
TEMPO_URL = f"https://phoebe.roshka.com/jira/rest/tempo-timesheets/3/worklogs?dateFrom={FECHA_INICIO}&dateTo={FECHA_FIN}"

def extraer_worklogs():
    print(f"--- Extrayendo WorkLogs desde {FECHA_INICIO} hasta {FECHA_FIN} ---")
    
    try:
        response = requests.get(
            TEMPO_URL,
            auth=HTTPBasicAuth(config.JIRA_USER, config.JIRA_PASS),
            verify=False
        )

        if response.status_code == 200:
            datos = response.json()
            
            # Verificamos si vinieron datos
            if not datos:
                print("⚠️ La consulta fue exitosa, pero no hay horas registradas en esas fechas.")
                return

            print(f"✅ ¡Se encontraron {len(datos)} registros de trabajo! Guardando en CSV...")
            
            # 3. Guardamos los datos en un archivo CSV
            # Extraemos las cabeceras (nombres de las columnas) del primer registro
            columnas = datos[0].keys()
            
            with open('worklogs_beta.csv', mode='w', newline='', encoding='utf-8-sig') as archivo_csv:
                escritor = csv.DictWriter(archivo_csv, fieldnames=columnas)
                escritor.writeheader()
                for registro in datos:
                    escritor.writerow(registro)
                    
            print("🚀 ¡Archivo 'worklogs_beta.csv' generado con éxito!")

        else:
            print(f"❌ Error al consultar Tempo. Código: {response.status_code}")
            print("Es posible que la ruta del endpoint de Tempo sea distinta en esta versión de Jira.")

    except Exception as e:
        print(f"⚠️ Error en la ejecución: {e}")

if __name__ == "__main__":
    extraer_worklogs()