# Community Detection in Networks by Spectral Clustering

Progetto 19: recupero di comunità in reti tramite autovettori del Laplaciano.

- [`report.md`](report.md): report, aggiornato passo passo
- [`assignment.md`](assignment.md): traccia originale

## Come eseguirlo
Serve Python 3. Dalla cartella del progetto:

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py                  # Windows: stesso comando
```

Per cambiare configurazione, modifica le variabili all'inizio di `run.py`.

Diagramma di recupero (M4): `python m4.py`, salva `figures/m4_recupero.png`.

Misure di qualità (M5): `python m5.py`, stampa la tabella.
