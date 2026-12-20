# Student Performance Prediction System

Flask + scikit-learn app that predicts Low / Average / High academic performance from four study-habit numbers.

## Run locally
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
python ml/generate_data.py      # optional: rebuilds data/students.csv
python ml/train_model.py        # trains, prints accuracy, saves model/model.pkl
python -m pytest                # runs tests
python app.py                   # open http://127.0.0.1:5000
```

## Deploy on Vercel
```bash
npm i -g vercel
vercel          # preview
vercel --prod   # production
```
`requirements.txt` is the lean runtime list. `requirements-dev.txt` adds pandas and pytest for local work.

## How the model works
A Random Forest (100 decision trees that vote) learns from `data/students.csv`. 80% of rows train it, 20% test it.
If `model.pkl` cannot be loaded, the app retrains from the CSV automatically.
