import requests
from requests.auth import HTTPBasicAuth
import config  # Aquí traemos JIRA_USER y JIRA_PASS

# Configuración de la URL de tu Jira local
# Usamos el endpoint /myself para probar la conexión con tus credenciales
BASE_URL = "https://phoebe.roshka.com/jira/rest/api/2/myself"

def test_connection():
    print(f"--- Iniciando prueba de conexión para: {config.JIRA_USER} ---")
    
    try:
        response = requests.get(
            BASE_URL,
            auth=HTTPBasicAuth(config.JIRA_USER, config.JIRA_PASS),
            verify=False  # Usamos False si el certificado SSL del server local es auto-firmado
        )

        if response.status_code == 200:
            datos = response.json()
            print("✅ ¡Conexión exitosa!")
            print(f"Conectado como: {datos.get('displayName')} ({datos.get('emailAddress')})")
        else:
            print(f"❌ Error de conexión. Código: {response.status_code}")
            print(f"Respuesta: {response.text}")

    except Exception as e:
        print(f"⚠️ Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    test_connection()   