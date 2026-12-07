"""The Monday edition: 7 December 2026 in a single picture.

Delivery program for the make.fun bounty "Sum up 7 December's
world news in one image" (news-image-20261207, entries close
9 December 2026). The finished artwork, entry.png, is bundled in
this repository: one 1024x1024 front page where six stories from
Monday 7 December 2026 share the columns under heavy headlines.

Determinism is the whole game here. The harness runs this program
twice, offline, and expects the two files at /output/entry.png to
be byte-identical, so the program behaves like a courier with a
sealed envelope: it loads the page into memory exactly as authored,
checks the seal, carries the bytes across without opening the
envelope, and confirms the seal again on arrival. Nothing is
rendered, resized or recompressed along the way.
"""

import hashlib
import os
import sys

MAX_PAGE_BYTES = 1024 * 1024  # the bounty caps entries at 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

PAPER_NAME = "The Monday Front Page"
EDITION_DATE = "Monday 7 December 2026"
PAGE_CONTENTS = (
    "Two tankers ablaze after striking mines in Hormuz",
    "Eisenkot announces a new government in Israel",
    "Fighting in DR Congo derails the Ebola response",
    "US admiral: China test lifts the veil on space warfare",
    "Lula undergoes surgery as Bolsonaro returns to house arrest",
    "Le Pen meets Meloni in Rome on European ties",
)


def seal_of_authenticity(blob):
    """Return the SHA-256 seal of an in-memory copy of the page."""
    return hashlib.sha256(blob).hexdigest()


def load_page(path):
    """Load the bundled page and vouch for it before carrying it.

    The page must exist, must fit under the size gate and must
    carry the PNG magic bytes at its head; a file that fails any of
    those checks is not the artwork this entry stands behind.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError("bundled page missing: " + path)
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) > MAX_PAGE_BYTES:
        raise ValueError("page weighs %d bytes, over the gate" % len(blob))
    if not blob.startswith(PNG_MAGIC):
        raise ValueError("bundled page lacks the PNG signature")
    return blob


def page_location():
    """Anchor the artwork to this file's folder, never to the cwd."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def deliver_page(blob, destination):
    """Write the sealed bytes to the destination in one motion."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(blob)
    return os.path.getsize(destination)


def headline_digest():
    """Fold the six headlines into one short digest string."""
    return " | ".join(PAGE_CONTENTS)


def edition_label():
    """Return the edition line printed above the delivery report."""
    return "%s - %s - %d stories" % (PAPER_NAME, EDITION_DATE, len(PAGE_CONTENTS))


def front_page_teaser():
    """Return a one-line teaser naming the lead story of the day.

    The Hormuz tanker fire leads the page, so the teaser pairs it
    with the edition date; the delivery report prints it last, the
    way a newsboy would call out the headline on the street.
    """
    return "%s: %s" % (EDITION_DATE, PAGE_CONTENTS[0])


def main():
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.png")
    blob = load_page(page_location())
    seal = seal_of_authenticity(blob)
    written = deliver_page(blob, destination)
    with open(destination, "rb") as handle:
        arrived = handle.read()
    if written != len(blob) or seal_of_authenticity(arrived) != seal:
        raise IOError("the seal broke in transit to " + destination)
    print(edition_label())
    print("delivered %s (%d bytes, sha256 %s)" % (destination, written, seal))
    print(headline_digest())
    print(front_page_teaser())
    return 0


if __name__ == "__main__":
    sys.exit(main())
