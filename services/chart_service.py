
import pandas as pd
import plotly.express as px

from services.database_service import execute_query


# Format column names for chart labels
def format_label(column):

    return column.replace("_", " ").title()


# Automatically select chart type
def detect_chart_type(df):

    if df is None or df.empty:
        return "none"

    if len(df) == 1:
        return "metric"

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    time_columns = [
        col for col in df.columns
        if col.lower() in [
            "year",
            "month",
            "month_name",
            "order_date",
            "date",
            "year_month",
            "quarter"
        ]
    ]

    # Time-based data
    if time_columns:

        metrics = [
            col for col in numeric_columns
            if col not in time_columns
        ]

        if metrics:
            return "line"

    # Category-based comparison
    if categorical_columns and numeric_columns:
        return "bar"

    # Relationship between numeric variables
    if len(numeric_columns) >= 2:
        return "scatter"

    return "none"


# Generate chart automatically
def generate_chart(df, chart_type="auto"):

    if df is None or df.empty:
        return None

    df = df.copy()

    if chart_type == "auto":
        chart_type = detect_chart_type(df)

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    time_columns = [
        col for col in df.columns
        if col.lower() in [
            "year",
            "month",
            "month_name",
            "order_date",
            "date",
            "year_month",
            "quarter"
        ]
    ]

    fig = None

    # Bar chart
    if chart_type == "bar":

        if categorical_columns and numeric_columns:

            x = categorical_columns[0]
            y = numeric_columns[0]

            chart_data = df.head(30)

            fig = px.bar(
                chart_data,
                x=x,
                y=y,
                color=x,
                title=f"{format_label(y)} by "
                      f"{format_label(x)}"
            )

    # Line chart
    elif chart_type == "line":

        metrics = [
            col for col in numeric_columns
            if col not in time_columns
        ]

        if time_columns and metrics:

            x = time_columns[0]
            y = metrics[0]

            chart_data = df.copy()

            if x.lower() == "month_name":

                month_order = [
                    "January", "February", "March",
                    "April", "May", "June",
                    "July", "August", "September",
                    "October", "November", "December"
                ]

                chart_data[x] = pd.Categorical(
                    chart_data[x],
                    categories=month_order,
                    ordered=True
                )

            sort_columns = [x]

            if "year" in df.columns and "month" in df.columns:
                sort_columns = ["year", "month"]

                chart_data["period"] = pd.to_datetime(
                    {
                        "year": chart_data["year"],
                        "month": chart_data["month"],
                        "day": 1
                    }
                )

                x = "period"

            chart_data = chart_data.sort_values(
                sort_columns
            )

            fig = px.line(
                chart_data,
                x=x,
                y=y,
                markers=True,
                title=f"{format_label(y)} Trend"
            )

    # Pie chart
    elif chart_type == "pie":

        if categorical_columns and numeric_columns:

            names = categorical_columns[0]
            values = numeric_columns[0]

            # Pie charts cannot represent negative values
            if (
                df[values].ge(0).all()
                and df[values].sum() > 0
            ):

                fig = px.pie(
                    df,
                    names=names,
                    values=values,
                    hole=0.4,
                    title=f"{format_label(values)} Distribution"
                )

    # Scatter plot
    elif chart_type == "scatter":

        if len(numeric_columns) >= 2:

            x = numeric_columns[0]
            y = numeric_columns[1]

            fig = px.scatter(
                df,
                x=x,
                y=y,
                title=f"{format_label(x)} vs "
                      f"{format_label(y)}"
            )

    # Apply professional chart styling
    if fig is not None:

        fig.update_layout(
            template="plotly_white",
            height=450,
            margin=dict(
                l=30,
                r=30,
                t=60,
                b=30
            ),
            font=dict(size=13),
            hovermode="closest"
        )

    return fig


# Test chart generation
if __name__ == "__main__":

    query = """
        SELECT
            category,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit
        FROM sales
        GROUP BY category
        ORDER BY total_sales DESC
    """

    df = execute_query(query)

    print("\nBusiness Data:")
    print(df)

    chart_type = detect_chart_type(df)

    print("\nDetected Chart Type:", chart_type)

    fig = generate_chart(df)

    if fig is not None:

        print("Chart generated successfully!")

        fig.show(renderer="browser")

    else:

        print("No suitable chart available.")
