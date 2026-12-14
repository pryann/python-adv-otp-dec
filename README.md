
```
A scriptek futtatásához a powershell Execution Policyjét át kell állítani: 
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Unrestricted

Virtuális környezetet kell létrehozni
python -m venv venv

A  virtuális környezetbe be kell lépni
.\venv\Scripts\activate

ha ki akarunk lépni  belőle:
.\venv\Scripts\deactivate

Csomag telepítése:
pip install pandas

Függőségek fájlba írása:
pip freeze > requirements.txt

Függőségek  telepítése requirements fileból:
pip install -r .\requirements.txt

pip alternatívák
https://python-poetry.org/

VSCode extensionök:
- python
- ruff
- code runner
- material  design icon theme

VSCODE bellítások:
- eol:  \n
- format on save:  on
python:
- autoImportCompletions: on
code runner:
- clear previus output: on
- show execution message: off

Inicializálás már meglévő projekt esetében:
uv init --bare

Függőség hozzáadása, ha nem volt venv akkor automatikusan  létrehozza
uv add pandas

Függőségi csoport, például fejlesztői függőség hozzáadása
uv add ruff --dev

Ruff telepíthető globálisan is, és a uvx-el is futtatható:
https://docs.astral.sh/ruff/installation/
```
