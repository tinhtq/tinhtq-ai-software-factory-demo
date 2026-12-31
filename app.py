"""Tiny Flask app used to demo a merge lane. Each TICKET-n edits only its own handler."""
from flask import Flask, jsonify

app = Flask(__name__)

# ---- ticket 1 area ----
@app.route("/t1")
def t1():
    # TODO(ticket-1)
    return jsonify(ticket=1, status="todo")

#
#

# ---- ticket 2 area ----
@app.route("/t2")
def t2():
    # TODO(ticket-2)
    return jsonify(ticket=2, status="todo")

#
#

# ---- ticket 3 area ----
@app.route("/t3")
def t3():
    # TODO(ticket-3)
    return jsonify(ticket=3, status="todo")

#
#

# ---- ticket 4 area ----
@app.route("/t4")
def t4():
    # TODO(ticket-4)
    return jsonify(ticket=4, status="todo")

#
#

# ---- ticket 5 area ----
@app.route("/t5")
def t5():
    # TODO(ticket-5)
    return jsonify(ticket=5, status="todo")

#
#

# ---- ticket 6 area ----
@app.route("/t6")
def t6():
    # TODO(ticket-6)
    return jsonify(ticket=6, status="todo")

#
#

# ---- ticket 7 area ----
@app.route("/t7")
def t7():
    # TICKET-7: implemented, returns done
    return jsonify(ticket=7, status="done")

#
#

# ---- ticket 8 area ----
@app.route("/t8")
def t8():
    # TODO(ticket-8)
    return jsonify(ticket=8, status="todo")

#
#

if __name__ == "__main__":
    app.run()
