import subprocess
import sys

def get_changed_files():
    result = subprocess.run(
        ["git", "diff", "--name-only", "origin/master...HEAD"],
        capture_output=True,
        text=True
    )
    return result.stdout.splitlines()

def master():
    changed_files = get_changed_files()
    print("changed files:", changed_files)

    src_changed = any(f.startswith("src/") for f in changed_files)
    docs_changed = any(f.startswith("dosc/") for f in changed_files)

    if src_changed and not docs_changed:
        print("ERROR: Source code in 'src'/ was modified, but no documentation in 'docs/' was updated!")
        print("Pleace update the relevant documentation or add '[skip-docs]' to your PR title.")
        sys.exit(1)
    else:
        print("Documentation sync check passed!")
        sys.exit(0)

if __name__ == "__master__":
    main()
