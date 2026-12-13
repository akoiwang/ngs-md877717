# ngs-md877717: NGS course practicals

This repository holds the **data**, the **exercise instructions** and a ready-to-use **computing environment** for the practical sessions of our NGS / genome sequence analysis course.

## For students

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/akoiwang/ngs-md877717?quickstart=1)

1. Sign in to GitHub. A free account is enough.
2. Click the **Open in GitHub Codespaces** button above, then **Create codespace**. The first start takes a few minutes.
3. The instructions open on the left and a Terminal on the right. Type the commands into the Terminal.

Nothing needs to be installed on your computer. You only need a web browser (Chrome, Edge or Firefox).

## Modules

| Module | Instructions | Data |
|---|---|---|
| 1. Unix crash course | `exercises/1_unix/` | `course_data/unix/` |
| 2. File formats and QC | `exercises/2_file_formats_and_qc/` | `course_data/data_formats/` |
| 3. Read alignment | `exercises/3_read_alignment/` | `course_data/read_alignment/` |

More modules may be added later. The background lectures for these topics are on the [Genome Sequence Analysis Course website](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/).

## For instructors

- **Codespace layout.** The codespace runs as user `manager`, with the data copied to `/home/manager/course_data`, so the paths in the original course material are real paths. The exercise pages open as read-only Markdown previews on the left, with the Terminal on the right.
- **Exercise pages** in `exercises/` are generated from the original notebooks by `tools/build_exercises.py`. Every change from the originals is listed in that script. After editing it, run `python3 tools/build_exercises.py`. `exercises/START_HERE.md` is written by hand.
- **Answers** are not linked from the student pages. They are in the original notebooks, e.g. `course_data/data_formats/practical/Notebooks/*-answers.ipynb` and `course_data/read_alignment/practical/Notebooks/solutions.ipynb`.
- **Environment.** `.devcontainer/image/` defines the image (Bioconda tools plus a browser-based desktop for IGV). `.github/workflows/build-and-test.yml` builds it, runs `tests/test_exercises.sh` inside it and publishes it to `ghcr.io/akoiwang/ngs-md877717`. `.devcontainer/devcontainer.json` is what students get.
- **Not included:** the Kraken contamination section of the data formats module (it needs a 4 GB database).

## Credits and licence

The course data in `course_data/` comes from the Wellcome Connecting Science / Wellcome Sanger Institute NGS course materials. The original repositories are:

- Introduction to Linux: https://github.com/WTAC-NGS/unix (© 2020 Jacqueline A. Keane)
- File formats and QC: https://github.com/WTAC-NGS/data_formats (© 2016–2020 Genome Research Ltd.)
- Read alignment: https://github.com/WTAC-NGS/read_alignment (© 2020 Thomas Keane, Vivek Iyer, Jacqueline A. Keane)

These materials are licensed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Each module keeps its original `LICENSE` file.

### Changes from the originals

- Copied from the original repositories at these commits:
  `unix` `fedeac6`, `data_formats` `f875687`, `read_alignment` `21456e2`.
- Git history, the `lecture/` slide folders and macOS `.DS_Store` files were removed to keep the repository small. The slides are still available in the original repositories.
- In `data_formats/data/`, the `lane1/` and `60A_Sc_DBVPG6044/` folders were removed. They held uncompressed FASTQ files that the exercises do not use.
- The exercise notebooks were converted to read-only pages in `exercises/`, adapted for GitHub Codespaces. Paths were made consistent with `/home/manager/course_data`, typos were fixed (`Stypi.gff`, `bash_scripts/exercise_3.gff`), `gedit` was replaced by the built-in editor, instructions for viewing HTML reports and running IGV in the browser were added, and the Picard `FastqToSam` command was changed to the current option syntax. The full list is in `tools/build_exercises.py`.
