# ngs-md877717: NGS course practicals

This repository holds the **data**, the **exercise instructions** and a ready-to-use **computing environment** for the practical sessions of our NGS / genome sequence analysis course.

## For students

**Which one are you?**

- **(A) [This is my first time running these exercises → click here](#a-first-time-create-your-codespace)**
- **(B) [I have already created a codespace for MD877717 → click here](#b-already-have-a-codespace-open-it-and-update-it)**

You don't need to install anything. You need:
- a computer with a web browser (Chrome, Edge or Firefox work best)
- a **GitHub account**. A free account is fine; [sign up here](https://github.com/signup) before class if you don't have one.

### A. First time: create your codespace

#### Step A1: Click the button

Sign in to GitHub, then click this button:

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/akoiwang/ngs-md877717?quickstart=1)

<img src="docs/images/step1-open.svg" alt="The Open in GitHub Codespaces button on this page" width="700">

#### Step A2: Create your codespace

A page called **Create a new codespace** opens. Leave the settings as they are and click the green **Create new codespace** button.

<img src="docs/images/step2-create.svg" alt="The Create new codespace page with the green button highlighted" width="700">

#### Step A3: Wait 2–5 minutes

A dark screen appears, first saying *Setting up your codespace*, and then the editor opens. In the background, a Terminal copies the course data for you. **Don't close the browser tab.** You're ready when the Terminal shows:

```
Setup finished. Course data is in /home/manager/course_data
```

<img src="docs/images/step3-wait.svg" alt="The codespace setup screen with the Setup finished message" width="700">

Now go to [Find your way around](#find-your-way-around).

### B. Already have a codespace: open it and update it

Use the codespace you created before. **Don't create a new one.** Your own files are kept, and the update below adds the new exercise pages and data. All of B takes about **1–2 minutes**.

#### Step B1: Open your codespace (about 30 seconds – 1 minute)

Go to **https://github.com/codespaces** and click the codespace whose repository is **akoiwang/ngs-md877717**. (Or click the button in Step A1 and choose **Resume this codespace**.)

<img src="docs/images/stepB1-open-existing.svg" alt="The Your codespaces page with the ngs-md877717 codespace highlighted" width="700">

#### Step B2: Update it (usually under 1 minute)

Click inside the **Terminal** on the right, type (or paste) this command and press **Enter**:

```bash
cd /workspaces/ngs-md877717 && git pull && bash .devcontainer/setup.sh && cd ~
```

<img src="docs/images/stepB2-update.svg" alt="The Terminal after running the update command, ending with Setup finished" width="700">

- `git pull` downloads the new exercise pages. It takes a few seconds. If there is nothing new, it says `Already up to date.`
- `setup.sh` copies the data for any new module into `~/course_data` (up to about a minute for a large module). Data you already have is not touched.
- You're done when you see `Setup finished` and the prompt `manager ➜ ~ $` again.

**A pop-up may ask you to rebuild the container.** Click **Rebuild**. It takes 2–5 minutes, like the first setup.

| Rebuilding… | Folder |
|---|---|
| **wipes and replaces with a clean copy** | `~/course_data` (`/home/manager/course_data`): the course data, and any files you made in it |
| **leaves untouched** | `/workspaces/ngs-md877717`: anything you saved here is kept |

If you made files in `~/course_data` that you want to keep, copy them to `/workspaces/ngs-md877717` before you click Rebuild.

If `git pull` says *Your local changes … would be overwritten*, you edited an exercise page. Run `cd /workspaces/ngs-md877717 && git checkout -- . && cd ~` and then the update command again. This resets only the exercise pages, not your files in `~/course_data`.

If the new module still doesn't appear on the *Welcome* page, close that tab and reopen `exercises/START_HERE.md` from the file explorer (C below).

### Find your way around

When setup is finished, your screen looks like this:

<img src="docs/images/step4-layout.svg" alt="Codespace layout: instructions on the left, Terminal on the right" width="700">

- **A: Instructions (left).** The *Welcome to the NGS course* page opens on its own. Click a module name to open it:
  - **1. Unix crash course**
  - **2. File formats and QC**
  - **3. Read alignment**
  - **4. Variant calling**
- **B: Terminal (right).** Type every command here and press **Enter**.
- **C: File explorer.** If you close the instructions, click this icon and open the `exercises` folder. Each module is a folder, and each page in it starts with a number (`00_introduction` first).
- **D: Ports.** Some exercises use IGV or an HTML report. The exercise page tells you when to use this tab.

> ⚠️ **The instruction pages are not notebooks.** Unlike Colab, nothing on them can be run. Read the instructions and type each command into the Terminal yourself.

### Start the module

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

Your work is kept in your codespace. To save your free hours (60 a month), stop it when you're done: go to **https://github.com/codespaces**, click **⋯** next to your codespace and choose **Stop codespace**. Next time, follow [B](#b-already-have-a-codespace-open-it-and-update-it).

## Modules

| Module | Instructions | Practice data (in the codespace: `/home/manager/course_data/...`) |
|---|---|---|
| 1. Unix crash course | `exercises/1_unix/` | `course_data/unix/` |
| 2. File formats and QC | `exercises/2_file_formats_and_qc/` | `course_data/data_formats/` |
| 3. Read alignment | `exercises/3_read_alignment/` | `course_data/read_alignment/` |
| 4. Variant calling | `exercises/4_variant_calling/` | `course_data/variant_calling/` |

More modules may be added later. The background lectures for these topics are on the [Genome Sequence Analysis Course website](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/).

## For instructors

- **Repository layout.** `course_data/` holds only the practice data students work on; it is copied to `/home/manager/course_data` in the codespace, where the user is `manager`. `exercises/` holds the student pages (with their images), which open as read-only Markdown previews on the left, with the Terminal on the right.
- **Exercise pages** are generated from the original notebooks by `tools/build_exercises.py`. Every change from the originals is listed in that script. The notebooks and answers are **not** in this repository: keep them locally in `../ngs-md877717-instructor/original_materials/` (or set `NGS_ORIGINALS`), then run `python3 tools/build_exercises.py`. `exercises/START_HERE.md` is written by hand.
- **Answers** are deliberately not in this repository. The original notebooks with answers are also available from the WTAC-NGS repositories linked below.
- **Updates.** `.devcontainer/setup.sh` copies only module folders that are missing from `~/course_data`. `.devcontainer/update.sh` runs on every start (`postStartCommand`): `git pull --ff-only`, then `setup.sh`. New data and pages therefore reach existing codespaces. New **tools** in the image do not: a codespace keeps the image it was created with until it is rebuilt or recreated.
- **Environment.** `.devcontainer/image/` defines the image (Bioconda tools plus a browser-based desktop for IGV). `.github/workflows/build-and-test.yml` builds it, runs `tests/test_exercises.sh` inside it and publishes it to `ghcr.io/akoiwang/ngs-md877717`. `.devcontainer/devcontainer.json` is what students get.
- **Not included:** the Kraken contamination section of the data formats module (it needs a 4 GB database).

## Credits and licence

The material in `course_data/` and `exercises/` comes from the Wellcome Connecting Science / Wellcome Sanger Institute NGS course materials. The original repositories are:

- Introduction to Linux: https://github.com/WTAC-NGS/unix (© 2020 Jacqueline A. Keane)
- File formats and QC: https://github.com/WTAC-NGS/data_formats (© 2016–2020 Genome Research Ltd.)
- Read alignment: https://github.com/WTAC-NGS/read_alignment (© 2020 Thomas Keane, Vivek Iyer, Jacqueline A. Keane)
- Variant calling: https://github.com/WTAC-NGS/variant_calling (Jacqui Keane, Thomas Keane, Petr Danecek; see its AUTHORS file)

These materials are licensed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Each module's original `LICENSE` file is kept in `licenses/`.

### Changes from the originals

- Copied from the original repositories at these commits:
  `unix` `fedeac6`, `data_formats` `f875687`, `read_alignment` `21456e2`, `variant_calling` `ea22c18`.
- Git history, the `lecture/` slide folders and macOS `.DS_Store` files were removed to keep the repository small. The slides are still available in the original repositories.
- Only the practice data (`course_data/`) and the images used by the exercise pages are included. The original notebooks, answers and PDFs are not. For the Unix module, the exercise folders were moved up from `unix/practical/Notebooks/` to `unix/`, the example scripts were moved up from `advanced_bash/scripts/` to `advanced_bash/` and made executable, and `basic/directory_structure.png` was redrawn to show the new layout.
- In `data_formats/data/`, the `lane1/` and `60A_Sc_DBVPG6044/` folders were removed. They held uncompressed FASTQ files that the exercises do not use.
- The exercise notebooks were converted to read-only pages in `exercises/`, adapted for GitHub Codespaces. Paths were made consistent with `/home/manager/course_data`, typos were fixed (`Stypi.gff`, `bash_scripts/exercise_3.gff`), `gedit` was replaced by the built-in editor, instructions for viewing HTML reports and running IGV in the browser were added, and the Picard `FastqToSam` command was changed to the current option syntax. A FastQC section (raw-read QC, questions FQ1–FQ6) was added to the QC assessment page. In the variant calling module, a `samtools index A_J.bam` step was added before loading the BAM into IGV, and a `bcftools view -r chr19:…` hint was changed to `19:…` to match the chromosome names in the data. The full list is in `tools/build_exercises.py`.
