"""Write one Indonesian short story to /output/entry.txt.

The story: Nara, nine years old, waits on the pier for her father to
come home from the sea. On the night of a storm she gives her last
lantern light to a stranded little whale — and the light comes back
as the guide that brings every boat home.
"""

import os
import sys

# Original Indonesian short story, written for this entry. Complete:
# a character who wants something, a storm, a choice, a turn, an
# ending that lands. Concrete scenes an animator could draw shot by
# shot: the pier, the bottle lanterns, the rain, the whale on the sand,
# the light travelling from hand to hand.
STORY = (
    "Di ujung dermaga, Nara, sembilan tahun, menunggu ayahnya pulang melaut. "
    "Setiap sore ia menyalakan lentera kecil dari botol bekas — satu cahaya "
    "untuk setiap perahu yang belum kembali.\n\n"
    "Malam itu badai datang. Ombak menelan dermaga, lentera padam satu demi "
    "satu, tinggal satu: lentera Nara, yang ia peluk erat di dada.\n\n"
    "Di tengah hujan, ia melihat seekor paus kecil terdampar di pasir, "
    "matanya memantulkan cahaya itu. Nara membuka botolnya, menuangkan "
    "cahaya ke punggung paus itu, dan paus itu berenang kembali ke laut, "
    "membawa cahaya itu seperti bintang yang berenang.\n\n"
    "Sejak malam itu, setiap perahu yang pulang mengikuti cahaya di laut — "
    "dan Nara tahu, cahaya yang diberikan tidak pernah hilang, ia hanya "
    "berpindah tangan."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_story(text):
    assert text.strip(), "story must not be blank"
    assert 1 <= len(text) <= 1000, "story must be 1 to 1000 characters"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_story(STORY)
    store(destination(sys.argv), STORY)


if __name__ == "__main__":
    run()
