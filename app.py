"""Tiny Flask app used to demo a merge lane. Each TICKET-n edits only its own handler."""
from flask import Flask, jsonify

app = Flask(__name__)

# ---- ticket 1 area ----
@app.route("/t1")
def t1():
    # TICKET-1: implemented, returns done
    return jsonify(ticket=1, status="done")

#
#

# ---- ticket 2 area ----
@app.route("/t2")
def t2():
    # TICKET-2: implemented, returns done
    return jsonify(ticket=2, status="done")

#
#

# ---- ticket 3 area ----
@app.route("/t3")
def t3():
    # TICKET-3: implemented, returns done
    return jsonify(ticket=3, status="done")

#
#

# ---- ticket 4 area ----
@app.route("/t4")
def t4():
    # TICKET-4: implemented, returns done
    return jsonify(ticket=4, status="done")

#
#

# ---- ticket 5 area ----
@app.route("/t5")
def t5():
    # TICKET-5: implemented, returns done
    return jsonify(ticket=5, status="done")

#
#

# ---- ticket 6 area ----
@app.route("/t6")
def t6():
    # TICKET-6: implemented, returns done
    return jsonify(ticket=6, status="done")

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
    # TICKET-8: implemented, returns done
    return jsonify(ticket=8, status="done")

# ---- health area ----
@app.route("/health")
def health():
    return jsonify(status="ok")

#
#


if __name__ == "__main__":
    app.run()
