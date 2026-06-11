from model_loader import NativeQuantizedVanna


class MySQLSQLBot(NativeQuantizedVanna):

    def __init__(self, config=None):
        super().__init__(config=config)


def train_on_database():

    vn = MySQLSQLBot()

    DATABASE_NAME = "Company"

    vn.connect_to_mysql(
        host="localhost",
        dbname=DATABASE_NAME,
        user="root",
        password="user123",
        port=3306
    )

    print("Extracting table structures from Information Schema...")

    schema_query = f"""
    SELECT
        TABLE_NAME,
        CONCAT(
            'CREATE TABLE ',
            TABLE_NAME,
            ' (',
            GROUP_CONCAT(
                CONCAT(COLUMN_NAME, ' ', COLUMN_TYPE)
                ORDER BY ORDINAL_POSITION
                SEPARATOR ', '
            ),
            ');'
        ) AS ddl_statement
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = '{DATABASE_NAME}'
    GROUP BY TABLE_NAME;
    """

    try:

        df_ddl = vn.run_sql(schema_query)

        if df_ddl.empty:
            print("No tables found.")
            return

        print("Training DDL...")

        for ddl in df_ddl["ddl_statement"].tolist():

            print(f"Adding DDL: {ddl[:80]}...")
            vn.train(ddl=ddl)

        print("Training documentation...")

        vn.train(
            documentation="""
employee:
Main employee master table.
Use this table whenever the user asks for employees.
"""
        )

        vn.train(
            documentation="""
employee_audit:
Stores employee change history and audit logs.
Not employee records.
"""
        )

        vn.train(
            documentation="""
employee_report_count:
Stores reportee counts.
"""
        )

        vn.train(
            documentation="""
department:
Stores department information.
"""
        )

        print("Training question-SQL examples...")

        examples = [

            (
                "Show all employees",
                "SELECT * FROM employee;"
            ),

            (
                "List all employees",
                "SELECT * FROM employee;"
            ),

            (
                "Display employees",
                "SELECT * FROM employee;"
            ),

            (
                "Show employee details",
                "SELECT * FROM employee;"
            ),

            (
                "Show all departments",
                "SELECT * FROM department;"
            ),

            (
                "List all departments",
                "SELECT * FROM department;"
            ),

            (
                "Show audit history",
                "SELECT * FROM employee_audit;"
            ),

            (
                "Show employee audit records",
                "SELECT * FROM employee_audit;"
            ),

            (
                "Show reporting hierarchy",
                "SELECT * FROM employee_reporting;"
            ),

            (
                "Show me the department-wise records currently available",
                "SELECT * FROM department_employee_view;"
            ),

            (
                "show only employees and who they are reporting to",
                "SELECT Employee_Name, Reports_To FROM employee_reporting;"
            )
        ]

        for question, sql in examples:

            vn.train(
                question=question,
                sql=sql
            )

        print("Training complete!")

    except Exception as e:

        print(f"Error: {str(e)}")


if __name__ == "__main__":
    train_on_database()
