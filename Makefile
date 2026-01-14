setup:
    pip install -r requirements.txt

run:
    streamlit run dashboards/dashboard.py

db:
    python notebooks/build_database.py
