import os
import time
# Deshabilitar verificación SSL para la descarga del driver
os.environ['WDM_SSL_VERIFY'] = '0'

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def run_bot():
    print("--- Iniciando Bot de Aprobación ---")

    # 1. Configuración del Navegador (Chrome)
    opciones = webdriver.ChromeOptions()
    # opciones.add_argument("--headless") # COMENTADO para que puedas ver la ventana
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opciones)

    try:
        # 2. Abrir la página web
        ruta_archivo = f"file:///{os.getcwd()}/dashboard_usuarios.html"
        print(f"Abriendo ventana del navegador...")
        driver.get(ruta_archivo)
        driver.maximize_window() # Maximizar para ver mejor
        
        time.sleep(2) # Pausa para que veas la página cargar

        # 3. Encontrar los elementos (Checkboxes)
        checkboxes = driver.find_elements(By.CLASS_NAME, "check-aprobar")
        
        print(f"Se encontraron {len(checkboxes)} usuarios. ¡Mira la pantalla!")

        # 4. Iterar y hacer Clic
        count = 0
        for box in checkboxes:
            if not box.is_selected():
                # Scroll hasta el elemento por si la lista es larga
                driver.execute_script("arguments[0].scrollIntoView();", box)
                time.sleep(0.5) # Pausa visual entre clics
                
                box.click()
                count += 1
                print(f" -> Marcando usuario {count} ✅")

        print("Todos seleccionados. Presionando guardar...")
        time.sleep(1)
        
        # 5. Hacer clic en Guardar
        boton_guardar = driver.find_element(By.CLASS_NAME, "btn-save")
        boton_guardar.click()
        
        print("¡Listo! Mira la alerta en el navegador.")
        time.sleep(3) # Tiempo para ver el resultado final

    except Exception as e:
        print(f"Ocurrió un error: {e}")
    
    finally:
        print("Cerrando navegador en 5 segundos...")
        time.sleep(5)
        driver.quit()
        print("--- Proceso Finalizado ---")

if __name__ == "__main__":
    run_bot()
