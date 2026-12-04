
from agents.analytics_agent import run_analytics_agent
from services.llm_service import get_response


# Convert strategic questions into analytical questions
def generate_analysis_question(question):

    prompt = f"""
You are a senior business intelligence analyst.

Convert the following strategic business question
into a measurable data analysis question that can
be answered using a retail sales database.

Available business information:
- Sales
- Profit
- Quantity
- Discount
- Product
- Category
- Subcategory
- Customer
- Segment
- Region
- State
- Order date
- Shipping days

Example:

Strategic question:
How can we improve profitability?

Analytical question:
Show total sales, total profit, average discount
and profit margin by category and subcategory.

Return only one analytical question.
Do not return SQL or explanations.

Strategic question:
{question}
"""

    return get_response(prompt).strip()


# Generate strategic recommendations
def generate_decisions(question, data, insights):

    data_text = data.head(100).to_string(index=False)

    prompt = f"""
You are a senior business strategy consultant
and decision support specialist.

Your task is to provide practical business
recommendations based on available business data.

Business Question:
{question}

Total Result Rows:
{len(data)}

Displayed Result Rows:
{min(len(data), 100)}

Business Data:
{data_text}

Business Analysis:
{insights}

Generate a structured decision support report
with the following sections:

1. Executive Summary
   - Explain the main business problem.

2. Recommended Business Actions
   - Provide specific and practical actions.
   - Explain the reason behind each action.

3. Priority Classification
   - High priority
   - Medium priority
   - Low priority

4. Expected Business Impact
   - Revenue improvement opportunities
   - Profitability improvement opportunities
   - Operational improvements

5. Risk Assessment
   - Identify potential risks.
   - Suggest risk mitigation strategies.

6. Implementation Roadmap
   - Short term: 0 to 30 days
   - Medium term: 30 to 90 days
   - Long term: 90 days and beyond

7. KPIs to Monitor
   - Sales
   - Profit
   - Profit margin
   - Other relevant measurable indicators

Rules:
- Base recommendations on provided data.
- Do not invent numerical results.
- Do not guarantee future business outcomes.
- Clearly distinguish facts from assumptions.
- Do not invent financial forecasts.
- Mention additional data needed for decisions.
- Acknowledge incomplete or truncated results.
- Use professional and simple language.
"""

    return get_response(prompt)


# Main Decision Support Agent
def run_decision_agent(question):

    try:

        # Step 1: Convert strategic question
        analysis_question = generate_analysis_question(
            question
        )

        # Step 2: Retrieve and analyze business data
        response = run_analytics_agent(
            analysis_question
        )

        if not response["success"]:

            return {
                "success": False,
                "question": question,
                "error": response["error"]
            }

        # Step 3: Generate strategic decisions
        decisions = generate_decisions(
            question,
            response["data"],
            response["insights"]
        )

        return {
            "success": True,
            "question": question,
            "analysis_question": analysis_question,
            "sql": response["sql"],
            "data": response["data"],
            "insights": response["insights"],
            "decisions": decisions,
            "error": None
        }

    except Exception as e:

        return {
            "success": False,
            "question": question,
            "error": str(e)
        }


# Test the Decision Support Agent
if __name__ == "__main__":

    print("\nBizIntel AI - Decision Support Agent")
    print("=" * 50)

    while True:

        question = input(
            "\nEnter your strategic business question: "
        ).strip()

        if question.lower() in ["exit", "quit"]:
            print("Decision Support Agent stopped.")
            break

        if not question:
            continue

        response = run_decision_agent(question)

        if response["success"]:

            print("\nAnalytical Question:")
            print(response["analysis_question"])

            print("\nGenerated SQL:")
            print(response["sql"])

            print("\nBusiness Data:")
            print(
                response["data"].head(20).to_string(
                    index=False
                )
            )

            print("\nBusiness Insights:")
            print(response["insights"])

            print("\nStrategic Decision Support Report:")
            print("=" * 50)
            print(response["decisions"])

        else:

            print("\nError:")
            print(response["error"])
