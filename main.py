import machine
import time
import sys
import select

def get_valid_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Bitte positiven Wert eingeben.")
                continue
            return value
        except ValueError:
            print("Ungültige Eingabe. Bitte eine Zahl eingeben.")

def main():
    # Initialisierung der Onboard-LED
    # Versuch 1: Standard für Pico W und neuerdings auch oft Pico
    led_pin_name = "Unbekannt"
    led = None
    
    # System-Info ausgeben
    print()
    print(f"System: {sys.implementation}")
    
    try:
        led = machine.Pin("LED", machine.Pin.OUT)
        led_pin_name = "LED (Pico W Standard)"
        print("Erfolg: LED über 'LED' angesprochen.")
    except (TypeError, ValueError):
        pass

    # Versuch 2: Spezifisch für manche Pico W Firmware versionen
    if led is None:
        try:
            led = machine.Pin("WL_GPIO0", machine.Pin.OUT)
            led_pin_name = "WL_GPIO0"
            print("Erfolg: LED über 'WL_GPIO0' angesprochen.")
        except (TypeError, ValueError):
            pass

    # Versuch 3: Fallback für original Pico (Pin 25)
    if led is None:
        try:
            led = machine.Pin(25, machine.Pin.OUT)
            led_pin_name = "Pin 25 (Standard Pico)"
            print("Info: LED über Pin 25 angesprochen.")
        except (TypeError, ValueError):
            pass

    if led is None:
        print("FEHLER: Konnte keine Onboard-LED finden.")
        return
        
    print(f"Verwendeter Pin: {led_pin_name}")
    print("!!! WICHTIG FÜR PICO W NUTZER !!!")
    print("Wenn Sie einen Pico W haben und oben 'Pin 25' steht,")
    print("nutzen Sie die FALSCHE FIRMWARE (Standard Pico statt Pico W).")
    print("Die LED wird dann NICHT funktionieren.")
    print("Lösung: Pico W Firmware installieren (siehe README).")
    print("---------------------------------------")
    print()
    print("--- Pi Pico Blink Programm ---")
    # Konfiguration
    time_on_ms = 2000   # Dauer AN in Millisekunden
    time_off_ms = 500   # Dauer AUS in Millisekunden
    
    # Status Variablen für nicht-blockierendes Blinken
    led_state = False
    last_toggle = time.ticks_ms()
    
    # Aktuelle Zielzeit setzen (wann soll das nächste Event passieren?)
    next_toggle = time.ticks_add(last_toggle, time_on_ms if led_state else time_off_ms)

    print(f"Starte Blinken: {time_on_ms/1000}s AN, {time_off_ms/1000}s AUS.")
    print("Geben Sie eine neue Dauer (in Sekunden) ein und drücken Sie ENTER, um die Frequenz zu ändern.")
    print("Beispiel: '0.1' für schnelles Blinken.")
    print("Drücken Sie STRG+C, um das Programm zu stoppen.")

    input_poll = select.poll()
    input_poll.register(sys.stdin, select.POLLIN)

    try:
        while True:
            # 1. LED Steuerung (Nicht-blockierend)
            now = time.ticks_ms()
            if time.ticks_diff(next_toggle, now) <= 0:
                led_state = not led_state
                led.value(1 if led_state else 0)
                
                # Nächsten Schaltzeitpunkt berechnen
                delay = time_on_ms if led_state else time_off_ms
                next_toggle = time.ticks_add(now, delay)

            # 2. Eingabe prüfen (Nicht-blockierend)
            if input_poll.poll(0):
                # Es gibt Daten zu lesen
                line = sys.stdin.readline()
                if line:
                    line = line.strip()
                    if line:
                        try:
                            # Versuchen, einen float zu parsen
                            new_time = float(line)
                            if new_time > 0:
                                # Wir setzen einfach AN und AUS auf die gleiche Zeit für symmetrisches Blinken
                                # Oder wir könnten splitten, aber einfach ist besser für den Anfang.
                                time_on_ms = int(new_time * 1000)
                                time_off_ms = int(new_time * 1000)
                                print(f"-> Neue Zeit gesetzt: {new_time}s (AN/AUS)")
                                # Reset timer to apply immediately
                                next_toggle = now 
                            else:
                                print("-> Bitte positive Zahl eingeben.")
                        except ValueError:
                            print(f"-> Ungültige Eingabe: '{line}'. Bitte eine Zahl eingeben.")

            # Kurze Pause um CPU zu schonen (optional, aber gut für REPL responsiveness)
            time.sleep(0.01)
            
    except KeyboardInterrupt:
        print("\nProgramm beendet.")
        led.value(0) # LED ausschalten beim Beenden

# Alte Input-Funktion nicht mehr benötigt, aber falls mal wieder interaktiv gewünscht:
#   time_on = get_valid_float("Dauer AN (Sekunden): ")
#   time_off = get_valid_float("Dauer AUS (Sekunden): ")

if __name__ == "__main__":
    main()
