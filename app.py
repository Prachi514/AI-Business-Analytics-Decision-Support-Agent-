
import streamlit as st
import pandas as pd
import plotly.express as px

from config import DATABASE_PATH, GOOGLE_API_KEY
from services.database_service import (
    execute_query,
    create_database
)
from services.chart_service import generate_chart
from workflows.agent_workflow import run_workflow


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Business Analytics & Decision Support Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.block-container {padding-top: 2.5rem; padding-bottom: 2rem; max-width: 1600px;}
[data-testid="stSidebar"] {background: #101827; border-right: 1px solid #263349;}
[data-testid="stMetric"] {background: linear-gradient(135deg,#19243a,#141c30); border: 1px solid #334155; padding: 18px; border-radius: 16px; min-height: 115px;}
[data-testid="stMetricValue"] {font-size: clamp(18px, 2vw, 30px); font-weight: 700; color: #a5b4fc;}
[data-testid="stMetricLabel"] {color: #cbd5e1;}
[data-testid="stPlotlyChart"] {background: #151e30; border: 1px solid #263349; border-radius: 16px; padding: 8px;}
.stButton > button, .stDownloadButton > button {border-radius: 10px; border: 1px solid #475569;}
.stButton > button:hover {border-color: #818cf8; color: #a5b4fc;}
.hero {background: linear-gradient(110deg,#202c52,#17213a 65%,#30254b); border: 1px solid #39466b; border-radius: 20px; padding: 26px; margin-bottom: 20px;}
.hero h1 {font-size: 2rem; margin: 0; padding: 0; color: #f8fafc;}
.hero p {color: #cbd5e1; margin: 8px 0 0;}
.eyebrow {color: #a5b4fc; font-size: .8rem; font-weight: 700; letter-spacing: .13em;}
</style>
""", unsafe_allow_html=True)

PALETTE = ["#818cf8", "#38bdf8", "#a78bfa", "#2dd4bf", "#fbbf24"]

def style_chart(fig):
    fig.update_layout(template="plotly_dark", paper_bgcolor="#151e30",
                      plot_bgcolor="#151e30", font_color="#e2e8f0",
                      margin=dict(l=25,r=25,t=65,b=35),
                      legend_title_text="", hoverlabel=dict(bgcolor="#263349"))
    fig.update_xaxes(gridcolor="#29364b", automargin=True)
    fig.update_yaxes(gridcolor="#29364b", automargin=True)
    return fig


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

if not DATABASE_PATH.exists():

    with st.spinner("Initializing database..."):

        try:
            create_database()

        except Exception as e:
            st.error(f"Database initialization failed: {e}")
            st.stop()


# ==========================================
# LOAD BUSINESS DATA
# ==========================================

@st.cache_data
def load_business_data():

    df = execute_query("SELECT * FROM sales")

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    return df


df = load_business_data()


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📊 AI Business Analytics & Decision Support Agent")

    st.caption(
        "Business Analytics & Decision Support"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Business Dashboard",
            "AI Business Assistant",
            "About Project"
        ]
    )

    st.divider()

    st.subheader("System Status")

    st.success("Database Connected")

    if GOOGLE_API_KEY:
        st.success("Gemini API Configured")
    else:
        st.warning("Gemini API Key Missing")

    st.info("LangGraph Multi-Agent Workflow")

    st.divider()

    st.caption("Powered by Gemini, LangChain, LangGraph, SQLite and Plotly")


# ==========================================
# BUSINESS DASHBOARD
# ==========================================

if page == "Business Dashboard":

    st.markdown('<div class="hero"><div class="eyebrow">BUSINESS INTELLIGENCE / OVERVIEW</div><h1>Business Performance Dashboard</h1><p>Monitor revenue, profitability and customer performance in one place.</p></div>', unsafe_allow_html=True)

    # --------------------------------------
    # FILTERS
    # --------------------------------------

    st.sidebar.subheader("Dashboard Filters")

    years = sorted(
        df["year"].dropna().unique().tolist()
    )

    regions = sorted(df["region"].dropna().unique().tolist())
    categories = sorted(df["category"].dropna().unique().tolist())
    min_date = df["order_date"].min().date()
    max_date = df["order_date"].max().date()
    defaults = {"filter_years": years, "filter_regions": regions,
                "filter_categories": categories, "filter_dates": (min_date, max_date)}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    def reset_filters():
        for key, value in defaults.items():
            st.session_state[key] = value

    st.sidebar.button("Reset all filters", on_click=reset_filters, use_container_width=True)
    selected_years = st.sidebar.multiselect("Year", years, key="filter_years")
    selected_regions = st.sidebar.multiselect("Region", regions, key="filter_regions")
    selected_categories = st.sidebar.multiselect("Category", categories, key="filter_categories")
    dates = st.sidebar.date_input("Order date range", min_value=min_date, max_value=max_date, key="filter_dates")
    if not isinstance(dates, (tuple, list)) or len(dates) != 2:
        st.info("Select both a start and end date.")
        st.stop()
    filtered_df = df[
        df["year"].isin(selected_years)
        & df["region"].isin(selected_regions)
        & df["category"].isin(selected_categories)
        & df["order_date"].dt.normalize().between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))
    ].copy()
    st.caption(f"{len(filtered_df):,} matching transactions · {dates[0]} to {dates[1]}")

    if filtered_df.empty:
        st.warning("No data matches the selected filters.")
        st.stop()

    # --------------------------------------
    # KPI CALCULATIONS
    # --------------------------------------

    total_sales = filtered_df["sales"].sum()

    total_profit = filtered_df["profit"].sum()

    total_orders = filtered_df[
        "order_id"
    ].nunique()

    total_customers = filtered_df[
        "customer_id"
    ].nunique()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    # --------------------------------------
    # KPI CARDS
    # --------------------------------------

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "💰 Total Revenue",
        f"${total_sales:,.2f}"
    )

    col2.metric(
        "📈 Total Profit",
        f"${total_profit:,.2f}"
    )

    col3.metric(
        "🛒 Total Orders",
        f"{total_orders:,}"
    )

    col4.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

    col5.metric(
        "🎯 Profit Margin",
        f"{profit_margin:.2f}%"
    )

    st.markdown("### Executive insights")
    c1, c2, c3 = st.columns(3)
    best_category = filtered_df.groupby("category")["sales"].sum().idxmax()
    best_region = filtered_df.groupby("region")["sales"].sum().idxmax()
    worst_sub = filtered_df.groupby("sub_category")["profit"].sum().idxmin()
    c1.info(f"Leading category: **{best_category}**")
    c2.info(f"Leading region: **{best_region}**")
    c3.info(f"Lowest-profit subcategory: **{worst_sub}**")
    st.caption("Calculated from the selected dashboard filters.")
    st.divider()

    # --------------------------------------
    # MONTHLY SALES TREND
    # --------------------------------------

    monthly_sales = (
        filtered_df
        .groupby(["year", "month"], as_index=False)
        [["sales", "profit"]]
        .sum()
    )

    monthly_sales["period"] = pd.to_datetime({
        "year": monthly_sales["year"],
        "month": monthly_sales["month"],
        "day": 1
    })

    monthly_sales = monthly_sales.sort_values(
        "period"
    )

    trend_metric = st.radio("Trend metric", ["Both", "Revenue", "Profit"], horizontal=True)
    trend_columns = {"Both": ["sales", "profit"], "Revenue": ["sales"], "Profit": ["profit"]}[trend_metric]
    fig_trend = px.line(
        monthly_sales,
        x="period",
        y=trend_columns,
        color_discrete_map={"sales": PALETTE[0], "profit": PALETTE[1]},
        markers=True,
        title="Monthly Revenue and Profit Trend",
        labels={
            "period": "Month",
            "value": "Amount ($)",
            "variable": "Metric"
        }
    )

    st.plotly_chart(
        style_chart(fig_trend),
        use_container_width=True
    )

    # --------------------------------------
    # CATEGORY AND REGION PERFORMANCE
    # --------------------------------------

    col1, col2 = st.columns(2)

    category_data = (
        filtered_df
        .groupby("category", as_index=False)
        [["sales", "profit"]]
        .sum()
    )

    fig_category = px.bar(
        category_data,
        x="category",
        y=["sales", "profit"],
        barmode="group",
        color_discrete_sequence=PALETTE,
        title="Sales and Profit by Category",
        labels={
            "category": "Category",
            "value": "Amount ($)",
            "variable": "Metric"
        }
    )

    col1.plotly_chart(
        style_chart(fig_category),
        use_container_width=True
    )

    region_data = (
        filtered_df
        .groupby("region", as_index=False)
        [["sales", "profit"]]
        .sum()
    )

    fig_region = px.bar(
        region_data,
        x="region",
        y="sales",
        color="region",
        color_discrete_sequence=PALETTE,
        title="Revenue by Region"
    )

    col2.plotly_chart(
        style_chart(fig_region),
        use_container_width=True
    )

    # --------------------------------------
    # CUSTOMER AND PRODUCT ANALYSIS
    # --------------------------------------

    col3, col4 = st.columns(2)

    segment_data = (
        filtered_df
        .groupby("segment", as_index=False)
        ["sales"]
        .sum()
    )

    if (
        segment_data["sales"].ge(0).all()
        and segment_data["sales"].sum() > 0
    ):

        fig_segment = px.pie(
            segment_data,
            names="segment",
            values="sales",
            hole=0.65,
            color_discrete_sequence=PALETTE,
            title="Revenue by Customer Segment"
        )

        col3.plotly_chart(
            style_chart(fig_segment),
            use_container_width=True
        )

    top_n = col4.select_slider("Number of products", options=[5, 10, 15, 20], value=10)
    top_products = (
        filtered_df
        .groupby("product_name", as_index=False)
        ["sales"]
        .sum()
        .nlargest(top_n, "sales")
        .sort_values("sales")
    )

    fig_products = px.bar(
        top_products,
        x="sales",
        y="product_name",
        orientation="h",
        color_discrete_sequence=[PALETTE[0]],
        title="Top Products by Revenue"
    )

    col4.plotly_chart(
        style_chart(fig_products),
        use_container_width=True
    )

    # --------------------------------------
    # SUBCATEGORY PROFITABILITY
    # --------------------------------------

    subcategory_data = (
        filtered_df
        .groupby("sub_category", as_index=False)
        ["profit"]
        .sum()
        .sort_values("profit")
    )

    subcategory_data["status"] = (
        subcategory_data["profit"]
        .apply(
            lambda x: "Profit" if x >= 0 else "Loss"
        )
    )

    fig_profit = px.bar(
        subcategory_data,
        x="profit",
        y="sub_category",
        color="status",
        orientation="h",
        title="Subcategory Profitability",
        color_discrete_map={
            "Profit": "#16a34a",
            "Loss": "#dc2626"
        }
    )

    st.plotly_chart(
        style_chart(fig_profit),
        use_container_width=True
    )

    # --------------------------------------
    # DATA PREVIEW AND DOWNLOAD
    # --------------------------------------

    st.subheader("Business Data Explorer")

    st.write(
        f"Total matching records: {len(filtered_df):,}"
    )

    search = st.text_input("Search products or order IDs")
    explorer = filtered_df
    if search.strip():
        explorer = filtered_df[filtered_df["product_name"].astype(str).str.contains(search, case=False, regex=False, na=False) | filtered_df["order_id"].astype(str).str.contains(search, case=False, regex=False, na=False)]
    st.caption(f"{len(explorer):,} search results")
    preview_limit = st.selectbox("Preview rows", [100, 500, 1000])
    st.dataframe(
        explorer.head(preview_limit),
        use_container_width=True
    )

    st.download_button(
        label="Download Filtered Data",
        data=explorer.to_csv(index=False).encode("utf-8"),
        file_name="business_report.csv",
        mime="text/csv"
    )


# ==========================================
# AI BUSINESS ASSISTANT
# ==========================================

elif page == "AI Business Assistant":

    st.markdown('<div class="hero"><div class="eyebrow">GENERATIVE AI / ASSISTANT</div><h1>AI Business Assistant</h1><p>Ask questions, explore data and discover business insights.</p></div>', unsafe_allow_html=True)

    st.caption(
        "Ask business questions using natural language."
    )

    st.info(
        "The assistant automatically selects the SQL, "
        "Analytics, Decision Support or RAG Agent. "
        "AI queries use the full database, independently "
        "of dashboard filters."
    )

    if not GOOGLE_API_KEY:

        st.error(
            "Please configure GOOGLE_API_KEY in your .env file."
        )

        st.stop()

    # --------------------------------------
    # DISPLAY AI RESPONSE
    # --------------------------------------

    def display_response(response, message_id):

        result = response.get("result", {})

        st.caption(
            f"Selected Agent: {response.get('agent', 'Unknown')}"
        )

        if not result.get("success", False):

            st.error(
                result.get("error", "Something went wrong.")
            )

            return

        if "analysis_question" in result:

            with st.expander("Analytical Question"):

                st.write(
                    result["analysis_question"]
                )

        if "sql" in result:

            with st.expander("View Generated SQL"):

                st.code(
                    result["sql"],
                    language="sql"
                )

        if "data" in result:

            result_df = result["data"]

            st.subheader("Business Data")

            if len(result_df) == 1:

                columns = st.columns(
                    min(len(result_df.columns), 4)
                )

                for i, column in enumerate(
                    result_df.columns
                ):

                    value = result_df.iloc[0][column]

                    if pd.isna(value):
                        value = "N/A"

                    elif pd.api.types.is_number(value):
                        value = f"{value:,.2f}"

                    columns[i % len(columns)].metric(
                        column.replace("_", " ").title(),
                        str(value)
                    )

            else:

                st.dataframe(
                    result_df,
                    use_container_width=True
                )

                chart_type = st.selectbox(
                    "Visualization Type",
                    [
                        "auto",
                        "bar",
                        "line",
                        "pie",
                        "scatter"
                    ],
                    key=f"chart_type_{message_id}"
                )

                try:

                    fig = generate_chart(
                        result_df,
                        chart_type
                    )

                    if fig is not None:

                        st.plotly_chart(
                            style_chart(fig),
                            use_container_width=True,
                            key=f"chart_{message_id}"
                        )

                    else:

                        st.caption(
                            "No suitable chart for this selection."
                        )

                except Exception:

                    st.warning(
                        "Unable to visualize this result."
                    )

            st.download_button(
                "Download Query Results",
                data=result_df.to_csv(index=False).encode("utf-8"),
                file_name="ai_query_results.csv",
                mime="text/csv",
                key=f"download_{message_id}"
            )

        if "insights" in result:

            st.subheader("Business Insights")

            st.markdown(
                result["insights"]
            )

        if "decisions" in result:

            st.subheader(
                "Strategic Recommendations"
            )

            st.markdown(
                result["decisions"]
            )

        if "answer" in result:

            st.markdown(
                result["answer"]
            )

        if "sources" in result:

            with st.expander("Retrieved Sources"):

                for source in result["sources"]:
                    st.write(f"📄 {source}")


    # --------------------------------------
    # CLEAR CHAT
    # --------------------------------------

    if st.sidebar.button("Clear Chat History"):

        st.session_state.messages = []

        st.rerun()

    # --------------------------------------
    # EXAMPLE QUESTIONS
    # --------------------------------------

    st.markdown("### Quick questions")
    suggestions = [("Revenue overview", "What is the total revenue and profit?"),
                   ("Category insights", "Analyze sales and profit by category."),
                   ("Profit strategy", "How can we improve overall profitability?"),
                   ("Discount policy", "What is our company discount policy?")]
    quick_question = None
    cols = st.columns(2)
    for i, (label, prompt) in enumerate(suggestions):
        if cols[i % 2].button(label, key=f"suggestion_{i}", use_container_width=True):
            quick_question = prompt

    # --------------------------------------
    # CHAT HISTORY
    # --------------------------------------

    for i, message in enumerate(
        st.session_state.messages
    ):

        with st.chat_message(message["role"]):

            if message["role"] == "user":

                st.write(message["content"])

            else:

                display_response(
                    message["response"],
                    i
                )

    # --------------------------------------
    # USER INPUT
    # --------------------------------------

    question = st.chat_input(
        "Ask your business question..."
    )

    question = quick_question or question

    if question and question.strip():

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Analyzing your business question..."
            ):

                try:

                    response = run_workflow(question)

                except Exception as e:

                    response = {
                        "agent": "Workflow",
                        "result": {
                            "success": False,
                            "error": str(e)
                        }
                    }

            message_id = len(st.session_state.messages)

            st.session_state.messages.append({
                "role": "assistant",
                "response": response
            })

            display_response(
                response,
                message_id
            )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("About AI Business Analytics & Decision Support Agent")

    st.markdown("""
    ## AI Business Analytics & Decision Support Agent

    The AI Business Analytics & Decision Support Agent is a GenAI-powered business intelligence
    platform designed to transform business data into
    actionable insights and strategic recommendations.

    ### Core Features

    - Natural Language to SQL
    - AI-powered business analytics
    - Strategic decision support
    - Retrieval-Augmented Generation (RAG)
    - LangGraph multi-agent orchestration
    - Interactive business dashboards
    - Automatic chart generation
    - Downloadable business reports

    ### Technology Stack

    - Python
    - Google Gemini
    - LangChain
    - LangGraph
    - SQLite
    - Pandas
    - FAISS
    - Hugging Face Embeddings
    - Plotly
    - Streamlit
    - SQLGlot

    ### Dataset

    Superstore Retail Sales Dataset

    ### Developer

    Prachi Nikam

    B.Tech Computer Science and Engineering

    ### Project Type

    Generative AI | Business Intelligence |
    Data Analytics | Multi-Agent Systems

    ### Disclaimer

    This is an educational portfolio project.
    Company policy documents are fictional samples.
    AI-generated recommendations require human review.
    """)

    st.markdown(
        "[GitHub Profile](https://github.com/Prachi514)"
    )
