import os
import shutil

LINE = "3 a.m.: I lit him eating cold jollof, mumbling 'just one spoon,' knowing the dog gets blamed at breakfast — the dog was asleep against my warm door."
OUT = os.environ.get('MAKEFUN_OUT', '/output')


def main():
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and "\r" not in LINE

    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
