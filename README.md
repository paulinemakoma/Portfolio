# Pauline Makoma Data Science Portfolio

## Included
- Homepage
- About page
- Salary prediction prototype
- Employee feedback NLP demo
- A* robotics motion-planning demo
- Executive workforce dashboard
- Resume and contact page

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

## Customize before publishing
- Replace LinkedIn, GitHub, and email placeholders.
- Add your PDF resume and project images to `assets/`.
- Replace prototype logic with your trained model files in `models/`.
- Keep employer and employee data private. The included dashboard data is synthetic.

## Deploy
Upload this folder to GitHub, then deploy `app.py` through Streamlit Community Cloud.
