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




