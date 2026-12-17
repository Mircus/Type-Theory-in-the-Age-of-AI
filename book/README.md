# Type Theory in the Age of AI

This is the editable source for the 6 × 9 inch illustrated booklet. The PDF has 40 pages including the cover. Its contents page links to the six parts and the workshop. The footer returns to the contents.

## Build

Extract the archive, keeping the two PNG illustrations beside book.tex. Use XeLaTeX with a recent TeX Live installation. The fonts used in the supplied edition are URW P052 (including P052-Bold), IBM Plex Sans with bold, and DejaVu Sans Mono. They need to be available to the system font manager. The math fonts are supplied by TeX. The packages used include fontspec, geometry, amsmath, amssymb, TikZ, graphicx and hyperref.

Run the following commands in the extracted directory.

    xelatex -interaction=nonstopmode -halt-on-error book.tex
    xelatex -interaction=nonstopmode -halt-on-error book.tex

The second pass sets the cover position and PDF bookmarks. The output is book.pdf.

## Edit

Each pg environment holds a single page. The diagram code lives beside the text it illustrates. The optional argument of pg controls the title size. The title, page number, links and bottom line are handled by the page template. The body has a fixed height, so check the HEIGHT messages in the log and inspect any overfull box warnings after changing the text or fonts. If you move a topic, update the printed page references by hand.

The cover art and the three panels of plates.png were generated for this booklet. The mathematical diagrams are drawn directly in TikZ. The accompanying Lean and Cubical Agda modules check selected results. See ../PROOFS.md for their scope. The circle calculation on page 28 is a proof sketch.

## Package the companion edition

Run the same two XeLaTeX passes with detours.tex to produce the six companion pages. Then return to the repository root. Run `python3 book/package.py` with PyMuPDF installed. This step embeds the offline Workshop.zip attachment in the 40-page PDF. The script updates the root PDF, so save a copy of any edits to that file first. To add the attachment again after editing the workshop, rerun the script using the same unmodified typeset book/book.pdf.
