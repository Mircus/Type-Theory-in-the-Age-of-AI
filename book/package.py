"""After two XeLaTeX passes, run python3 book/package.py from the repository root.
Requires PyMuPDF only for this publishing step.
"""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
import fitz
from shutil import copyfile

root = Path(__file__).resolve().parent.parent
copyfile(root/'book/detours.pdf', root/'Detours.pdf')
files = ['PROOFS.md', 'Detours.pdf', 'lean-toolchain', 'README.md', 'WORKSHOP.md', 'workshop.html', 'check.py']
for directory, pattern in [('python', '*.py'), ('tests', '*.cjs'), ('tests', '*.py'),
                           ('lean', '*.lean'), ('cubical', '*.agda'), ('notebooks', '*.ipynb')]:
    files.extend(sorted(p.relative_to(root).as_posix() for p in (root/directory).glob(pattern)))
archive = BytesIO()
with ZipFile(archive, 'w', ZIP_DEFLATED) as z:
    for name in files:
        z.write(root/name, name)
source = fitz.open(root/'book/book.pdf')
assert len(source) == 40 and len(source.get_toc()) == 39
source.embfile_add('Workshop.zip', archive.getvalue(), filename='Workshop.zip',
                   desc='Six labs, model studio, notebooks, Lean, Cubical Agda and six essays')
target = root / 'Type_Theory_in_the_Age_of_AI_2e.pdf'
source.save(target, garbage=4, deflate=True)
with fitz.open(target) as result:
    assert result.embfile_get('Workshop.zip') == archive.getvalue()
    print('Created', target.name, 'with', len(files), 'workshop files')
