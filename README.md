# Exploratory analysis — Thessaloniki Airbnb listings

Small workspace for **exploratory data analysis** on [Inside Airbnb](https://insideairbnb.com/get-the-data/) listings for **Thessaloniki (Central Macedonia, Greece)**. It includes the raw `listings.csv`, a cleaned export, summary stats, reproducible Python scripts, and Jupyter notebooks for profiling and charts.

---

## Quick setup

```powershell
cd first-eda-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

Open `notebooks/03_thessaloniki_eda.ipynb` for the full run (load → clean → stats → plots → insights). Use `notebooks/01_eda_template.ipynb` as a shorter starter for the same dataset.

---

## Repo layout

| Path | Purpose |
|------|---------|
| `data/` | Raw CSV, cleaned CSV, descriptive-stats export, insights JSON |
| `notebooks/` | `01` starter template, `02` cleaning/stats script companion, `03` full EDA notebook |
| `requirements.txt` | `pandas`, `numpy`, `matplotlib`, `seaborn`, `jupyter` |

---

## GitHub (optional)

```powershell
git remote add origin https://github.com/<you>/<repo>.git   # or: git remote set-url origin <url>
git push -u origin main
```

Profile: [IThanasis](https://github.com/IThanasis).
