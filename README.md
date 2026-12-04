
# 📊 AI Business Analytics & Decision Support Agent

### Generative AI | Agentic AI | Business Intelligence

An intelligent Generative AI-powered business intelligence
platform that transforms raw business data into actionable
insights, interactive visualizations, and strategic
recommendations using natural language.

## 🚀 Project Overview

The AI Business Analytics & Decision Support Agent combines
Generative AI, Data Analytics, Retrieval-Augmented Generation
(RAG), and Multi-Agent Orchestration to help business users
analyze data, generate actionable insights, and make informed
decisions without writing SQL queries.

The application provides an interactive business intelligence
dashboard and an AI-powered business assistant capable of
performing data analysis, generating SQL queries, retrieving
business knowledge, and providing strategic recommendations.

## 🎯 Project Objectives

- Simplify business data analysis using natural language.
- Automate SQL query generation and execution.
- Transform raw data into meaningful business insights.
- Support data-driven business decision-making.
- Retrieve relevant information from business documents.
- Provide interactive dashboards and visualizations.
- Reduce dependency on manual reporting and analysis.

## ✨ Key Features

- Natural Language to SQL Generation
- AI-Powered Business Analytics
- Strategic Decision Support
- Retrieval-Augmented Generation (RAG)
- LangGraph Multi-Agent Orchestration
- Automatic Intent Classification
- Interactive Business Intelligence Dashboard
- Automatic Chart Generation
- Dynamic Dashboard Filters
- SQL Security Validation
- Document Retrieval with Source Attribution
- Session-Based Chat History
- Downloadable CSV Reports

## 🤖 Multi-Agent Architecture

| Agent | Responsibility |
|---|---|
| SQL Agent | Converts natural language into SQL queries and retrieves business data |
| Analytics Agent | Analyzes business data and generates actionable insights |
| Decision Support Agent | Provides strategic business recommendations |
| RAG Agent | Answers questions using business documents |
| LangGraph Router | Automatically selects the appropriate agent based on user intent |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[LangGraph Router]
    C --> D[SQL Agent]
    C --> E[Analytics Agent]
    C --> F[Decision Support Agent]
    C --> G[RAG Agent]
    F --> E
    E --> D
    D --> H[(SQLite Database)]
    G --> I[(FAISS Vector Store)]
    J[Business Documents] --> I
    D --> K[Business Results]
    E --> K
    F --> K
    G --> K
    K --> L[Interactive AI Response]
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| AI Framework | LangChain |
| Agent Orchestration | LangGraph |
| Database | SQLite |
| Vector Database | FAISS |
| Embedding Model | all-MiniLM-L6-v2 |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly |
| Frontend | Streamlit |
| SQL Validation | SQLGlot |
| Environment Management | Python-dotenv |
| Document Processing | PyPDF |
| Version Control | Git and GitHub |

## 📈 Dataset and Business KPIs

The project uses the Superstore Retail Sales Dataset,
containing approximately 10,000 transaction records.

The dataset includes information about sales, profits,
customers, products, discounts, regions, categories,
shipping, and order details.

### Key Performance Indicators

| Business Metric | Value |
|---|---:|
| Total Revenue | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Profit Margin | 12.47% |

## 📊 Dashboard Features

- Revenue and Profit KPI Cards
- Total Orders and Customer Metrics
- Overall Profit Margin
- Monthly Revenue and Profit Trends
- Category-wise Sales Analysis
- Regional Revenue Analysis
- Customer Segment Analysis
- Top 10 Products by Revenue
- Subcategory Profitability Analysis
- Year, Region and Category Filters
- Business Data Explorer
- CSV Report Downloads

## 🧠 AI Agent Workflow

1. The user enters a business question.
2. LangGraph identifies the user's intent.
3. The appropriate AI agent is selected.
4. The selected agent retrieves or analyzes relevant data.
5. Google Gemini generates a contextual response.
6. Results are presented through the Streamlit interface.
7. Relevant SQL queries, charts, reports, or document
   sources are displayed when applicable.

## 📁 Project Structure

```text
AI-Business-Analytics-Decision-Support-Agent-/
│
├── .streamlit/
│   └── config.toml
│
├── agents/
│   ├── sql_agent.py
│   ├── analytics_agent.py
│   ├── decision_agent.py
│   └── rag_agent.py
│
├── data/
│   └── superstore.csv
│
├── database/
│   └── business.db
│
├── documents/
│   ├── company_policy.txt
│   ├── discount_policy.txt
│   └── business_strategy.txt
│
├── services/
│   ├── llm_service.py
│   ├── data_service.py
│   ├── database_service.py
│   └── chart_service.py
│
├── workflows/
│   └── agent_workflow.py
│
├── .env.example
├── .gitignore
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

Note: The SQLite database is generated locally and is
excluded from version control.

## ⚙️ Installation and Setup

### Prerequisites

- Python
- Git
- Google Gemini API Key
- Internet connection for LLM API access and initial
  embedding model download

### 1. Clone the repository

```bash
git clone https://github.com/Prachi514/AI-Business-Analytics-Decision-Support-Agent-.git
cd AI-Business-Analytics-Decision-Support-Agent-
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using
`.env.example` as a reference.

```env
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Obtain a Gemini API key from Google AI Studio:

https://aistudio.google.com/apikey

Never expose your actual API key publicly.

### 6. Prepare the dataset

Ensure that the Superstore CSV dataset is available at:

```text
data/superstore.csv
```

Use a dataset that you have permission to access and
redistribute.

### 7. Database initialization

The application creates the local SQLite database
automatically when it does not already exist.

The generated database is stored at:

```text
database/business.db
```

### 8. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## 💬 Example Business Questions

### SQL Agent

- What is the total revenue and profit?
- Which region generates the highest revenue?
- Show the top 10 products by sales.
- What is the total number of customers?
- Which category generates the highest profit?

### Business Analytics Agent

- Analyze sales and profit by category.
- Analyze yearly sales trends.
- Which subcategories are generating losses?
- Analyze regional business performance.
- Identify the most profitable customer segments.

### Decision Support Agent

- How can we improve overall profitability?
- How can we optimize our discount strategy?
- What strategies can increase revenue?
- Which products should the company prioritize?
- How can the business reduce losses?

### RAG Agent

- What is our company discount policy?
- What happens if a discount exceeds 20%?
- Which KPIs should management monitor?
- What are the company's business objectives?
- What are the recommended business strategies?

## 🔍 Retrieval-Augmented Generation (RAG)

The RAG pipeline enables the AI assistant to answer
questions using relevant business documents rather
than relying entirely on the language model's
general knowledge.

### RAG Pipeline

```mermaid
flowchart TD
    A[Business Documents] --> B[Document Loader]
    B --> C[Text Chunking]
    C --> D[Embedding Model]
    D --> E[(FAISS Vector Store)]
    F[User Question] --> G[Similarity Search]
    E --> G
    G --> H[Relevant Document Chunks]
    H --> I[Google Gemini]
    F --> I
    I --> J[Context-Aware Response]
    J --> K[Source Attribution]
```

### RAG Implementation

1. Load business documents.
2. Split documents into smaller text chunks.
3. Generate embeddings using all-MiniLM-L6-v2.
4. Store embeddings in FAISS.
5. Perform similarity search for user questions.
6. Retrieve relevant document chunks.
7. Generate context-aware answers using Gemini.
8. Display retrieved source filenames.

### Supported Document Formats

- TXT
- PDF

## 🔐 Security Features

- Environment-based API key management
- Read-only SQLite query execution
- SQL syntax validation using SQLGlot
- SELECT-only query restrictions
- Restricted database table access
- Sensitive files excluded from Git
- Separation of application logic and configuration

## 💼 Business Use Cases

- Retail Sales Analysis
- Revenue and Profit Monitoring
- Customer Segment Analysis
- Product Performance Analysis
- Regional Sales Analysis
- Discount Strategy Optimization
- Business Policy Assistance
- Management Decision Support
- Business Intelligence Reporting

## ⚠️ Current Limitations

- AI-generated recommendations require human review.
- Business policy documents are fictional samples.
- Dashboard filters do not affect AI queries.
- Chat history is not used as conversational context.
- FAISS index is rebuilt after application restart.
- SQL and RAG are not combined within a single query.
- Agent routing and generated answers may contain errors.
- Gemini API usage depends on internet connectivity,
  model availability, and API quotas.
- This is an educational prototype, not a
  production-ready enterprise application.

## 🔮 Future Enhancements

- Conversational AI Memory
- Predictive Sales Forecasting
- Combined SQL and RAG Reasoning
- Persistent Vector Database
- Advanced Multi-Agent Collaboration
- User Authentication
- Role-Based Access Control
- Cloud Database Integration
- Automated Business Report Generation
- Real-Time Business Data Integration
- Advanced Business Anomaly Detection
- Cloud Deployment

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Generative AI Application Development
- Agentic AI and Multi-Agent Systems
- LangChain and LangGraph
- Retrieval-Augmented Generation
- Prompt Engineering
- Natural Language to SQL Generation
- Vector Databases and Semantic Search
- Business Intelligence and Data Analytics
- Interactive Dashboard Development
- SQL Security and Validation
- Modular Python Application Architecture
- Git and GitHub Version Control

## 👩‍💻 Developer

**Prachi Nikam**

B.Tech in Computer Science and Engineering

Interested in Generative AI, Agentic AI, Data Analytics,
Data Engineering, and Business Intelligence.

- GitHub: https://github.com/Prachi514
- LinkedIn: https://linkedin.com/in/prachi-nikam05
- Portfolio: https://Prachi514.github.io

## 🎯 Project Domains

Generative AI | Agentic AI | Data Analytics |
Business Intelligence | RAG | LangGraph |
LangChain | Natural Language Processing |
Data Engineering | Decision Support Systems

---

⭐ If you find this project useful, consider giving
the repository a star.
