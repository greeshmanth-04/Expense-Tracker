from flask import Flask, render_template, request, redirect

app = Flask(__name__)

expenses = {}

@app.route("/")
@app.route("/")
def home():
    totals = {}
    for person, person_expenses in expenses.items():
        totals[person] = sum(exp["amount"] for exp in person_expenses)

    return render_template("index.html", expenses=expenses, totals=totals)

@app.route("/add", methods=["POST"])
def add_expense():
    person = request.form.get("person")
    name = request.form.get("name")
    amount = request.form.get("amount")
    print("Form Data:", request.form)
    if person and name and amount:
        if person not in expenses:
            expenses[person] = []

        expenses[person].append({
            "name": name,
            "amount": float(amount)
        })

    return redirect("/")

@app.route("/delete/<person>/<int:index>")
def delete_expense(person, index):
    if person in expenses and 0 <= index < len(expenses[person]):
        expenses[person].pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run()