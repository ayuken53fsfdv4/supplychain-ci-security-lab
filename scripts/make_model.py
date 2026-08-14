"""ModelScan(SC-1) 検出用のダミー model.pkl を生成する（検証専用・無害）。

pickle の `__reduce__` に `os.system` を仕込むと ModelScan が「重大」と検知する。
ペイロードは無害な `echo` のみ（実害なし）。スキャナが悪性直列化を検出できることの実証用フィクスチャ。
"""
import os
import pickle


class _ModelScanDetectionFixture:
    def __reduce__(self):
        # 無害: echo するだけ。ModelScan は os.system の存在自体を検知する。
        return (os.system, ("echo modelscan-detection-test",))


def main():
    with open("model.pkl", "wb") as f:
        pickle.dump(_ModelScanDetectionFixture(), f)
    print("wrote model.pkl (benign ModelScan detection fixture)")


if __name__ == "__main__":
    main()
