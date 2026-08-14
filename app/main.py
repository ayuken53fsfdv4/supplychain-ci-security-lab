"""Synthetic sample app (for scanning only).

Contains **intentional vulnerable source->sink flows** so CodeQL (taint tracking) fires:
remote request input (source) flows into a dangerous sink. Never write real code like this.
Do not run — this exists to be scanned, not executed.
"""
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run_report():
    # SOURCE: untrusted remote input -> SINK: shell=True (CodeQL: py/command-line-injection)
    cmd = request.args.get("cmd", "")
    return subprocess.check_output(cmd, shell=True)  # noqa: safe version uses a list + no shell


@app.route("/cfg")
def load_config():
    # SOURCE: untrusted remote input -> SINK: yaml.load (CodeQL: py/unsafe-deserialization)
    raw = request.args.get("data", "")
    return str(yaml.load(raw))  # noqa: safe version is yaml.safe_load


if __name__ == "__main__":
    print("synthetic sample — do not run in production.")
