# ngs-md877717: course data and computing environment

This repository holds the **data files** and the **computing environment** for the practical sessions of our NGS / genome sequence analysis course. The exercises themselves are on the Genome Sequence Analysis Course website:

**https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/**

| Module | Manual and exercises | Data in this repo |
|---|---|---|
| Introduction to Linux | [Module 0](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/course_modules/Introduction-to-linux/module0_manual.html) | `course_data/unix/` |
| File formats and QC | [Module 1](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/course_modules/Module1/module1_manual.html) | `course_data/data_formats/` |
| Read alignment | [Module 2](https://wcscourses.github.io/Genome-Sequence-Analysis-Standardised-Resources/course_modules/Module2/module2_manual.html) | `course_data/read_alignment/` |

More modules may be added later.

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
- A GitHub Codespaces setup is being added so students can run the exercises in a browser without installing anything.
