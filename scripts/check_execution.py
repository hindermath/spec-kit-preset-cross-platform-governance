"""Read-only comparison of independently pinned requirements and observed run data."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    check(len(dict(pairs)) == len(pairs), "duplicate key")
    return dict(pairs)


def load(path, digest):
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == digest, "manifest hash mismatch")
    return json.loads(data, object_pairs_hook=unique)


def file_digest(root, path):
    check(type(path) is str and path and not Path(path).is_absolute() and '\\' not in path and ':' not in path and
          all(segment not in ('', '.', '..') for segment in path.split('/')), "relative path required")
    target = root / path
    check(target.is_relative_to(root) and target.resolve(strict=True) == target and target.is_file(), "missing or linked file")
    digest = hashlib.sha256()
    with target.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def tokens(value):
    check(type(value) is list and all(type(v) is str and v for v in value), "invalid argument list")
    return value


def verify(root, plan, run):
    check(plan["schema"] == run["schema"] == "1", "unknown format")
    for key in ("attempt", "platform", "architecture", "toolchain", "source", "cache", "program"):
        check(isinstance(plan[key], str) and plan[key].strip() and plan[key] == run[key], key + " mismatch")
    check(tokens(plan['compiler']) == tokens(run['compiler']), "compiler options mismatch")
    check(type(run['exit']) is int and run['exit'] == 0, "execution failed")
    check(run["origin"] in ("direct", "reused", "substitute"), "missing test origin")
    check(run["origin"] != "substitute", "substitute cannot establish direct evidence")
    if run["origin"] == "reused":
        check(run["reuseKey"] == {k: plan[k] for k in (
            "platform", "architecture", "toolchain", "source", "compiler", "sha256", "args")},
            "reuse context changed")
    for name in ("originals", "locks", "target", "additional"):
        inventory = plan[name]
        check(type(inventory) is dict, "invalid " + name)
        if not inventory:
            reason = plan["notApplicable"][name]
            check(type(reason) is str and reason.strip(), name + " requires a rationale")
        for path, digest in inventory.items():
            if name in ("target", "additional"):
                path = plan["cache"] + "/" + path
            check(file_digest(root, path) == digest, name + " hash mismatch")
    for key in ("build", "package", "program"):
        check(file_digest(root, plan[key]) == plan["sha256"], key + " mismatch")
    check(run["sha256"] == plan["sha256"], "executed bytes changed")
    expected = tokens(plan["args"])
    actual = tokens(run["args"])
    # Only a declared prefix of independent switches may be permuted. Keep
    # every operand and the remainder of the command in the original order.
    switches = tokens(plan["unorderedPrefix"])
    count = len(switches)
    check(len(set(switches)) == count and all(re.fullmatch(r'-{1,2}[A-Za-z][A-Za-z0-9-]*', v)
          for v in switches) and expected[:count] == switches, "invalid independent options")
    check(sorted(actual[:count]) == sorted(switches) and actual[count:] == expected[count:],
          "arguments mismatch")
    return {"origin": run["origin"], "target": len(plan["target"]),
            "additional": len(plan["additional"]), "attempt": plan["attempt"]}


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False,
        description="Ausführungsnachweis prüfen / Check execution evidence")
    parser.add_argument("root", type=Path)
    for name in ("plan", "run"):
        parser.add_argument(name, type=Path)
        parser.add_argument(name + "_sha256")
    args = parser.parse_args()
    try:
        result = verify(args.root.resolve(strict=True), load(args.plan, args.plan_sha256),
                        load(args.run, args.run_sha256))
    except (ValueError, KeyError, TypeError, RecursionError, OSError) as exc:
        print("Gesperrt / Blocked:", exc, file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
