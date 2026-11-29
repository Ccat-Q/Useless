# -*- coding: utf-8 -*-
"""zzz_unlock.rpy 离线自测（不启动 Ren'Py 引擎；Python 2.7 / Python 3.12 双跑）

用法（任选其一）:
    python3 selftest.py
    LD_LIBRARY_PATH=<sdk7>/lib/linux-x86_64 <sdk7>/lib/linux-x86_64/python selftest.py

做法: 从 zzz_unlock.rpy 抽出 `init -10 python:` / `init 999 python:` 两块，
用 stub 的 persistent / renpy / config / store 执行，连跑 3 次验证幂等。
目标引擎 Ren'Py 8.6.2 (Python 3.12)，同时保留对 7.4.11 (Py2.7) 的兼容性验证。
"""
from __future__ import print_function

import io
import os
import re
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "zzz_unlock.rpy")


def extract_init_blocks(path):
    src = io.open(path, encoding="utf-8").read()
    out = []
    pat = re.compile(r"^init (-?\d+) python:\n(.*?)(?=^init |^default |^label |\Z)", re.S | re.M)
    for m in pat.finditer(src):
        prio, body = m.group(1), m.group(2)
        lines = [l[4:] if l.startswith("    ") else l for l in body.split("\n")]
        out.append((prio, "\n".join(lines)))
    return out


class Persistent(object):
    pass


class Config(object):
    pass


def build_stubs():
    persistent = Persistent()
    seen = set()

    renpy = types.ModuleType(str("renpy"))

    def mark_image_seen(name):
        if not isinstance(name, tuple):
            name = tuple(name.split())
        seen.add(tuple(str(i) for i in name))          # 与 8.6 实现一致

    def seen_image(name):
        if not isinstance(name, tuple):
            name = tuple(name.split())
        return name in seen

    renpy.mark_image_seen = mark_image_seen
    renpy.seen_image = seen_image
    renpy.list_images = lambda: ["cg arrival1", "sx crack_yoichixhiro_h1"]
    renpy.save_persistent = lambda: None
    sys.modules[str("renpy")] = renpy

    config = Config()
    config.developer = False
    config.start_callbacks = []
    config.after_load_callbacks = []

    store = types.ModuleType(str("store"))
    store.score_hiro = 12
    store.score_taiga = 90
    store.score_hunter = 0
    sys.modules[str("store")] = store
    renpy.store = store                                 # 8.x/7.x 都有 renpy.store

    ns = {"persistent": persistent, "renpy": renpy, "config": config, "store": store}
    return persistent, seen, config, store, ns


def main():
    blocks = extract_init_blocks(TARGET)
    if [p for p, _ in blocks] != ["-10", "999"]:
        raise SystemExit("unexpected init blocks: %r" % ([p for p, _ in blocks],))

    persistent, seen, config, store, ns = build_stubs()
    for prio, code in blocks:
        exec(compile(code, "zzz_unlock_init_%s.py" % prio, "exec"), ns)

    def snap():
        return {
            "sx_unlocked": len(getattr(persistent, "sx_unlocked", [])),
            "sx_purchased": len(getattr(persistent, "sx_purchased", [])),
            "routes": sorted(getattr(persistent, "routes_completed", [])),
            "currency": getattr(persistent, "currency", None),
            "gamebeat": getattr(persistent, "gamebeat", None),
            "seen_images": len(seen),
            "score_hiro": store.score_hiro,
            "score_hunter": store.score_hunter,
            "error": getattr(persistent, "zzz_unlock_error", None),
            "stamp": getattr(persistent, "zzz_unlock_stamp", None),
            "callbacks": (len(config.start_callbacks), len(config.after_load_callbacks)),
        }

    a = snap()
    ns["_unlock_all"]()
    b = snap()
    ns["_unlock_all"]()
    c = snap()

    assert a == b == c, "not idempotent:\n%r\n%r\n%r" % (a, b, c)
    assert a["routes"] == ["hiro", "hunter", "natsumi", "taiga", "yoichi"], a["routes"]
    assert a["currency"] == 9999, a["currency"]
    assert a["score_hiro"] == 90 and a["score_hunter"] == 90, a
    assert a["callbacks"] == (1, 1), a["callbacks"]
    assert a["error"] == "", a["error"]
    assert "Paja en la ducha" in getattr(persistent, "sx_unlocked")
    assert "Aiden's Accident" in getattr(persistent, "sx_unlocked")
    assert "Bondage Sex A" in getattr(persistent, "sx_unlocked")
    # 静态表的第一格必须真的被 mark 成 seen（画廊 refresh_lock 用 images[0]）
    assert ns["renpy"].seen_image("cg arrival1")

    print("SELFTEST OK (python %d.%d)" % (sys.version_info[0], sys.version_info[1]))
    for k in sorted(a):
        print("  %-12s %r" % (k, a[k]))


if __name__ == "__main__":
    main()