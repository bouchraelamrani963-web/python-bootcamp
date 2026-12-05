# python-bootcamp
Mijn Python Bootcamp leerproject en oefeningen.


## Virtuele omgeving

Maak in de hoofdmap van het project een virtuele omgeving met:

~~~powershell
py -m venv .venv
~~~

Activeer de omgeving in PowerShell met:

~~~powershell
.\.venv\Scripts\Activate.ps1
~~~

Controleer pip met:

~~~powershell
python -m pip --version
~~~

De map .venv bevat de projectgebonden Python-pakketten en wordt niet naar GitHub gepusht.


## Tests uitvoeren

Voer vanuit de hoofdmap van python-bootcamp uit:

```powershell
py -m unittest discover -s inventory-project -p "test_*.py" -v 
```




## Module 18 – Automatische tests
Om de automatische tests van module 18 uit te voeren:

1. Open de terminal in de hoofdmap python-bootcamp.
2. Voer het volgende commando uit:

   py -m unittest discover -s module-18 -p "test_*.py" -v

De tests controleren of geldige bedragen worden geaccepteerd en ongeldige bedragen worden afgewezen.
