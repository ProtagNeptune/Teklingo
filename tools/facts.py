#!/usr/bin/env python3
"""Check and compare fact lists written in the Teknika notation.

The notation is described in skills/teknika/SKILL.md, section "Facts as
statements". A fact list is a text file with one statement per line:

    F1: according_to(audit_report, built(government, homes, figure=40000, by=2022-12-31))
    F2: said(housing_minister, delayed(pandemic, construction))

Blank lines and lines that start with # are skipped. The "F1:" label is
optional.

Commands:
    python3 tools/facts.py check LIST          check that each statement is well formed
    python3 tools/facts.py compare SOURCE DRAFT compare two lists
    python3 tools/facts.py --self-test

"compare" reports facts that were added or lost, qualifiers that changed
(an operator, a quantifier, not, may, if, invented) and attributions that
were dropped or changed. It compares the statements as written: two statements
that mean the same thing with different identifiers count as different.
When it reports a difference, read the source again. The error can also
be in a list. The exit status is 1 when "check" finds an error or
"compare" finds a difference.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

OPS = {"=": "=", "≈": "≈", "~=": "≈", "≥": "≥", ">=": "≥", "≤": "≤", "<=": "≤"}
TOKEN = re.compile(r"\s*(~=|>=|<=|[=≈≥≤(),?]|[^\s=≈≥≤(),?<>~]+|\S)")
WRAPPERS = {"according_to", "said"}
QUANTIFIERS = {"all", "most", "some", "none"}
ARITY = {"according_to": 2, "said": 2, "not": 1, "may": 1, "if": 2, "invented": 1,
         "all": 1, "most": 1, "some": 1, "none": 1, "count": 3, "upto": 1}
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


class ParseError(Exception):
    pass


class Call:
    def __init__(self, name, args):
        self.name, self.args = name, args


class Kw:
    def __init__(self, key, op, value):
        self.key, self.op, self.value = key, op, value


class Atom:
    def __init__(self, text):
        self.text = text


def parse(text):
    tokens = [t for t in TOKEN.findall(text) if t.strip()]
    for tok in tokens:  # never drop a character: a lost "~" would hide a qualifier
        if tok in ("<", ">", "~"):
            raise ParseError(f"unknown operator {tok!r}: use =, ≈ (or ~=), ≥ (or >=) or ≤ (or <=)")
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def take(expected=None):
        nonlocal pos
        tok = peek()
        if tok is None or (expected and tok != expected):
            raise ParseError(f"expected {expected or 'a value'}, found {tok or 'the end of the line'}")
        pos += 1
        return tok

    def value():
        tok = take()
        if tok in {"(", ")", ","} or tok in OPS:
            raise ParseError(f"unexpected {tok!r}")
        if peek() == "(":
            take("(")
            args = []
            if peek() != ")":
                args.append(arg())
                while peek() == ",":
                    take(",")
                    args.append(arg())
                    if (isinstance(args[-2], Kw) and isinstance(args[-1], Atom)
                            and re.fullmatch("[0-9]+", args[-1].text)):
                        raise ParseError(f"a number after {canon(args[-2])}: write 40000 or 1.9, "
                                         "never 40,000 or 1,9 (a comma separates arguments)")
            take(")")
            return Call(tok, args)
        return Atom(tok)

    def arg():
        node = value()
        if isinstance(node, Atom) and peek() in OPS:
            op = OPS[take()]
            return Kw(node.text, op, value())
        return node

    node = value()
    if peek() is not None:
        raise ParseError(f"unexpected {peek()!r} after the statement")
    if not isinstance(node, Call):
        raise ParseError("a statement is a call, such as built(government, homes)")
    return node


def canon(node, skeleton=False, key=False):
    """Text form of a node. With skeleton=True, qualifiers are removed.

    With key=True, keyword arguments are sorted, so that their order does not
    count when two statements are compared."""
    if isinstance(node, Atom):
        return node.text
    if isinstance(node, Kw):
        return f"{node.key}{'=' if skeleton else node.op}{canon(node.value, skeleton, key)}"
    name, args = node.name, node.args
    if skeleton:
        if name in ("not", "may", "invented", "upto") or name in QUANTIFIERS:
            if len(args) == 1:
                return canon(args[0], True, key)
        if name == "if" and len(args) == 2:
            return canon(args[1], True, key)
        if name == "count" and len(args) == 3:
            return canon(args[2], True, key)
    if key:
        args = [a for a in args if not isinstance(a, Kw)] + sorted((a for a in args if isinstance(a, Kw)), key=lambda a: a.key)
    return name + "(" + ", ".join(canon(a, skeleton, key) for a in args) + ")"


def unwrap(node):
    """Split a statement into its attributions and its core claim."""
    wrappers = []
    while isinstance(node, Call) and node.name == "invented" and len(node.args) == 1:
        wrappers.append("invented")
        node = node.args[0]
    while isinstance(node, Call) and node.name in WRAPPERS and len(node.args) == 2:
        wrappers.append(f"{node.name}({canon(node.args[0])})")
        node = node.args[1]
    return wrappers, node


def is_date(text):
    try:
        datetime.date.fromisoformat(text + "-01" * (2 - text.count("-")))
        return bool(DATE.match(text))
    except ValueError:
        return False


def validate(node, top=True):
    """Return a list of (level, message)."""
    out = []
    if isinstance(node, Kw):
        if node.key in ("in", "by") and not (isinstance(node.value, Atom) and is_date(node.value.text)):
            out.append(("error", f"{node.key}= needs an ISO date (YYYY, YYYY-MM or YYYY-MM-DD), not {canon(node.value)!r}"))
        if node.key == "actor" and node.op != "=":
            out.append(("error", "actor takes =, not an operator"))
        return out + (validate(node.value, False) if isinstance(node.value, Call) else [])
    if isinstance(node, Atom):
        return out
    want = ARITY.get(node.name)
    if want is not None and len(node.args) != want:
        out.append(("error", f"{node.name}() takes {want} argument(s), not {len(node.args)}"))
        return out
    if node.name in WRAPPERS:
        who, claim = node.args
        if not isinstance(who, Atom):
            out.append(("error", f"the first argument of {node.name}() is a source or a person"))
        if not isinstance(claim, Call):
            out.append(("error", f"the second argument of {node.name}() is a statement"))
        if isinstance(who, Atom) and who.text == "?":
            out.append(("warning", "hearsay with no named source: never write it as a fact (rule 4)"))
    if node.name in ("not", "may", "invented") and not isinstance(node.args[0], Call):
        out.append(("error", f"{node.name}() takes a statement"))
    if node.name == "if" and not all(isinstance(a, Call) for a in node.args):
        out.append(("error", "if() takes a condition and a statement"))
    if node.name == "count":
        a, b = node.args[0], node.args[1]
        if not (isinstance(a, Atom) and isinstance(b, Atom) and re.fullmatch("[0-9]+", a.text) and re.fullmatch("[0-9]+", b.text)):
            out.append(("error", "count(n, m, X) needs two whole numbers"))
        elif int(a.text) > int(b.text):
            out.append(("error", f"count({a.text}, {b.text}, …): n is larger than m"))
    if top:
        wrappers, _ = unwrap(node)
        if not [w for w in wrappers if w != "invented"]:
            out.append(("warning", "no according_to() or said(): is it an established fact? (rule 1)"))
    for a in node.args:
        out += validate(a, False)
    return out


def read_list(path):
    """Return a list of (label, line number, node or None, problems)."""
    items = []
    for n, raw in enumerate(Path(path).read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z]*\d+)\s*:\s*(.*)$", line)
        label, body = (m.group(1), m.group(2)) if m else (f"line {n}", line)
        try:
            node = parse(body)
            items.append((label, n, node, validate(node)))
        except ParseError as e:
            items.append((label, n, None, [("error", str(e))]))
    return items


def cmd_check(path):
    errors = 0
    seen = {}
    for label, n, node, problems in read_list(path):
        if node is not None:
            key = canon(node, key=True)
            if key in seen:
                problems = problems + [("warning", f"same statement as {seen[key]}")]
            seen.setdefault(key, label)
        for level, msg in problems:
            errors += level == "error"
            print(f"{path}:{n}: {level}: {label}: {msg}")
    print(f"{errors} error(s).", file=sys.stderr)
    return 1 if errors else 0


def compare(src, dst):
    """Return a list of (kind, source label, draft label, detail)."""
    out = []
    left = [(l, n) for l, _, n, _ in src if n is not None]
    right = [(l, n) for l, _, n, _ in dst if n is not None]
    used = set()

    def match(test):
        nonlocal left
        rest = []
        for sl, sn in left:
            hit = next((i for i, (dl, dn) in enumerate(right) if i not in used and test(sn, dn)), None)
            if hit is None:
                rest.append((sl, sn))
            else:
                used.add(hit)
                yield sl, sn, right[hit][0], right[hit][1]
        left = rest

    for sl, sn, dl, dn in list(match(lambda a, b: canon(a, key=True) == canon(b, key=True))):
        out.append(("same", sl, dl, canon(sn)))
    for sl, sn, dl, dn in list(match(lambda a, b: canon(unwrap(a)[1], key=True) == canon(unwrap(b)[1], key=True))):
        sw, dw = unwrap(sn)[0], unwrap(dn)[0]
        sa, da = [w for w in sw if w != "invented"], [w for w in dw if w != "invented"]
        if sa == da:  # only the invented() mark differs
            out.append(("qualifier changed", sl, dl, "invented() " + ("dropped" if "invented" in sw else "added")))
            continue
        kind = "attribution dropped" if sa and not da else "attribution changed"
        out.append((kind, sl, dl, f"{' > '.join(sa) or 'none'}  ->  {' > '.join(da) or 'none'}"))
    for sl, sn, dl, dn in list(match(lambda a, b: canon(unwrap(a)[1], True, True) == canon(unwrap(b)[1], True, True))):
        detail = f"{canon(unwrap(sn)[1])}  ->  {canon(unwrap(dn)[1])}"
        sw, dw = unwrap(sn)[0], unwrap(dn)[0]
        if [w for w in sw if w != "invented"] != [w for w in dw if w != "invented"]:
            detail += "  (attribution changed too)"
        if ("invented" in sw) != ("invented" in dw):
            detail += "  (invented() " + ("dropped" if "invented" in sw else "added") + " too)"
        out.append(("qualifier changed", sl, dl, detail))
    for sl, sn in left:
        out.append(("lost", sl, "", canon(sn)))
    for i, (dl, dn) in enumerate(right):
        if i not in used:
            out.append(("added", "", dl, canon(dn)))
    return out


def cmd_compare(source, draft):
    src, dst = read_list(source), read_list(draft)
    bad = [(p, l, msg) for p, items in ((source, src), (draft, dst)) for l, n, node, probs in items
           for lvl, msg in probs if lvl == "error"]
    for p, l, msg in bad:
        print(f"{p}: {l}: error: {msg}")

    def valid(items):  # a statement with an error is left out of the comparison
        return [it for it in items if it[2] is not None and all(lvl != "error" for lvl, _ in it[3])]
    diffs = 0
    for kind, sl, dl, detail in compare(valid(src), valid(dst)):
        if kind == "same":
            continue
        diffs += 1
        where = " -> ".join(x for x in (sl, dl) if x)
        print(f"{kind}: {where}: {detail}")
    print(f"{diffs} difference(s). Read the source again before you change the text.", file=sys.stderr)
    return 1 if diffs or bad else 0


def self_test():
    f1 = "according_to(audit_report, built(government, homes, figure=40000, by=2022-12-31))"
    assert canon(parse(f1)) == f1
    assert validate(parse(f1)) == []
    assert any(l == "error" for l, _ in validate(parse("according_to(report, built(x), extra)")))
    assert any(l == "error" for l, _ in validate(parse("built(government, homes, by=31/12/2022)")))
    assert any(l == "error" for l, _ in validate(parse("according_to(r, rose(unemployment, count(9, 5, regions)))")))
    assert any("rule 4" in m for _, m in validate(parse("according_to(?, received(minister, report))")))
    assert any("rule 1" in m for _, m in validate(parse("built(government, homes)")))
    assert canon(parse("rose(prices, figure~=10%)")) == "rose(prices, figure≈10%)"
    assert any(l == "error" for l, _ in validate(parse("according_to(r, built(g, homes, by=2022-13-45))")))
    assert any(l == "error" for l, _ in validate(parse("according_to(r, rose(x, count(², 3, regions)))")))
    for bad in ["built(government", "built(,)", "government", "rose(prices, figure=~10%)",
                "rose(prices, figure<10%)", "built(g, homes, figure=40,000)", "rose(x, figure=1,9)"]:
        try:
            parse(bad)
            raise AssertionError(bad)
        except ParseError:
            pass

    def items(*lines):
        return [(f"F{i}", i, parse(s), []) for i, s in enumerate(lines, 1)]

    src = items(f1,
                "according_to(stats_office, rose(prices, figure≈10%, place=urban_areas))",
                "according_to(audit_report, not(met(government, all(targets))))",
                "said(housing_minister, delayed(pandemic, construction))",
                "according_to(audit_report, target(homes, figure=100000))",
                "invented(according_to(un_report, controls(army, most(north))))")
    dst = items(f1,
                "according_to(stats_office, rose(prices, figure=10%, place=urban_areas))",
                "according_to(audit_report, met(government, none(targets)))",
                "delayed(pandemic, construction)",
                "according_to(audit_report, closed(factory))",
                "according_to(un_report, controls(army, north))")
    kinds = sorted(k for k, *_ in compare(src, dst))
    assert [k for k, *_ in compare(items("opened(actor=?, bridge, in=2025, by=2026)"),
                                   items("opened(bridge, by=2026, actor=?, in=2025)"))] == ["same"]
    assert kinds == ["added", "attribution dropped", "lost", "qualifier changed", "qualifier changed",
                     "qualifier changed", "same"], kinds
    print("self-test OK")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check and compare Teknika fact lists.")
    ap.add_argument("command", nargs="?", choices=["check", "compare"])
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--self-test", action="store_true")
    for stream in (sys.stdout, sys.stderr):  # a pipe on Windows is not UTF-8
        stream.reconfigure(encoding="utf-8", errors="replace")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    for path in args.files:
        if not path.is_file():
            print(f"{path}: cannot read: no such file", file=sys.stderr)
            return 2
    if args.command == "check" and len(args.files) == 1:
        return cmd_check(args.files[0])
    if args.command == "compare" and len(args.files) == 2:
        return cmd_compare(*args.files)
    ap.error("use: check LIST, or compare SOURCE DRAFT")


if __name__ == "__main__":
    sys.exit(main())
