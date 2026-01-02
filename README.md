# Pi Pico Blink Programm

Dieses Projekt enthält ein MicroPython-Programm für den Raspberry Pi Pico, das die Onboard-LED blinken lässt. Die Dauer für "Licht an" und "Licht aus" kann über die Konsole eingegeben werden.

## 1. Voraussetzungen & Verkabelung

### Hardware
*   **Raspberry Pi Pico** (Standard ohne WLAN)
*   **Raspberry Pi Pico W** oder **Pico WH** (Modell 2022 mit WLAN & Headers)
*   **Micro-USB-Kabel** (für Pico) oder passendes USB-Kabel (datenfähig!)

### Verkabelung
1.  Nehmen Sie den Raspberry Pi Pico.
2.  Verbinden Sie das kleine Ende des USB-Kabels mit der USB-Buchse auf dem Pico.
3.  Verbinden Sie das große Ende des USB-Kabels mit einem freien USB-Port an Ihrem Computer.

> [!NOTE]
> Es ist keine externe LED notwendig, da wir die eingebaute LED des Pico verwenden.

## 2. Inbetriebnahme (Setup)

Damit der Pico Python-Code ausführen kann, muss MicroPython installiert sein.

### Schritt A: MicroPython installieren (falls neu)
1.  Halten Sie die **BOOTSEL-Taste** auf dem Pico gedrückt, während Sie ihn an den Computer anschließen.
2.  Der Pico meldet sich als Laufwerk `RPI-RP2` an.
3.  Laden Sie die aktuelle MicroPython `.uf2` Datei von der [offiziellen Webseite](https://micropython.org/download/rp2-pico/) herunter.
    > [!IMPORTANT]
    > **Für Pico W / WH (2022) Nutzer**:
    > Sie müssen ZWINGEND die Firmware für **"Pico W"** herunterladen.
    > Das Modell **"WH"** ist technisch identisch mit dem **"W"** (nur mit eingelöteten Stiftleisten). Nutzen Sie also die **Pico W Firmware**.
    > Laden Sie NICHT die Firmware für den normalen Pico herunter, sonst geht die LED nicht.
4.  Kopieren Sie die `.uf2` Datei auf das `RPI-RP2` Laufwerk. Der Pico startet neu.

### Schritt B: Programm übertragen
Wir empfehlen die Verwendung von **Thonny IDE** (einfachste Methode) oder **PyCharm** / **VS Code** (für Fortgeschrittene).

1.  Öffnen Sie die Datei `main.py` aus diesem Ordner in Thonny.
2.  Wählen Sie unten rechts in Thonny den Interpreter **"MicroPython (Raspberry Pi Pico)"** aus.
3.  Speichern Sie die Datei auf dem Pico:
    *   Gehen Sie auf `Datei` -> `Speichern unter...`.
    *   Wählen Sie **Raspberry Pi Pico**.
    *   Nennen Sie die Datei `main.py`.

### Schritt C: Entwicklungsumgebung (PyCharm / VS Code)
Falls Sie PyCharm oder VS Code nutzen, werden Module wie `machine` oder `utime` oft als Fehler markiert, da sie auf dem PC nicht existieren.
Um dies zu beheben, installieren Sie die MicroPython Stubs in Ihrer virtuellen Umgebung:

```bash
pip install -r requirements.txt
```
(Die Datei `requirements.txt` enthält das Paket `micropython-rp2-stubs`).

### Schritt D: PyCharm Plugin (für Upload & Ausführung)
Damit Sie den Code direkt aus PyCharm auf den Pico laden können, benötigen Sie das **MicroPython Plugin**:

1.  Öffnen Sie die PyCharm **Settings** (Einstellungen).
2.  Gehen Sie zu **Plugins** -> **Marketplace**.
3.  Suchen Sie nach **"MicroPython"** (von JetBrains) und installieren Sie es.
4.  Starten Sie PyCharm neu, falls gefordert.
5.  Konfigurieren Sie das Projekt:
    *   Öffnen Sie **Settings** -> **Languages & Frameworks** -> **MicroPython**.
    *   Haken bei **"Enable MicroPython support"** setzen.
    *   **Hinweis:** Die Auswahl **"Device type"** ist in neueren Versionen möglicherweise nicht mehr direkt vorhanden.
    *   Stattdessen finden Sie weiter unten Optionen, um die **Stubs** für die betreffende Hardware (z.B. **Raspberry Pi Pico**) zu laden/installieren. Wählen Sie diese dort aus.
    *   Device path: Lassen Sie es auf "Auto-detect" oder wählen Sie den passenden Port (z.B. `/dev/tty.usbmodem...` auf Mac).
6.  **Code ausführen:**
    *   **Hinweis:** Das Ausführen per Rechtsklick ("Flash main.py") funktioniert in neueren Versionen oft nicht mehr.
    *   Erstellen Sie stattdessen eine **Run Configuration**: Gehen Sie oben rechts auf "Current File" (oder "Edit Configurations") -> **"Edit Configurations..."**.
    *   Klicken Sie auf das **"+"** Zeichen und wählen Sie **"MicroPython"**.
    *   Wählen Sie bei "Script path" Ihre `main.py` Datei aus.
    *   Starten Sie das Programm nun über den grünen **Play-Button** oben rechts.

## 3. Programm ausführen & Bedienen

1.  Sobald der Pico Strom bekommt (USB oder Batterie), startet `main.py` **automatisch**.
2.  Die LED fängt sofort an zu blinken (Standard: 0.5s an, 0.5s aus).

79. ## 4. Taktzeiten zur Laufzeit ändern
80. 
81. Das Programm erlaubt es nun, die Blink-Frequenz während des Betriebs über die **REPL-Konsole** zu ändern.
82. 
83. 1.  Starten Sie das Programm. Die LED blinkt.
84. 2.  Klicken Sie in das Konsolen-Fenster (REPL).
85. 3.  Geben Sie eine Zahl (Dauer in Sekunden) ein, z.B. `0.1` für sehr schnelles Blinken.
86. 4.  Drücken Sie **ENTER**.
87. 5.  Die LED blinkt sofort mit der neuen Geschwindigkeit.
88. 
89. Beispiel-Eingaben:
90. *   `0.1` -> Blinkt 10x pro Sekunde
91. *   `1`   -> Blinkt 1x pro Sekunde (langsam)
92. *   `0.05` -> Stroboskop-Effekt
93. 
94. (Die Änderungen sind temporär und werden beim Neustart zurückgesetzt).

## 5. Fehlersuche (Troubleshooting)

### LED leuchtet nicht (Pico W / WH)
Wenn Sie einen **Raspberry Pi Pico W** oder **WH** haben und die LED nicht blinkt:
1.  **Falsche Firmware**: Haben Sie versehentlich die Firmware für den normalen Pico installiert?
    *   Lösung: Laden Sie die Firmware speziell für **"Pico W"** herunter und installieren Sie diese erneut (BOOTSEL gedrückt halten beim Einstecken).
2.  **Pin-Zuordnung**: Das Programm sucht automatisch nach `LED`, `WL_GPIO0` und Pin `25`. Schauen Sie in die Konsolenausgabe (wenn am PC angeschlossen).

### MicroPython fehlt in Run Configurations
Wenn Sie keine MicroPython-Konfiguration erstellen können oder diese nicht funktioniert:
1.  Gehen Sie zu **Settings** -> **Languages & Frameworks** -> **MicroPython**.
2.  Ist der Haken bei **"Enable MicroPython support"** gesetzt?
    *   **Nein?** -> Setzen und auf "Apply" klicken.
    *   **Ja?** -> Entfernen Sie den Haken, klicken Sie "Apply", setzen Sie ihn erneut und klicken Sie wieder "Apply". (Manchmal "hängt" die Einstellung).
3.  Stellen Sie sicher, dass die korrekten **Stubs** (für Raspberry Pi Pico) geladen und ausgewählt sind (siehe oben).
4.  Eventuell PyCharm neu starten.
