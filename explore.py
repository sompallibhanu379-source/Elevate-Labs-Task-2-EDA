"""Explore all Titanic records without filtering the high fares."""
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

root = Path(__file__).resolve().parent
data = pd.read_csv(root / 'titanic.csv')
cols = ['age', 'fare', 'sibsp', 'parch', 'pclass', 'survived']
numeric = data[cols]
stats = numeric.describe().T.rename(columns={'50%':'median'})
stats['missing'] = numeric.isna().sum()
stats['skewness'] = numeric.skew()
stats.to_csv(root / 'statistics.csv')
print(stats[['mean','median','std','missing','skewness']])
sns.set_theme(style='whitegrid')
labels = ['Age', 'Fare', 'Siblings or spouses', 'Parents or children', 'Passenger class', 'Survived (1 = yes)']
for kind in ['histograms','boxplots']:
    fig, axes = plt.subplots(2, 3, figsize=(12, 6), layout='constrained')
    for ax, col, label in zip(axes.flat, cols, labels):
        x = data[col].dropna()
        if kind == 'histograms':
            sns.histplot(x=x, discrete=x.nunique()<12, bins=24, color='#087c80', ax=ax)
        else:
            sns.boxplot(x=x, color='#56bbb0', fliersize=3, ax=ax)
        ax.set(title=label, xlabel='')
    fig.savefig(root / f'{kind}.png', dpi=150)
    plt.close(fig)
corr = numeric.corr()
fig, ax = plt.subplots(figsize=(8, 6), layout='constrained')
sns.heatmap(corr, ax=ax, annot=True, fmt='.2f', cmap='vlag', vmin=-1, vmax=1, square=True)
ax.set_title('Pearson correlations across available pairs', pad=15)
fig.savefig(root / 'correlations.png', dpi=150)
print(corr.survived)
groups = data.groupby(['pclass','sex']).survived.agg(['size','sum','mean']).reset_index()
groups.columns = ['class','sex','passengers','survivors','rate']
assert groups.passengers.sum() == len(data)
groups.to_csv(root / 'survival.csv', index=False)
print(groups)
print(data.groupby('pclass').survived.mean())
groups['class'] = groups['class'].astype(str)
chart = px.bar(groups, x='class', y='rate', color='sex', barmode='group',
               hover_data=['passengers','survivors'], title='Survival by ticket class and sex',
               color_discrete_sequence=['#087c80','#d67442'], text_auto='.1%')
chart.update_yaxes(tickformat='.0%', range=[0,1.1], title='Survival rate')
chart.write_html(root / 'survival.html', include_plotlyjs=True)
