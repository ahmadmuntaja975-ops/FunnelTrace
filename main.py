"""Measure ordered event conversion and identify the largest drop-off."""
import argparse
from html import escape
import json
from pathlib import Path
def analyze(steps, sessions):
    counts = [0]*len(steps)
    for stream in sessions:
        i = 0
        for event in stream:
            if i < len(steps) and event == steps[i]:
                counts[i] += 1
                i += 1
    losses = [a-b for a,b in zip([len(sessions)]+counts,counts)]
    return dict(counts=counts, lost=losses, largest_loss_at=steps[losses.index(max(losses))])


EXAMPLE = {'steps': ['view', 'cart', 'buy'], 'sessions': [['view', 'cart', 'buy'], ['view', 'buy'], ['view']]}


def report(data, result):
    """Build a self-contained report with bars scaled by absolute magnitude."""
    points = list(zip(data["steps"], result["counts"]))
    peak = max((abs(y) for _,y in points), default=0) or 1
    bars = []
    for label, value in points:
        width = 100*abs(value)/peak
        color = "#ffac81" if value < 0 else "#62e2c8"
        bars.append(f'<div><span>{escape(str(label))}</span><b>{value}</b></div>'
                    f'<aside><i style="background:{color};width:{width:.4f}%"></i></aside>')
    raw = escape(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FunnelTrace report</title><style>
body{font:16px/1.5 system-ui;background:#101723;color:#edf3ff;max-width:780px;margin:5vw auto;padding:20px}
h1{font-size:clamp(32px,7vw,56px);letter-spacing:-.05em;margin:0}
small,b{color:#62e2c8}div{display:flex;gap:18px;justify-content:space-between}
aside,i{height:10px;display:block;border-radius:6px}aside{background:#273749;margin:6px 0 18px}
pre{padding:18px;background:#182435;white-space:pre-wrap}body{overflow-wrap:anywhere}
summary{cursor:pointer}details{margin-top:32px}</style>
<small>PYTHON / DATA ANALYSIS</small><h1>FunnelTrace</h1>
<p>Sessions reaching each step</p>""" + "".join(bars) + (
        "<details open><summary>Full results</summary><pre>" + raw + "</pre></details></html>")


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["counts"] == [3,1,1]):
        raise AssertionError(output)
    if not (analyze(["a","b"],[["b","a"]])["counts"] == [1,0]):
        raise AssertionError("Boundary case failed")
    if "<title>FunnelTrace report</title>" not in report(EXAMPLE, output):
        raise AssertionError("Report failed")
    print("Reference, boundary and report checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    parser.add_argument("--report", type=Path, help="Create a new offline HTML report")
    args = parser.parse_args()
    if args.report and (args.example or args.test):
        parser.error("Use --report separately from --example and --test")
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        if args.report:
            html = report(data, value)
            with args.report.open("x", encoding="utf-8") as stream:
                stream.write(html)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
