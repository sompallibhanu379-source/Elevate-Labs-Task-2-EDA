# Interview practice · Exploratory data analysis

1. **Why use EDA?** To understand patterns, missing values and possible data errors before modeling.
2. **How do boxplots help?** The middle line is the median. The box covers the middle half. Dots beyond the whiskers deserve review.
3. **What is correlation?** Pearson correlation measures linear association from −1 to +1. It helps compare variables but cannot prove causation.
4. **How do you detect skew?** Look for a long tail and compare mean and median. Fare has a long right tail and skewness of 4.79.
5. **What is multicollinearity?** Predictors overlap so strongly that individual effects become difficult to estimate. Avoid using both class and its duplicate code pclass.
6. **Which tools?** Pandas for tables, Matplotlib and Seaborn for plots, Plotly for interactive comparisons.
7. **Example of EDA finding a problem?** The age count was only 714 out of 891. Dropping every incomplete record would lose information, so age summaries use known ages while survival rates use every row.
8. **Why visualize in ML?** Plots reveal clusters, unusual values and curved patterns that summary numbers can hide.
