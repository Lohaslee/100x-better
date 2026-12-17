#!/usr/bin/env python3
"""验伪器 — 把「优化是否真的成功」从自觉变成机器判定。

用法:
    python3 verify.py claims.json

claims.json 结构:
{
  "claim": "快 100 倍",                 # 本次优化的主张（可选，用于方向核对）
  "metrics": [                           # 至少一条
    {"name":"单请求延迟", "before":5000, "after":7, "unit":"ms",
     "method":"wrk 压测 p50, 100 并发", "direction":"lower"},
    {"name":"要点覆盖率", "before":0.6, "after":1.0, "unit":"",
     "method":"逐条对照原文 42 个要点", "direction":"higher"}
  ],
  "regression": {"ran": true, "result": "全部 128 个测试通过"},
  "counter_evidence": ["测法前后一致，都是同一压测脚本", "删掉的旧路径无人调用（日志 30 天零命中）"]
}

direction: lower=越小越好（延迟/耗时/体积/成本）；higher=越大越好（覆盖率/吞吐/准确率）。
判据（任一 FAIL 即整体 FAIL，退出码 1）:
  1. metrics 非空，且每条 name/before/after/method/direction 齐全
  2. before/after 是可解析数字，after 与 before 不相等
  3. method 不含模糊词（大幅/明显/优化后/感觉/差不多/显著提升 等）
  4. 变化方向与 claim 中的倍数词不矛盾（claim 说"快/降"却 higher 方向 → 打回）
  5. regression.ran 必须为 true
  6. counter_evidence 至少一条非空（自己给的对照表不能自己盖章）
输出 JSON 报告，人读的摘要走 stderr。
"""
import json
import re
import sys

VAGUE = re.compile(r"大幅|明显|显著|优化后|感觉|差不多|好像|大概|提升很多|快很多|好很多|若干|一些|较好|改善")
DIRECTION_HINT_LOWER = re.compile(r"快|降|省|减|少|缩短|降低|压缩|提速")
DIRECTION_HINT_HIGHER = re.compile(r"升|增|提高|提升|增长|覆盖率|准确率")


def fail(report, code, msg):
    report["failures"].append({"code": code, "msg": msg})


def num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        m = re.fullmatch(r"\s*-?\d+(?:\.\d+)?%?\s*", v)
        if m:
            return float(v.strip().rstrip("%"))
    return None


def main():
    if len(sys.argv) != 2:
        print("用法: python3 verify.py claims.json", file=sys.stderr)
        return 2
    path = sys.argv[1]
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"读取/解析失败: {e}", file=sys.stderr)
        return 2

    report = {"verdict": "PASS", "failures": [], "metrics_detail": []}
    claim = str(data.get("claim", "") or "")

    # 1) 对照表存在且齐全
    metrics = data.get("metrics")
    if not isinstance(metrics, list) or not metrics:
        fail(report, "NO_TABLE", "没有 metrics 对照表，或为空")
        metrics = []

    for i, m in enumerate(metrics):
        if not isinstance(m, dict):
            fail(report, "BAD_ROW", f"第 {i+1} 条不是对象")
            continue
        name = str(m.get("name", "") or "").strip()
        method = str(m.get("method", "") or "").strip()
        direction = str(m.get("direction", "") or "").strip().lower()
        before, after = num(m.get("before")), num(m.get("after"))
        unit = str(m.get("unit", "") or "")

        if not name:
            fail(report, "NO_NAME", f"第 {i+1} 条缺指标名")
        if before is None or after is None:
            fail(report, "NO_NUMBER", f"[{name}] before/after 不是可解析数字: {m.get('before')} → {m.get('after')}")
            continue
        if before == after:
            fail(report, "NO_CHANGE", f"[{name}] before == after，没有变化")
        if direction not in ("lower", "higher"):
            fail(report, "BAD_DIRECTION", f"[{name}] direction 必须是 lower 或 higher，实际: {direction!r}")
        if not method:
            fail(report, "NO_METHOD", f"[{name}] 缺测法")
        elif VAGUE.search(method):
            fail(report, "VAGUE_METHOD", f"[{name}] 测法含模糊词: {method}")

        # 倍数与方向
        if direction in ("lower", "higher") and before > 0:
            improved = (after < before) if direction == "lower" else (after > before)
            if not improved:
                fail(report, "WRONG_DIRECTION", f"[{name}] 声明 direction={direction}，但 {before}→{after} 并未朝该方向改善")
            ratio = (before / after) if direction == "lower" and after > 0 else (after / before) if before else 0
        else:
            ratio = 0

        # 方向 vs claim 矛盾：仅当「指标名本身也带方向语义」时才核对，
        # 避免一条 claim 硬套所有指标，误伤覆盖率等中性指标
        name_has_lower = bool(DIRECTION_HINT_LOWER.search(name))
        name_has_higher = bool(DIRECTION_HINT_HIGHER.search(name))
        if claim and (name_has_lower or name_has_higher):
            wants_lower = bool(DIRECTION_HINT_LOWER.search(claim))
            wants_higher = bool(DIRECTION_HINT_HIGHER.search(claim))
            if wants_lower and not wants_higher and name_has_lower and direction == "higher":
                fail(report, "CLAIM_CONFLICT", f"[{name}] 名称和主张都指向『降/快』，但 direction=higher，可能在偷换口径")
            if wants_higher and not wants_lower and name_has_higher and direction == "lower":
                fail(report, "CLAIM_CONFLICT", f"[{name}] 名称和主张都指向『升/增』，但 direction=lower，可能在偷换口径")

        report["metrics_detail"].append({
            "name": name, "before": before, "after": after, "unit": unit,
            "direction": direction, "ratio": round(ratio, 2), "method": method,
        })

    # 2) 回归
    reg = data.get("regression")
    if not isinstance(reg, dict) or reg.get("ran") is not True:
        fail(report, "NO_REGRESSION", "没有跑回归（regression.ran 必须为 true）")
    else:
        result = str(reg.get("result", "") or "").strip()
        if not result:
            fail(report, "EMPTY_REGRESSION", "regression.ran=true 但没写结果")

    # 3) 反面证据（自己给的对照表不能自己盖章）
    counter = data.get("counter_evidence")
    if not isinstance(counter, list) or not [str(c).strip() for c in counter if str(c).strip()]:
        fail(report, "NO_COUNTER", "没有反面证据——对照表自己给自己盖章，验伪不通过")

    if report["failures"]:
        report["verdict"] = "FAIL"

    # 输出
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"\n=== 验伪: {report['verdict']} ===", file=sys.stderr)
    for m in report["metrics_detail"]:
        print(f"  {m['name']}: {m['before']}{m['unit']} → {m['after']}{m['unit']} ({m['direction']}, ×{m['ratio']})", file=sys.stderr)
    for f in report["failures"]:
        print(f"  ✗ [{f['code']}] {f['msg']}", file=sys.stderr)
    if report["verdict"] == "PASS":
        print("  ✓ 对照表齐全 / 测法具体 / 方向一致 / 回归已跑 / 有反面证据", file=sys.stderr)

    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
