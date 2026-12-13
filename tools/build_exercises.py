#!/usr/bin/env python3
"""Build the read-only student exercise pages in exercises/ from the
original CC BY 4.0 notebooks in original_materials/*/practical/Notebooks/.

original_materials/ (notebooks, answers, PDFs) is NOT part of the public
repository. It is kept locally, by default in ../ngs-md877717-instructor/
next to this repository; set NGS_ORIGINALS to use another location.
Images used by the pages are copied into exercises/<module>/images/.

The practice data that students work on lives in course_data/ (copied to
/home/manager/course_data in the codespace). For the Unix module it was
moved up from unix/practical/Notebooks/ to unix/, so the paths below are
rewritten to match.

The notebooks themselves are left untouched. Every change made for the
Codespaces environment is listed in FIXES below, so it is easy to see
what differs from the originals.

Run from the repository root:  python3 tools/build_exercises.py
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "exercises"
ORIGINALS = Path(os.environ.get(
    "NGS_ORIGINALS", ROOT.parent / "ngs-md877717-instructor" / "original_materials"))

# (output folder, course_data module, title, [notebook pages in order])
MODULES = [
    ("1_unix", "unix", "Unix crash course",
     ["index", "basic", "files", "grep", "awk", "bash_scripts",
      "advanced_bash", "unix_cheat_sheet"]),
    ("2_file_formats_and_qc", "data_formats", "File formats and QC",
     ["index", "formats", "assessment", "conversion"]),
    ("3_read_alignment", "read_alignment", "Read alignment",
     ["index", "alignment", "visualisation", "workflows"]),
]

BANNER = (
    "> ⌨️ **Type every command into the Terminal on the right.**\n"
    "> This page is a guide to read, not a notebook: nothing on it can be run, "
    "and there are no Run buttons like in Colab.\n"
    "> Commands are shown in grey boxes. Typing them yourself is the best way to learn.\n"
)


def html_report_note(folder):
    return (
        "\n\n> 📊 **Viewing the HTML report in the codespace.** There is no desktop web "
        "browser here, so start a small web server for the folder that holds the report:\n>\n"
        "> ```bash\n"
        f"> python3 -m http.server 8000 --directory {folder}\n"
        "> ```\n>\n"
        "> A pop-up offers **Open in Browser**: click it. (Or open the **Ports** tab next to "
        "the Terminal and click the globe icon 🌐 beside port 8000.) "
        "When you have finished, click in the Terminal and press **Ctrl+C** to stop the web server.\n\n"
    )


IGV_NOTE = (
    "\n\n> 🖥️ **IGV in the codespace.** IGV is a desktop program, so here it opens on a "
    "**virtual desktop** in another browser tab. After typing the command, open the **Ports** "
    "tab next to the Terminal, find **IGV desktop (6080)**, click the globe icon 🌐, then click "
    "**Connect**. IGV can take up to a minute to appear. To find your files in IGV's "
    "*Open* dialogs, go to `/home/manager/course_data/`.\n\n"
)

# Replacements applied to every page (no error if absent).
GLOBAL = [
    ("open a new terminal on your computer and type the command below",
     "type the command below into the Terminal on the right"),
    ("These are already installed on the VM you are using.",
     "These are already installed in your codespace."),
]

# Page-specific fixes: (old, new). Each one must match at least once,
# so the build fails loudly if the original notebooks ever change.
FIXES = {
    ("unix", "index"): [
        ("cd /home/manager/course_data/unix/practical/Notebooks", "cd /home/manager/course_data/unix"),
    ],
    ("unix", "basic"): [
        ("``/home/manager/course_data/unix/practical/Notebooks``", "``/home/manager/course_data/unix``"),
        ("For the file called `index.ipynb` under the `unix` directory",
         "For the file called `Styphi.fa` in the `basic/Styphi` directory under the `unix` directory"),
        ("ls /home/manager/course_data/unix/practical/Notebooks/index.ipynb",
         "ls /home/manager/course_data/unix/basic/Styphi/Styphi.fa"),
        ("](basic/directory_structure.png", "](../../docs/images/unix_directory_structure.svg"),
        ("``/home/manager/pathogen-informatics-training/Notebooks/Unix/basic/Styphi``",
         "``/home/manager/course_data/unix/basic/Styphi``"),
        ("`Stypi.gff`", "`Styphi.gff`"),
        ("in the `Unix` directory", "in the `unix` directory (`~/course_data/unix`)"),
    ],
    ("unix", "bash_scripts"): [
        ("What text editors are available will depend on your system. For example, gedit in "
         "Linux. Do not try to use a word processor, such as Word!  If you don't already have a "
         "favorite, try gedit by running the following command:",
         "Do not try to use a word processor, such as Word! In the codespace you can use the "
         "built-in text editor. This command creates the file `hello.sh` in your `scripts` "
         "directory and opens it in the editor:"),
        ("gedit &", "code ~/scripts/hello.sh"),
        ("and save this to a file called `hello.sh` in your new `scripts` directory.",
         "and save it with **Ctrl+S** (**Cmd+S** on a Mac). The file is `hello.sh` in your "
         "new `scripts` directory."),
    ],
    ("unix", "advanced_bash"): [
        ("`bash_scripts/exercise_3.gff`", "`exercise_3.gff` (in the `advanced_bash` directory)"),
        ("You can find the answers to all exercises in this tutorial [here](answers.ipynb).", ""),
    ],
    ("data_formats", "formats"): [
        ("either in a web browser or you can find a copy in the QC directory as you may need",
         "in a new browser tab, as you may need"),
    ],
    ("data_formats", "assessment"): [
        ("Now in your web browser open the file lane1-plots/index.html to view the QC information.",
         "Now open the file `data/lane1-plots/index.html` to view the QC information."
         + html_report_note("data/lane1-plots")),
    ],
    ("data_formats", "conversion"): [
        ("picard FastqToSam F1=data/13681_1#18_1.fastq.gz F2=data/13681_1#18_2.fastq.gz "
         "O=data/13681_1#18.sam SM=13681_1#18",
         "picard FastqToSam -F1 data/13681_1#18_1.fastq.gz -F2 data/13681_1#18_2.fastq.gz "
         "-O data/13681_1#18.sam -SM 13681_1#18"),
    ],
    ("read_alignment", "index"): [
        ("The final command should launch the genome viewer IGV.",
         "The final command should launch the genome viewer IGV." + IGV_NOTE),
    ],
    ("read_alignment", "alignment"): [
        ("In your web browser open the file called md5638_plot.html to view the QC information "
         "and anser the following questions:",
         "Open the file `md5638_plot/index.html` to view the QC information and answer the "
         "following questions:" + html_report_note("md5638_plot")),
    ],
    ("read_alignment", "visualisation"): [
        ("Start IGV by typing:", "Start IGV by typing:" + IGV_NOTE),
        (" You can find a copy of this tutorial in your manual.", ""),
    ],
    ("read_alignment", "workflows"): [
        ("In a web browser open the file called plots.html to view the QC information.",
         "Open the file `plot/index.html` to view the QC information." + html_report_note("plot")),
        ("Start IGV by typing:", "Start IGV by typing:" + IGV_NOTE),
    ],
}

# Whole code cells to replace: {(module, page): {old_cell: new_cell}}
CODE_CELL_FIXES = {
    ("read_alignment", "index"): {"igv": "igv &"},
    # The example scripts are not on the PATH, so run them from the current directory.
    ("unix", "advanced_bash"): {
        "options_example.sh test_file 2": "./options_example.sh test_file 2",
        "options_example.3.sh": "./options_example.3.sh",
    },
}

LINK_RE = re.compile(r"\[([^\]]+)\]\(([\w-]+)\.ipynb(#[\w-]+)?\)")
IMG_RE = re.compile(r'(?<=\]\()((?:img|images|basic)/[^)\s"]+)|(?<=src=")((?:img|images|basic)/[^"]+)')


def out_name(i, page):
    return f"{i:02d}_{'introduction' if page == 'index' else page}.md"


def convert(folder, module, title, pages):
    nb_dir = ORIGINALS / module / "practical" / "Notebooks"
    names = {p: out_name(i, p) for i, p in enumerate(pages)}
    (OUT / folder / "images").mkdir(parents=True, exist_ok=True)
    problems = []

    def copy_image(m):
        src = m.group(1) or m.group(2)
        shutil.copy2(nb_dir / src, OUT / folder / "images" / Path(src).name)
        return "images/" + Path(src).name

    for i, page in enumerate(pages):
        cells = json.load(open(nb_dir / f"{page}.ipynb"))["cells"]
        fixes = FIXES.get((module, page), [])
        hits = [0] * len(fixes)
        code_fixes = CODE_CELL_FIXES.get((module, page), {})
        parts = []
        for c in cells:
            src = "".join(c["source"]).strip("\n")
            if not src.strip():
                continue
            if c["cell_type"] == "code" and src.strip() in code_fixes:
                src = code_fixes[src.strip()]
            for old, new in GLOBAL:
                src = src.replace(old, new)
            for k, (old, new) in enumerate(fixes):
                if old in src:
                    hits[k] += src.count(old)
                    src = src.replace(old, new)
            if c["cell_type"] == "code":
                parts.append(f"```bash\n{src}\n```")
            else:
                src = IMG_RE.sub(copy_image, src)

                def relink(m):
                    target = m.group(2)
                    anchor = (m.group(3) or "").lower()  # VS Code uses lowercase heading anchors
                    if target in names:
                        return f"[{m.group(1)}]({names[target]}{anchor})"
                    problems.append(f"{module}/{page}: link to {target}.ipynb dropped")
                    return m.group(1)
                src = LINK_RE.sub(relink, src)
                parts.append(src)
        for k, n in enumerate(hits):
            if n == 0:
                problems.append(f"FIX NOT APPLIED {module}/{page}: {fixes[k][0][:70]!r}")

        nav = [f"[Contents]({names['index']})"]
        if i > 0:
            nav.insert(0, f"[⬅ Previous]({names[pages[i - 1]]})")
        if i + 1 < len(pages):
            nav.append(f"[Next ➡]({names[pages[i + 1]]})")
        footer = (f"\n\n---\n\n{' · '.join(nav)}\n\n"
                  f"<sub>{title}. Adapted from the WTAC-NGS `{module}` course "
                  f"(https://github.com/WTAC-NGS/{module}), CC BY 4.0. "
                  "See README.md for credits and changes.</sub>\n")
        text = BANNER + "\n" + "\n\n".join(parts) + footer
        (OUT / folder / names[page]).write_text(text)
    return problems


def main():
    if not ORIGINALS.is_dir():
        sys.exit(f"Original materials not found at {ORIGINALS}. Set NGS_ORIGINALS.")
    for folder, *_ in MODULES:
        shutil.rmtree(OUT / folder, ignore_errors=True)
    problems = []
    for m in MODULES:
        problems += convert(*m)
    for p in problems:
        print(p)
    if any(p.startswith("FIX NOT APPLIED") for p in problems):
        sys.exit(1)
    print("Built exercise pages in", OUT)


if __name__ == "__main__":
    main()
