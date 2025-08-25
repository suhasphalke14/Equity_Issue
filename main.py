import pandas as pd
from nsepython import nse_events
from flask import Flask, render_template

app = Flask(__name__)

def get_corporate_announcements():
    """
    Fetches corporate announcements from NSE.
    """
    try:
        events_df = nse_events()
        return events_df
    except Exception as e:
        print(f"Error fetching data: {e}")
        return pd.DataFrame()

def categorize_announcements(df):
    """
    Categorizes corporate announcements based on keywords in the 'purpose' column.
    """
    if df.empty:
        return df

    categories = {
        'Dividend': ['Dividend'],
        'Bonus': ['Bonus'],
        'Stock Split': ['Split', 'Sub-division'],
        'Merger/Amalgamation': ['Merger', 'Amalgamation', 'Scheme of Arrangement'],
        'Acquisition': ['Acquisition'],
        'AGM/EGM': ['Annual General Meeting', 'Extra-ordinary General Meeting', 'AGM', 'EGM'],
        'Financial Results': ['Financial Results'],
        'Board Meeting': ['Board Meeting']
    }

    def get_category(purpose):
        for category, keywords in categories.items():
            for keyword in keywords:
                if keyword.lower() in purpose.lower():
                    return category
        return 'Miscellaneous'

    df['Category'] = df['purpose'].apply(get_category)
    return df

# Fetch and categorize data once at startup
announcements_df = get_corporate_announcements()
categorized_df = categorize_announcements(announcements_df)

@app.route('/')
def index():
    return render_template('index.html',
                           columns=categorized_df.columns,
                           data=categorized_df.values.tolist())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
