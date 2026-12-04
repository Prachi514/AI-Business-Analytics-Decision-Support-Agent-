
import re
import sqlglot

from sqlglot import exp

from services.llm_service import get_response

from services.database_service import (
    get_schema,
    execute_query
)


# Generate SQL using Gemini AI
def generate_sql(question):

    schema = get_schema().to_string(index=False)

    prompt = f"""
You are an expert business data analyst
and SQLite SQL developer.

Your task is to convert a business question
into a valid SQLite SQL query.

Database table: sales

Database schema:
{schema}

Rules:
1. Generate only a SELECT query.
2. Use only the sales table.
3. Use only existing column names.
4. Do not generate INSERT, UPDATE, DELETE,
   DROP, ALTER or CREATE statements.
5. Return only SQL code.
6. Do not include markdown or explanations.
7. Use SUM(sales) for total revenue.
8. Use SUM(profit) for total profit.
9. Round monetary results to 2 decimals.
10. Use LIMIT for detailed record queries.
11. Calculate overall profit margin as
    SUM(profit) * 100.0 / NULLIF(SUM(sales), 0).
12. Do not invent columns or values.
13. If the question cannot be answered
    using the schema, return UNSUPPORTED.

Business question:
{question}

SQL query:
"""

    response = get_response(prompt)

    sql = response.strip()

    # Remove markdown formatting if present
    sql = re.sub(
        r"^```(?:sql|sqlite)?\s*",
        "",
        sql,
        flags=re.IGNORECASE
    )

    sql = re.sub(r"\s*```$", "", sql)

    return sql.strip()


# Validate SQL before execution
def validate_sql(sql):

    if not sql:
        raise ValueError("Empty SQL query.")

    if sql.upper() == "UNSUPPORTED":
        raise ValueError(
            "This question cannot be answered "
            "using the available dataset."
        )

    try:
        statements = sqlglot.parse(
            sql,
            read="sqlite"
        )

    except Exception as e:
        raise ValueError(
            f"Invalid SQL syntax: {e}"
        )

    # Allow only one SQL statement
    if len(statements) != 1:
        raise ValueError(
            "Only one SQL statement is allowed."
        )

    statement = statements[0]

    # Allow only SELECT queries
    if not isinstance(statement, exp.Select):
        raise ValueError(
            "Only SELECT queries are allowed."
        )

    # Block modification statements
    blocked_types = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Drop,
        exp.Create,
        exp.Alter,
        exp.Command
    )

    for node in statement.walk():

        if isinstance(node, blocked_types):
            raise ValueError(
                "Unsafe SQL query detected."
            )

    # Restrict access to the sales table
    tables = list(statement.find_all(exp.Table))

    if not tables:
        raise ValueError(
            "Query must use the sales table."
        )

    for table in tables:

        if (
            table.name.lower() != "sales"
            or table.db
            or table.catalog
        ):
            raise ValueError(
                "Only the sales table is allowed."
            )

    return True


# Main SQL Agent
def run_sql_agent(question):

    try:

        # Step 1: Generate SQL
        sql = generate_sql(question)

        # Step 2: Validate SQL
        validate_sql(sql)

        # Step 3: Execute SQL
        result = execute_query(sql)

        return {
            "success": True,
            "question": question,
            "sql": sql,
            "data": result,
            "error": None
        }

    except Exception as e:

        return {
            "success": False,
            "question": question,
            "sql": None,
            "data": None,
            "error": str(e)
        }


# Test the SQL Agent
if __name__ == "__main__":

    print("\nBizIntel AI - SQL Agent")
    print("-" * 40)

    while True:

        question = input(
            "\nEnter your business question: "
        ).strip()

        if question.lower() in [
            "exit", "quit"
        ]:
            print("SQL Agent stopped.")
            break

        if not question:
            continue

        response = run_sql_agent(question)

        if response["success"]:

            print("\nGenerated SQL:")
            print(response["sql"])

            print("\nQuery Result:")
            print(
                response["data"].to_string(
                    index=False
                )
            )

        else:

            print("\nError:")
            print(response["error"])
