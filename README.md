# Absenteeism Prediction API

Predicts whether a worker's absence will cost a full workday (8 hours or more), using a small decision tree served through a FastAPI REST API.

**Live API:** https://absenteeism-prediction-api.onrender.com/docs

It runs on a free server that sleeps when unused, so the first visit can take about a minute.

## Results

| Measure | Score |
|---|---|
| Accuracy on training data | 83% |
| Accuracy on hidden test data | 84% |
| Always guessing "short" | 64% |
| Full-day absences caught | 46 of 51 |

## Files

- `model.ipynb`: data checks, training and evaluation
- `app.py`: the REST API
- `model.joblib`: the trained model
- `requirements.txt`: the packages needed

## Run it locally

```
pip install -r requirements.txt
python -m uvicorn app:app --reload
```

Then open http://127.0.0.1:8000/docs

## Example

`POST /predict`

```json
{
  "reason": 28,
  "transport_expense": 179,
  "distance": 51,
  "age": 38,
  "workload": 239.554,
  "bmi": 31,
  "education": 1,
  "children": 0,
  "pets": 0
}
```

Response:

```json
{"full_day": 0, "meaning": "Short"}
```

## Data

An adapted version of the [UCI Absenteeism at work dataset](https://archive.ics.uci.edu/dataset/445/absenteeism+at+work) (Andrea Martiniano, Ricardo Pinto Ferreira and Renato Jose Sassi, CC BY 4.0).
