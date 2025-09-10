import webbrowser
import time
import pyautogui

# Coordenadas
popup_x, popup_y = 1000, 205
boton_unirse_x, boton_unirse_y = 1060, 443
close_fondos_efectos_x, close_fondos_efectos_y = 1315, 169
chat_x, chat_y = 1283, 685
chat_esc_x, chat_esc_y = 1025, 610

# Abrir Meet
meet_link = "https://meet.google.com/cqc-iboi-xzu"
webbrowser.open(meet_link)
time.sleep(15)  # Esperar que cargue

# Apagar micrófono y cámara
pyautogui.hotkey('ctrl', 'd')
pyautogui.hotkey('ctrl', 'e')
time.sleep(1)

# Activar ventana/popup
pyautogui.moveTo(popup_x, popup_y)
time.sleep(0.5)
pyautogui.click()
time.sleep(1)

# Cerrar popup
pyautogui.click(popup_x, popup_y)
time.sleep(1)

# Unirse a la llamada
pyautogui.moveTo(boton_unirse_x, boton_unirse_y)
time.sleep(0.5)
pyautogui.click()
time.sleep(5)

# Cerrar panel de efectos (fondo)
pyautogui.moveTo(close_fondos_efectos_x, close_fondos_efectos_y)
time.sleep(0.5)
pyautogui.click()
time.sleep(1)

# Abrir chat
#pyautogui.hotkey('ctrl', 'alt', 'c')
#time.sleep(1)

# Hacer clic en el área del chat
pyautogui.click(chat_x, chat_y)
time.sleep(1)

# Hacer clic en área para asegurar foco
pyautogui.click(chat_esc_x, chat_esc_y)
time.sleep(1)

# Escribir mensaje
pyautogui.write("¡Hola! Ya estoy conectada 😊")
pyautogui.press('enter')
