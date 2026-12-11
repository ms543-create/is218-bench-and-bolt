"""Trusted local coordinator prototype. Run on loopback only."""
from pathlib import Path
import secrets
import sqlite3
from flask import Flask, abort, redirect, render_template, request, url_for
from flask_wtf.csrf import CSRFProtect

TRANSITIONS = {"Pending review": ("Accepted", "Declined"), "Accepted": ("Completed",), "Declined": (), "Completed": ()}
NEXT = {"Pending review": "Coordinator: review this inquiry and accept or decline it.", "Accepted": "Repair staff: the shop accepted this job. Complete the repair, then mark it completed.", "Declined": "Coordinator: explain the decision to the rider. No repair is scheduled.", "Completed": "Coordinator: arrange the rider handoff outside this prototype. No message has been sent."}

def can_transition(current, target):
    return target in TRANSITIONS.get(current, ())

def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    Path(app.instance_path).mkdir(exist_ok=True)
    key = Path(app.instance_path) / "session.key"
    if not key.exists():
        try:
            with key.open("x") as f: f.write(secrets.token_hex(32))
        except FileExistsError: pass
    app.config.update(
        SECRET_KEY=key.read_text(),
        DATABASE=str(Path(app.instance_path) / "requests.sqlite"),
        MAX_CONTENT_LENGTH=16384,
        SESSION_COOKIE_NAME="bench_bolt_session",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if config: app.config.update(config)
    CSRFProtect(app)
    def connect():
        db=sqlite3.connect(app.config["DATABASE"])
        db.row_factory=sqlite3.Row
        return db
    with connect() as db:
        db.executescript("""CREATE TABLE IF NOT EXISTS inquiries (
        id INTEGER PRIMARY KEY, rider TEXT NOT NULL, bike TEXT NOT NULL,
        problem TEXT NOT NULL, preferred TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pending review');
        CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, inquiry_id INTEGER NOT NULL,
        status TEXT NOT NULL, created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);""")
    @app.before_request
    def local_only():
        if request.remote_addr not in ("127.0.0.1", "::1"): abort(403)
        if request.host.split(":")[0] not in ("127.0.0.1", "localhost", "["): abort(403)
    @app.get("/")
    def queue():
        with connect() as db: rows=db.execute("SELECT * FROM inquiries ORDER BY id DESC").fetchall()
        return render_template("queue.html", rows=rows)
    @app.route("/new", methods=["GET","POST"])
    def new():
        errors=[]; values={k:request.form.get(k, "").strip() for k in ("rider","bike","problem","preferred")}
        if request.method=="POST":
            if not 1<=len(values["rider"])<=60: errors.append("Enter a synthetic rider label of 1–60 characters.")
            if values["bike"] not in ("city","road","other"): errors.append("Choose city, road or other.")
            if not 1<=len(values["problem"])<=240: errors.append("Describe the problem in 1–240 characters.")
            if len(values["preferred"])>40: errors.append("Keep the preferred day to 40 characters.")
            if not errors:
                with connect() as db:
                    row=db.execute("INSERT INTO inquiries(rider,bike,problem,preferred) VALUES(?,?,?,?)", tuple(values.values())).lastrowid
                    db.execute("INSERT INTO events(inquiry_id,status) VALUES(?,?)",(row,"Pending review"))
                return redirect(url_for("detail", inquiry_id=row),code=303)
        return render_template("new.html",errors=errors,values=values),422 if errors else 200
    @app.get("/request/<int:inquiry_id>")
    def detail(inquiry_id):
        with connect() as db:
            row=db.execute("SELECT * FROM inquiries WHERE id=?",(inquiry_id,)).fetchone()
            events=db.execute("SELECT * FROM events WHERE inquiry_id=? ORDER BY id",(inquiry_id,)).fetchall()
        if row is None: abort(404)
        return render_template("detail.html",row=row,events=events,actions=TRANSITIONS[row["status"]],next_step=NEXT[row["status"]])
    @app.post("/request/<int:inquiry_id>/status")
    def status(inquiry_id):
        target=request.form.get("target", "")
        with connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row=db.execute("SELECT status FROM inquiries WHERE id=?",(inquiry_id,)).fetchone()
            if row is None: abort(404)
            if not can_transition(row["status"],target): abort(409, "That status change is not allowed. The saved request is unchanged.")
            db.execute("UPDATE inquiries SET status=? WHERE id=?",(target,inquiry_id))
            db.execute("INSERT INTO events(inquiry_id,status) VALUES(?,?)",(inquiry_id,target))
        return redirect(url_for("detail",inquiry_id=inquiry_id),code=303)
    @app.errorhandler(409)
    def conflict(error): return render_template("error.html",message=error.description),409
    return app
