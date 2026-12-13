# ngs-md877717: NGS course practicals

This repository holds the **data**, the **exercise instructions** and a ready-to-use **computing environment** for the practical sessions of our NGS / genome sequence analysis course.

## For students

You don't need to install anything. You need:
- a computer with a web browser (Chrome, Edge or Firefox work best)
- a **GitHub account**. A free account is fine; [sign up here](https://github.com/signup) before class if you don't have one.

### Step 1: Click the button

Sign in to GitHub, then click this button:

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/akoiwang/ngs-md877717?quickstart=1)

<img src="docs/images/step1-open.svg" alt="The Open in GitHub Codespaces button on this page" width="700">

### Step 2: Create your codespace

A page called **Create a new codespace** opens. Leave the settings as they are and click the green **Create new codespace** button.

If you have opened this course before, the page offers **Resume this codespace**. Click that instead, so you continue where you left off.

<img src="docs/images/step2-create.svg" alt="The Create new codespace page with the green button highlighted" width="700">

### Step 3: Wait 2–5 minutes the first time

A dark screen appears, first saying *Setting up your codespace*, and then the editor opens. In the background, a Terminal copies the course data for you. **Don't close the browser tab.** You're ready when the Terminal shows:

```
Setup finished. Course data is in /home/manager/course_data
```

Later visits take only a few seconds.

<img src="docs/images/step3-wait.svg" alt="The codespace setup screen with the Setup finished message" width="700">

### Step 4: Find your way around

When setup is finished, your screen looks like this:

<img src="docs/images/step4-layout.svg" alt="Codespace layout: instructions on the left, Terminal on the right" width="700">

- **A: Instructions (left).** The *Welcome to the NGS course* page opens on its own. Click a module name to open it:
  - **1. Unix crash course**
  - **2. File formats and QC**
  - **3. Read alignment**
- **B: Terminal (right).** Type every command here and press **Enter**.
- **C: File explorer.** If you close the instructions, click this icon and open the `exercises` folder. Each module is a folder, and each page in it starts with a number (`00_introduction` first).
- **D: Ports.** Some exercises use IGV or an HTML report. The exercise page tells you when to use this tab.

> ⚠️ **The instruction pages are not notebooks.** Unlike Colab, nothing on them can be run. Read the instructions and type each command into the Terminal yourself.

### Step 5: Start the module

Each module's first page (`00_introduction`) begins with a `cd` command that takes you to that module's data. For example, for file formats and QC:

```bash
cd ~/course_data/data_formats/
```

Type it into the Terminal and press **Enter**. Then follow the exercise page from top to bottom, using the **Next ➡** link at the bottom of each page.

**That's it. Now just follow the exercise!** 🎉

### If something goes wrong

| Problem | Fix |
|---|---|
| The instructions show raw text with `#` and `**` symbols | Right-click the page's tab and choose **Reopen Editor With… → Markdown Preview** |
| The Terminal has disappeared | Press **Ctrl+`** (the key above Tab), or use the menu ☰ → **View → Terminal** |
| The Terminal is at the bottom, not on the right | Menu ☰ → **View → Appearance → Panel Position → Right** |
| The screen says the codespace has stopped | It stops after 30 minutes without activity. Click **Restart codespace**; your files are still there |
| Pasting into the Terminal doesn't work | Use **Ctrl+Shift+V** (**Cmd+V** on a Mac) and click **Allow** if the browser asks |

### When you finish

Your work is kept in your codespace. To save your free hours (60 a month), stop it when you're done: go to **https://github.com/codespaces**, click **⋯** next to your codespace and choose **Stop codespace**. Next time, open it again from that page, or click the button in Step 1 and choose **Resume this codespace**.

## Modules

| Module | Instructions | Practice data (in the codespace: `/home/manager/course_data/...`) |
|---|---|---|
| 1. Unix crash course | `exercises/1_unix/` | `course_data/unix/` |
| 2. File formats and QC | `exercises/2_file_formats_and_qc/` | `course_data/data_formats/` |
| 3. Read alignment | `exercises/3_read_alignment/` | `course_data/read_alignment/` |

More modules may be added later. The background lectures for these topics are on the [Genome Sequence Analysis Course website](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/).

## For instructors

- **Repository layout.** `course_data/` holds only the practice data students work on; it is copied to `/home/manager/course_data` in the codespace, where the user is `manager`. `original_materials/` holds everything else from the original courses (notebooks, answers, PDFs, licences) and is hidden from students. `exercises/` holds the student pages, which open as read-only Markdown previews on the left, with the Terminal on the right.
- **Exercise pages** in `exercises/` are generated from the original notebooks by `tools/build_exercises.py`. Every change from the originals is listed in that script. After editing it, run `python3 tools/build_exercises.py`. `exercises/START_HERE.md` is written by hand.
- **Answers** are not linked from the student pages. They are in `original_materials/`, e.g. `unix/practical/Notebooks/Answers.ipynb` and `advanced_bash/exercise_scripts/`, `data_formats/practical/Notebooks/*-answers.ipynb`, and `read_alignment/practical/Notebooks/solutions.ipynb`. Some Unix answers (file counts) may differ slightly because the folders were reorganised.
- **Environment.** `.devcontainer/image/` defines the image (Bioconda tools plus a browser-based desktop for IGV). `.github/workflows/build-and-test.yml` builds it, runs `tests/test_exercises.sh` inside it and publishes it to `ghcr.io/akoiwang/ngs-md877717`. `.devcontainer/devcontainer.json` is what students get.
- **Not included:** the Kraken contamination section of the data formats module (it needs a 4 GB database).

## Credits and licence

The material in `course_data/` and `original_materials/` comes from the Wellcome Connecting Science / Wellcome Sanger Institute NGS course materials. The original repositories are:

- Introduction to Linux: https://github.com/WTAC-NGS/unix (© 2020 Jacqueline A. Keane)
- File formats and QC: https://github.com/WTAC-NGS/data_formats (© 2016–2020 Genome Research Ltd.)
- Read alignment: https://github.com/WTAC-NGS/read_alignment (© 2020 Thomas Keane, Vivek Iyer, Jacqueline A. Keane)

These materials are licensed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Each module's original `LICENSE` file is kept in `original_materials/<module>/`.

### Changes from the originals

- Copied from the original repositories at these commits:
  `unix` `fedeac6`, `data_formats` `f875687`, `read_alignment` `21456e2`.
- Git history, the `lecture/` slide folders and macOS `.DS_Store` files were removed to keep the repository small. The slides are still available in the original repositories.
- The practice data was separated from the rest of the material: data moved to `course_data/`, everything else to `original_materials/`. For the Unix module, the exercise folders were moved up from `unix/practical/Notebooks/` to `unix/`, the example scripts were moved up from `advanced_bash/scripts/` to `advanced_bash/` and made executable, the answer scripts were left in `original_materials/`, and `basic/directory_structure.png` was redrawn to show the new layout.
- In `data_formats/data/`, the `lane1/` and `60A_Sc_DBVPG6044/` folders were removed. They held uncompressed FASTQ files that the exercises do not use.
- The exercise notebooks were converted to read-only pages in `exercises/`, adapted for GitHub Codespaces. Paths were made consistent with `/home/manager/course_data`, typos were fixed (`Stypi.gff`, `bash_scripts/exercise_3.gff`), `gedit` was replaced by the built-in editor, instructions for viewing HTML reports and running IGV in the browser were added, and the Picard `FastqToSam` command was changed to the current option syntax. The full list is in `tools/build_exercises.py`.
