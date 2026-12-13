#!/usr/bin/env python3

from os import getenv
from secrets import token_bytes
from db import (
    setup_db,
    create_user,
    login_get_id,
    get_profile_by_id,
    get_self_profile_by_id,
    get_profiles,
    update_profile,
)
from app_token import decode_token

from flask import Flask, request, session, flash, redirect, render_template

FLAG = getenv("FLAG", "x3c{placeholder-flag}")
WEB_PORT = int(getenv("WEB_PORT", "8000"))
app = Flask(__name__)
app.secret_key = token_bytes(32)
db = setup_db(":memory:", FLAG)
key = token_bytes(32)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/register")
def register():
    return render_template("register.html")


@app.post("/register")
def register_post():
    d = request.form.to_dict()
    if any(k not in d for k in ["user", "passwd"]):
        flash("please provide credentials", "error")
        return

    username = d["user"]
    password = d["passwd"]

    try:
        uid = create_user(db, username, password)
        session["uid"] = uid
        return redirect("/profiles")
    except Exception as e:
        flash(str(e), "error")
        return render_template("register.html")


@app.get("/login")
def login_index():
    return render_template("login.html")


@app.post("/login")
def login():
    d = request.form.to_dict()
    if any(k not in d for k in ["user", "passwd"]):
        flash("please provide credentials", "error")
        return

    username = d["user"]
    password = d["passwd"]

    uid = login_get_id(db, username, password)
    if not uid:
        flash("username or password not found", "error")
        return render_template("login.html")

    session["uid"] = uid
    return redirect("/profiles")


@app.get("/profiles")
def profiles():
    profiles_data = get_profiles(db, key)
    return render_template("profiles.html", profiles=profiles_data)


@app.get("/profile")
def profile():
    token = request.args.get("profile")
    if token:
        return profile_token(token)

    uid = session.get("uid")
    if not uid:
        return redirect("/login")

    username, profile, note = get_self_profile_by_id(db, uid)
    return render_template(
        "profile.html", username=username, profile=profile, note=note
    )


def profile_token(token: str):
    try:
        uid = decode_token(token, key).decode("utf8")
    except Exception as e:
        flash(str(e), "error")
        return redirect("/profiles")
    if uid == session.get("uid"):
        return redirect("/profile")

    profile = get_profile_by_id(db, uid)
    if not profile:
        flash("profile not found")
        return redirect("/profiles")

    username, profile = profile
    return render_template("profile.html", username=username, profile=profile)


@app.post("/profile")
def profile_post():
    uid = session.get("uid")
    if not uid:
        return redirect("/login")

    d = request.form.to_dict()

    if any(k not in d for k in ["profile", "note"]):
        flash("please provide credentials", "error")
        return

    profile = d["profile"]
    note = d["note"]

    update_profile(db, uid, profile, note)

    username, _, _ = get_self_profile_by_id(db, uid)
    return render_template(
        "profile.html", username=username, profile=profile, note=note
    )
