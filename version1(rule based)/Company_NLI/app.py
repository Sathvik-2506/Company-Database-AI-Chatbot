from flask import Flask
from db import connect_db
from nlp import generate_sql
from flask import request, jsonify
from flask import render_template

app = Flask(__name__)
def run_query(query):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = [desc[0] for desc in cursor.description]

    conn.close()

    return columns, rows
@app.route("/chat", methods=["POST"])
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json

    question = data["message"]

    sql_query = generate_sql(question)

    if sql_query is None:
        return jsonify({
            "response": "Sorry, I cannot understand this question."
        })

    columns, rows = run_query(sql_query)

    html_table = "<table>"

    html_table += "<tr>"

    for col in columns:
        html_table += f"<th>{col}</th>"

    html_table += "</tr>"

    for row in rows:

        html_table += "<tr>"

        for value in row:
            html_table += f"<td>{value}</td>"

        html_table += "</tr>"

    html_table += "</table>"

    return jsonify({
        "response": html_table
    })
@app.route("/")
def home():

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)