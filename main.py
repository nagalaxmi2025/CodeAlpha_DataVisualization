import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# KPI Values
total_titles = len(df)
movies = len(df[df['type'] == 'Movie'])
tv_shows = len(df[df['type'] == 'TV Show'])
countries = df['country'].nunique()

# Data
type_counts = df['type'].value_counts()

top_ratings = df['rating'].value_counts().head(10)

release_trend = df['release_year'].value_counts().sort_index()

top_countries = (
    df['country']
    .dropna()
    .value_counts()
    .head(10)
)

# Dashboard Layout
fig = make_subplots(
    rows=2,
    cols=2,
    specs=[
        [{"type": "domain"}, {"type": "xy"}],
        [{"type": "xy"}, {"type": "xy"}]
    ],
    subplot_titles=(
        "Movies vs TV Shows",
        "Top Ratings",
        "Content Released Over Years",
        "Top Countries"
    )
)


# Pie Chart
fig.add_trace(
    go.Pie(
        labels=type_counts.index,
        values=type_counts.values,
        hole=0.5
    ),
    row=1,
    col=1
)

# Ratings Bar
fig.add_trace(
    go.Bar(
        x=top_ratings.index,
        y=top_ratings.values
    ),
    row=1,
    col=2
)

# Release Trend
fig.add_trace(
    go.Scatter(
        x=release_trend.index,
        y=release_trend.values,
        mode="lines+markers"
    ),
    row=2,
    col=1
)

# Countries
fig.add_trace(
    go.Bar(
        x=top_countries.values,
        y=top_countries.index,
        orientation="h"
    ),
    row=2,
    col=2
)    
fig.update_layout(
    title={
        "text": "🎬 NETFLIX DATA ANALYTICS DASHBOARD",
        "x": 0.5,
        "font": {"size": 28}
    },
    template="plotly_dark",
    height=900,
    width=1400,
    showlegend=True,
    paper_bgcolor="#0d1117",
    plot_bgcolor="#0d1117"
)

fig.write_html("Netflix_Dashboard.html")
fig.show()