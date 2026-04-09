# Titanic Survival Analysis - Exploratory Data Analysis

## Project overview
This project presents an exploratory data analysis (EDA) of the Titanic passenger dataset with the objective of identifying key demographic and socio-economic factors that influenced survival outcomes during the disaster. The analysis focuses on descriptive analytics, pattern discovery, and clear interpretation of results supported by data visualizations.


## Data source
The dataset used in this project was obtained from Kaggle: https://www.kaggle.com/datasets/yasserh/titanic-dataset

The raw dataset contains passenger-level records from the RMS Titanic, including the following variables:
- Survival status (survived / not survived)
- Passenger class (1st, 2nd, 3rd)
- Gender
- Age
- Ticket fare
- Family-related features (number of siblings/spouses and parents/children onboard)
- Embarkation port


## Analysis scope
The analysis addresses questions such as:
- How did survival outcomes differ across gender and age groups?
- What role did passenger class and ticket fare play in survival likelihood?
- How did family size and travel companionship influence survival?
- Are survival patterns consistent across different passenger segments?
- Which variables show the strongest associations with survival outcomes?


## Key findings
- Gender was the strongest factor associated with survival, with women exhibiting significantly higher survival rates across all classes.
- Survival outcomes were strongly stratified by passenger class, reflecting socio-economic inequalities.
- Ticket fare was positively associated with survival likelihood and served as a proxy for socio-economic status.
- Higher survival rates were observed among small family units, while survival declined sharply for large families.
- Traveling with family provided only a modest survival advantage compared to traveling alone.


## Tools
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLite / SQL
- SQLAlchemy
- Streamlit


## Repository structure
- `project_5.ipynb` - main exploratory data analysis notebook
- `plots/` - exported visualizations from analysis
- `data/` - data directory containing raw, processed, and database files  
  - `Titanic-Dataset.csv` - raw dataset (source data)  
  - `Titanic_Feature_Engineered.csv` - cleaned and feature-engineered dataset  
  - `titanic_database.db` - SQLite database used for analysis and dashboard  
- `titanic_dashboard.py` - Streamlit dashboard for interactive data exploration
- `style.css` - custom dashboard styling
- `requirements.txt` - Python dependencies
- `README.md` - project documentation

