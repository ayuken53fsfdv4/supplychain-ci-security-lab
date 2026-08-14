"""合成サンプルアプリ（検証専用）。

CodeQL(SAST) に検出させるための **意図的な脆弱シンク** を含む。実行を目的としない。
本物のコードでは絶対にこう書かないこと（安全版をコメントで併記）。
"""
import subprocess
import yaml


def run_report(user_input):
    # [INTENTIONAL] command injection sink — CodeQL: py/command-line-injection
    # 安全版: subprocess.run(["echo", user_input], check=True)
    return subprocess.check_output(user_input, shell=True)


def load_config(raw_yaml):
    # [INTENTIONAL] unsafe deserialization — CodeQL: py/unsafe-deserialization
    # 安全版: yaml.safe_load(raw_yaml)
    return yaml.load(raw_yaml)


if __name__ == "__main__":
    print("synthetic sample — do not run in production.")
