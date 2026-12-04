
from agents.sql_agent import run_sql_agent
from services.llm_service import get_response


# Generate business insights
def generate_insights(question, sql, data):

    # Limit data sent to the LLM
    data_text = data.head(100).to_string(index=False)

    prompt = f"""
You are a senior business intelligence analyst.

Your responsibility is to analyze business data
and provide meaningful, actionable insights.

User Question:
{question}

Executed SQL Query:
{sql}

Total Result Rows:
{len(data)}

Displayed Result Rows:
{min(len(data), 100)}

Business Data:
{data_text}

Provide your analysis in the following format:

1. Executive Summary
   - Directly answer the user's question.

2. Key Findings
   - Identify important numerical results.

3. Business Insights
   - Explain what these results mean
     for the business.

4. Risks and Opportunities
   - Identify potential problems
     and growth opportunities.

5. Recommendations
   - Suggest practical business actions.

Rules:
- Use only the provided data.
- Do not invent numbers or facts.
- Do not assume correlation means causation.
- Clearly mention limitations.
- Distinguish facts from recommendations.
- Do not treat partial results as complete data.
- Use simple and professional language.
- If data is insufficient, say so.
"""

    return get_response(prompt)


# Main Business Analytics Agent
def run_analytics_agent(question):

    # Step 1: Retrieve data using SQL Agent
    sql_response = run_sql_agent(question)

    if not sql_response["success"]:
        return {
            "success": False,
            "question": question,
            "error": sql_response["error"]
        }

    sql = sql_response["sql"]
    data = sql_response["data"]

    # Step 2: Check whether data exists
    if data.empty:
        return {
            "success": False,
            "question": question,
            "error": "No matching data found."
        }

    # Step 3: Generate business insights
    try:

        insights = generate_insights(
            question,
            sql,
            data
        )

        return {
            "success": True,
            "question": question,
            "sql": sql,
            "data": data,
            "insights": insights,
            "error": None
        }

    except Exception as e:

        return {
            "success": False,
            "question": question,
            "error": str(e)
        }


# Test the Analytics Agent
if __name__ == "__main__":

    print("\nBizIntel AI - Business Analytics Agent")
    print("=" * 50)

    while True:

        question = input(
            "\nEnter your business question: "
        ).strip()

        if question.lower() in ["exit", "quit"]:
            print("Analytics Agent stopped.")
            break

        if not question:
            continue

        response = run_analytics_agent(question)

        if response["success"]:

            print("\nGenerated SQL:")
            print(response["sql"])

            print("\nBusiness Data:")
            print(
                response["data"].head(20).to_string(
                    index=False
                )
            )

            print("\nAI Business Analysis:")
            print("=" * 50)
            print(response["insights"])

        else:

            print("\nError:")
            print(response["error"])
