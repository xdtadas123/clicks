# Automacijos įrankis
Paprasta, bet praktiška prog., kuri įrašo pikselių pozicijas, vėliau leidžia replikuoti repetyvias operacijas.

## 1. Reikalavimai

1.Reikalavimai:
   ```bash
   pip install -r requirements.txt
   ```

## 2. Katalogas, (žinoma path galima ir individualų pasidaryti)

```text
projektas/
├─ requirements.txt
├─ log_clicks.py
├─ play_clicks.py
└─ clicks.txt      (atsiras po log_clicks.py paleidimo)
```

## 3. Paleidimas

**Įrašyti paspaudimus** į `clicks.txt`:
```bash
python log_clicks.py
```
Paspausk `Esc`, kad sustabdytum.

**Atkurti paspaudimus** iš `clicks.txt`:
```bash
python play_clicks.py
```

## 4. Kaip pasidaryti .exe

1. Reikia `pyinstaller`:
   ```bash
   pip install pyinstaller
   ```

2. Tada:
   ```bash
   pyinstaller --onefile log_clicks.py
   pyinstaller --onefile play_clicks.py
   ```
