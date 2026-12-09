"""PreToolUse guard: keep the answer keys in keys/ away from the main conversation.

Only the subagent named in ALLOWED may reach keys/: the grader, which needs the
key to grade. The quiz skill's draft keys (drafts/NNNN-key.json) hold the same
answers; the grader and the quiz-reviewer, which checks them, may read those.
Exit 0 lets the call go ahead; exit 2 blocks it and the model sees
the message on stderr.

Known gaps: a shell command that builds the name or uses a wildcard (cat k*/*)
is not caught.
"""
import json
import os
import re
import sys

ALLOWED = {"grader"}
DRAFT_KEY_READERS = {"quiz-reviewer"}
DRAFT_MESSAGE = (
    "Blocked: drafts/ holds draft answer keys, which only the quiz-reviewer and the grader may read. "
    "Name another file, and revise a draft key by writing it again with the Write tool."
)
# A shell command that names a draft key, or reads drafts/ through a wildcard.
DRAFT_KEY_COMMAND = re.compile(r"-key\b|\bdrafts[/\\][^\s|;&]*[*?]", re.IGNORECASE)
MESSAGE = (
    "Blocked: only the grader subagent may read keys/. "
    "Leave grading to it, and search a named folder such as lessons/ instead of the whole workspace."
)
KEYS_WORD = re.compile(r"(?<![A-Za-z0-9_])keys(?![A-Za-z0-9_])", re.IGNORECASE)
# Shell searches that read every file below a folder, keys/ included, without naming it.
RECURSIVE_SEARCH = re.compile(
    r"\bgrep\b[^|;&]*\s(-[A-Za-z]*[rR]|--recursive)"
    r"|\brg\b"
    r"|\bfindstr\b[^|;&]*\s/s\b"
    r"|-Recurse\b[^;]*\b(Select-String|Get-Content)\b",
    re.IGNORECASE,
)


def resolve(path, base):
    return os.path.normcase(os.path.realpath(os.path.join(base, path)))


def inside(path, folder):
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def reaches_keys(tool, args, cwd, root):
    keys = resolve("keys", root)
    if tool == "Read":
        return inside(resolve(args["file_path"], cwd), keys)
    if tool == "Grep":
        target = resolve(args.get("path") or ".", cwd)
        # A search of keys/, or of any folder that contains it, returns key contents.
        return inside(target, keys) or inside(keys, target) or bool(KEYS_WORD.search(args.get("glob") or ""))
    if tool == "Glob":
        base = resolve(args.get("path") or ".", cwd)
        return inside(base, keys) or bool(KEYS_WORD.search(args.get("pattern") or ""))
    if tool in ("Bash", "PowerShell"):
        command = args["command"]
        return bool(
            inside(resolve(".", cwd), keys)
            or KEYS_WORD.search(command)
            or RECURSIVE_SEARCH.search(command)
        )
    return False


def reaches_draft_keys(tool, args, cwd, root):
    drafts = resolve("drafts", root)

    def draft_key(path):
        return inside(path, drafts) and "key" in os.path.basename(path).lower()

    if tool == "Read":
        return draft_key(resolve(args["file_path"], cwd))
    if tool == "Grep":
        target = resolve(args.get("path") or ".", cwd)
        # Searching the drafts folder returns the draft keys' lines too.
        return target == drafts or draft_key(target)
    if tool in ("Bash", "PowerShell"):
        return inside(resolve(".", cwd), drafts) or bool(DRAFT_KEY_COMMAND.search(args["command"]))
    return False


def main():
    try:
        data = json.load(sys.stdin)
        agent = data.get("agent_type")
        if agent in ALLOWED:
            return 0
        cwd = data.get("cwd") or os.getcwd()
        root = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
        call = (data["tool_name"], data["tool_input"], cwd, root)
        message = None
        if reaches_keys(*call):
            message = MESSAGE
        elif agent not in DRAFT_KEY_READERS and reaches_draft_keys(*call):
            message = DRAFT_MESSAGE
    except Exception as error:  # input it cannot judge is blocked on purpose
        print(f"Blocked: the keys guard could not read this call ({error!r}).", file=sys.stderr)
        return 2
    if message:
        print(message, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
