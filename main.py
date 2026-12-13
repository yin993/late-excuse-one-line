import os
import tempfile

# One-line excuse for being late: specific, absurd, deadpan, under
# the 200-character gate. Drafts considered included a duck-family
# escort and an alarm clock charging interest on a snooze extension;
# the cat-as-landlord line landed fastest.
LINE = "Sorry I'm late: my cat sat on my shoes, and in this house that legally makes her my landlord."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(LINE.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
