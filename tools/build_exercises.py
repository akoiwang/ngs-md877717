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
    ("4_variant_calling", "variant_calling", "Variant calling",
     ["index", "variant-calling", "filtering", "multi-sample-calling",
      "visualisation", "annotation"]),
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


FASTQC_SECTION = (
    "## Raw-read QC with FastQC\n"
    "Everything above can also be checked **before** alignment, straight from the FASTQ files. "
    "[FastQC](https://www.bioinformatics.babraham.ac.uk/projects/fastqc/) is the most widely used tool "
    "for this. It reads a FASTQ file and writes an HTML report with one section (module) per check: "
    "base quality per position, GC content, N content, duplication, overrepresented sequences and "
    "adapter content. Each module gets a ✅ pass, ⚠️ warn or ❌ fail mark.\n\n"
    "We will check the raw reads in `data/13681_1#18_1.fastq.gz` and `data/13681_1#18_2.fastq.gz` "
    "(read 1 and read 2 of one paired-end Illumina run). FastQC only writes into a folder that "
    "already exists, so make one first:\n\n"
    "```bash\n"
    "mkdir -p data/fastqc\n"
    "```\n\n"
    "Then run FastQC on both files:\n\n"
    "```bash\n"
    "fastqc -t 2 -o data/fastqc data/13681_1#18_1.fastq.gz data/13681_1#18_2.fastq.gz\n"
    "```\n\n"
    "`-t 2` uses two CPU cores (one file each) and `-o` sets the output folder. This takes about a "
    "minute. Then list what was made:\n\n"
    "```bash\n"
    "ls data/fastqc\n"
    "```\n\n"
    "There is one `.html` report and one `.zip` file (the same results as text) per FASTQ file. "
    "Open the two HTML reports."
    + html_report_note("data/fastqc")
    + "The page that opens lists the files in the folder: click a `.html` report to open it.\n\n"
    "> ⚠️ **Warn and fail are rules of thumb, not verdicts.** FastQC's thresholds were tuned for "
    "random human whole-genome libraries. Some marks are expected for other data, for example "
    "*Per base sequence content* for RNA-seq or *Sequence duplication* for amplicon data. "
    "Always ask whether a mark makes sense for your experiment.\n\n"
    "### Exercises\n\n"
    "__FQ1: How many reads are in each file, and how long are they? Why must the two numbers be the same?__\n\n"
    "__FQ2: Which quality encoding does FastQC report? (Hint: look at the Basic Statistics table, and remember the Phred slides)__\n\n"
    "__FQ3: Look at *Per base sequence quality*. How does quality change along the read? Is read 1 or read 2 better?__\n\n"
    "__FQ4: Which modules got a warning or a failure?__\n\n"
    "__FQ5: Look at *Overrepresented sequences* in each report. What are they, and are they a problem?__\n\n"
    "__FQ6: Would you trim or remove reads before aligning this data? Why?__\n\n"
)

IGV_NOTE = (
    "\n\n> 🖥️ **IGV in the codespace.** IGV is a desktop program, so here it opens on a **virtual desktop** in another browser tab. After typing the command:\n>\n> 1. Open the **Ports** tab next to the Terminal, find **IGV desktop (6080)** and click the globe icon 🌐.\n> 2. A new tab opens with the word **noVNC** and a **Connect** button in the middle. **Click Connect.**\n> 3. Wait. IGV can take up to a minute to appear.\n>\n> To find your files in IGV's *Open* dialogs, go to `/home/manager/course_data/`.\n>\n> **Getting your Terminal prompt back.** While IGV runs, it prints messages in the Terminal, so the `manager ➜ ~ $` prompt can disappear. Press **Enter** to see the prompt again. If that doesn't work, do one of these:\n>\n> - Close IGV (*File → Exit*), or press **Ctrl+C** in the Terminal (Ctrl, also on a Mac). Both stop IGV.\n> - To keep IGV open, start a second Terminal with the **+** button at the top of the Terminal panel and type your commands there.\n\n"
)

# The command goes before the note (the original code cell is dropped below),
# so students see what to type right after "Start IGV by typing:".
IGV_START = "Start IGV by typing:\n\n```bash\nigv &\n```" + IGV_NOTE

# Added for MD877717: zless shows only Ns at the start of mouse chr7, so give
# commands that show the header, find the first real base and count N.
F = "GRCm38.68.dna.toplevel.chr7.fa.gz"
FASTA_EXPLORE = f"""

### Seeing the sequence (A, C, G, T)

The first lines of the file are all `N`. **N means an unknown base.** Every mouse chromosome starts with its centromere, a long stretch of repeats that could not be assembled, so the reference fills it with N.

Press `q` to leave zless. Now explore the file with a few commands. Show only the header line:

```bash
zcat {F} | head -n 1
```

Find the first line that starts with a real base (`-n` prints the line number, `-m 1` stops at the first match):

```bash
zcat {F} | grep -n -m 1 "^[ACGT]"
```

Print that line and the next few. Use the line number you just found:

```bash
zcat {F} | sed -n '50002,50006p'
```

Each line holds 60 bases, so the line number tells you roughly where you are: line 50,002 is about base 3,000,000.

Now jump to the middle of the chromosome, around 87 million bases, near the *Tyr* gene we study today (87,000,000 ÷ 60 ≈ line 1,450,000):

```bash
zcat {F} | sed -n '1450001,1450005p'
```

Count all the bases (everything except the header line and the line breaks), then count only the Ns:

```bash
zcat {F} | grep -v ">" | tr -d '\\n' | wc -c
```

```bash
zcat {F} | grep -v ">" | tr -cd 'N' | wc -c
```

Does the first number match the length in the header? What fraction of chromosome 7 is unknown?

> 💡 Inside `zless`, you can also type `/[ACGT]` and press **Enter** to jump to the first real base.
"""

# Replacements applied to every page (no error if absent).
GLOBAL = [
    # MD877717: newer IGV has no "Load Genome From Server"; mm10/GRCm38 is no longer the
    # current mouse assembly (GRCm39/mm39 is, since 2020).
    ("Go to ' _Genomes -> Load Genome From Server…_ ' and select \"Mouse mm10\". This is a "
     "synonym for GRCm38, which is the current mouse assembly (reference genome)**",
     "Go to ' _Genomes -> Download Hosted Genome…_ ', type mm10 in the ' _Filter_ ' box, select "
     "\"Mouse mm10\". Leave the two options below the list on \"Use remote sequence\" and "
     "\"Use remote annotations\" (IGV then reads the genome over the internet as you browse, instead "
     "of downloading the whole mouse genome first), and click ' _OK_ '. mm10 is another name for GRCm38, the mouse "
     "reference genome our reads were aligned to. (The newest mouse assembly is GRCm39, also called mm39.)**"
     "\n\n![IGV - the Genomes menu](images/igv-genomes-menu.png \"IGV - the Genomes menu\")\n\n"
     "![IGV - Hosted Genomes window with Mouse mm10 selected](images/igv-hosted-genomes.png \"IGV - Hosted Genomes\")\n"),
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
        # Added for MD877717: raw-read QC with FastQC, before the samtools stats section.
        ("## Generating QC stats", FASTQC_SECTION + "## Generating QC stats"),
    ],
    ("data_formats", "index"): [
        ("This should return the help message for samtools, bcftools and picard tools respectively.",
         "This should return the help message for samtools, bcftools and picard tools respectively, "
         "and the FastQC version number."),
    ],
    ("data_formats", "conversion"): [
        ("picard FastqToSam F1=data/13681_1#18_1.fastq.gz F2=data/13681_1#18_2.fastq.gz "
         "O=data/13681_1#18.sam SM=13681_1#18",
         "picard FastqToSam -F1 data/13681_1#18_1.fastq.gz -F2 data/13681_1#18_2.fastq.gz "
         "-O data/13681_1#18.sam -SM 13681_1#18"),
        # Without --reference, samtools downloads the yeast reference from the EBI server
        # to decode the CRAM file, which can hang for hours when that server is slow.
        ("samtools collate data/yeast.cram data/yeast.collated",
         "samtools collate --reference data/Saccharomyces_cerevisiae.EF4.68.dna.toplevel.fa "
         "data/yeast.cram data/yeast.collated"),
        ("we first use `samtools collate` to produce a collated BAM file.",
         "we first use `samtools collate` to produce a collated BAM file. Reading a CRAM file needs "
         "the reference genome it was compressed against, so we give it with `--reference` "
         "(without it, samtools tries to download the reference from the internet)."),
    ],
    ("read_alignment", "index"): [
        ("The final command should launch the genome viewer IGV.",
         "The final command should launch the genome viewer IGV." + IGV_NOTE),
    ],
    ("read_alignment", "alignment"): [
        # MD877717: "the output" was unclear (stats file and plot folder); name the file.
        ("Now look at the output and answer the following questions:",
         "Q4–Q8 use the text file `md5638.markdup.stats` (the output of `samtools stats`). "
         "The summary numbers are on the lines starting with `SN`. Show only those lines:\n\n"
         "```bash\ngrep ^SN md5638.markdup.stats | cut -f 2-\n```\n\n"
         "Use them to answer the following questions:"),
        # MD877717: Q3 hint (where to look in the wide metrics table, how to count reads).
        ("was the percent duplication?__",
         "was the percent duplication?__\n\n"
         "**Hint:** In `md5638.metrics.txt`, look for the line starting with `LIBRARY` and the "
         "line below it: the column names and their values. The table is too wide to read "
         "easily, so this command prints one column per line:\n\n"
         "```bash\n"
         "grep -A1 \"^LIBRARY\" md5638.metrics.txt | awk -F'\\t' 'NR==1{split($0,h)} "
         "NR==2{for(i=1;i<=NF;i++) print h[i]\": \"$i}'\n"
         "```\n\n"
         "- Reads marked as duplicates = `UNPAIRED_READ_DUPLICATES` + 2 × `READ_PAIR_DUPLICATES` "
         "(each pair is two reads).\n"
         "- `PERCENT_DUPLICATION` is a fraction: 0.10 means 10%.\n"
         "- `READ_PAIR_OPTICAL_DUPLICATES` are already counted in `READ_PAIR_DUPLICATES` "
         "(duplicates made by the sequencer rather than by PCR). You don't need them here.\n\n"
         "To check your count, `samtools flagstat` reports the duplicate reads directly, "
         "on the line ending in `duplicates`:\n\n"
         "```bash\nsamtools flagstat md5638.markdup.bam\n```"),
        # MD877717: Picard 3.3.0 MarkDuplicates crashes (NullPointerException in
        # getReadGroup) on reads without a read group, so add one at alignment
        # (both bwa mem commands) and give a fix for BAMs made without it.
        ("bwa mem ../../ref/", "bwa mem -R '@RG\\tID:md5638\\tSM:md5638' ../../ref/"),
        ("therefore you will have to redirect the result into a SAM file.",
         "therefore you will have to redirect the result into a SAM file.\n\n"
         "The `-R` option adds a **read group** to every read: a label saying which sample "
         "(`SM:md5638`) and which sequencing run (`ID:md5638`) the read came from. "
         "`\\t` means a tab. Picard MarkDuplicates, used below, stops with an error if the "
         "reads have no read group."),
        ("You will also need to specify the duplication metrics output file using ‘M=’ "
         "(e.g. md5638.markdup.metrics).",
         "You will also need to specify the duplication metrics output file using ‘M=’ "
         "(e.g. md5638.markdup.metrics).\n\n"
         "> ⚠️ If MarkDuplicates stops with `NullPointerException … getReadGroup() is null`, "
         "your BAM file has no read group (it was aligned without `-R`). Add one, then run "
         "MarkDuplicates again.\n>\n"
         "> Add the read group (this writes a new file, `md5638.rg.bam`):\n>\n"
         "> ```bash\n"
         "> samtools addreplacerg -r '@RG\\tID:md5638\\tSM:md5638' -o md5638.rg.bam md5638.sorted.bam\n"
         "> ```\n>\n"
         "> Give the new file the old name, so the commands below still work:\n>\n"
         "> ```bash\n"
         "> mv md5638.rg.bam md5638.sorted.bam\n"
         "> ```\n>\n"
         "> Index it again:\n>\n"
         "> ```bash\n"
         "> samtools index md5638.sorted.bam\n"
         "> ```"),
        # MD877717: explain the samtools sort options and point to the manual pages.
        ("to produce a new BAM file called `md5638.sorted.bam` that is sorted by position.",
         "to produce a new BAM file called `md5638.sorted.bam` that is sorted by position.\n\n"
         "The options in the command below mean:\n\n"
         "- `-T temp`: while sorting, samtools writes temporary files whose names start with "
         "`temp` (`temp.0000.bam`, `temp.0001.bam`, …). It deletes them when it finishes.\n"
         "- `-O bam`: write the output in BAM format.\n"
         "- `-o md5638.sorted.bam`: the name of the output file.\n"
         "- `md5638.bam` (the last item, with no option in front): the input file.\n\n"
         "> 📖 **Finding out what options mean.** Every samtools command has a manual page. "
         "Type `man samtools-sort` (or `man samtools-index`, `man samtools-view`, …) in the "
         "Terminal, use the arrow keys to scroll, and press `q` to quit. For a shorter list of "
         "options, type `samtools sort --help`. Most other tools work the same way, e.g. "
         "`bwa mem` with nothing after it prints its options."),
        # MD877717: the original says "you can use this command:" but gives none, and the
        # index check had no command. Add cd + ls with what students should see.
        ("Go to the `~/course_data/read_alignment/data/Exercise1/fastq/` directory - you can use "
         "this command: ",
         "First, look at the reads you will align. Go to the `Exercise1/fastq` directory and list "
         "the files:\n\n```bash\ncd ~/course_data/read_alignment/data/Exercise1/fastq/\n```\n\n"
         "```bash\nls\n```\n\nYou should see two files:\n\n"
         "```\nmd5638a_7_87000000_R1.fastq.gz  md5638a_7_87000000_R2.fastq.gz\n```\n\n"
         "These are paired-end reads from the mouse embryo md5638. `R1` holds read 1 of each pair "
         "and `R2` holds read 2. `7_87000000` means the reads come from chromosome 7 around "
         "position 87,000,000, where the *Tyr* gene is.\n\n"
         "Before aligning, the reference genome needs an index. Go back to the `ref` directory:"
         "\n\n```bash\ncd ~/course_data/read_alignment/data/ref\n```"),
        ("You should check for the presencen of fasta indexes for the genome in the 'ref' "
         "directory:",
         "Check whether the genome already has BWA index files:\n\n```bash\nls\n```\n\n"
         "For now you see only the two `.fa.gz` files: there is no index yet. "
         "BWA index files have the same name as the genome plus `.amb`, `.ann`, `.bwt`, `.pac` "
         "and `.sa`:"),
        ("Now navigate to the directory containing the fastq files that you will align agains "
         "the reference:",
         "Indexing chromosome 7 takes a few minutes. When the prompt comes back, run `ls` again. "
         "You should now see five new files next to `GRCm38.68.dna.toplevel.chr7.fa.gz`, ending "
         "in `.amb`, `.ann`, `.bwt`, `.pac` and `.sa`.\n\n"
         "Now navigate to the directory containing the fastq files that you will align against "
         "the reference:"),
        ("__Q1: What is the length of chromosome 7 of the mouse genome? (Hint: Look at the fasta header for chromosome 7)__",
         "__Q1: What is the length of chromosome 7 of the mouse genome? (Hint: Look at the fasta header for chromosome 7)__" + FASTA_EXPLORE),
        # MD877717: list the folder first, then point out the mouse file; "raw" removed
        # (it made fasta sound like fastq).
        ("Fasta files (.fa) are used to store raw sequencing information before aligning data. "
         "A single chromosome from the mouse genome",
         "List the files in this directory:\n\n```bash\nls\n```\n\n"
         "Fasta files (.fa) are used to store sequencing information before aligning data. "
         "A single chromosome from the mouse genome"),
        ("In your web browser open the file called md5638_plot.html to view the QC information "
         "and anser the following questions:",
         "Open the file `md5638_plot/index.html` to view the QC information and answer the "
         "following questions:" + html_report_note("md5638_plot")),
    ],
    ("read_alignment", "visualisation"): [
        # MD877717: explain the read colours (coloured by insert size) before the exercises.
        ("![IGV](images/igv-final-view.png)",
         "![IGV](images/igv-final-view.png)\n\n"
         "### What the read colours mean\n\n"
         "With *colour alignments by insert size*, IGV compares how far apart the two reads of each "
         "pair are on the reference with what is normal for this library:\n\n"
         "- **Grey**: a normal pair. The two reads are the expected distance apart and face each other.\n"
         "- **Red**: the two reads are **further apart** on the reference than expected (larger "
         "insert size). In the sample they were close together, so something that is in the "
         "reference is missing from the sample between them: usually a **deletion**.\n"
         "- **Blue**: the two reads are **closer** than expected (smaller insert size), for example "
         "because the sample has extra DNA (an insertion) between them.\n"
         "- **Other colours** (green, teal, …): the mates face the wrong way, or the mate is on "
         "another chromosome. This can point to inversions, duplications or translocations.\n"
         "- **White / transparent reads**: mapping quality 0. The read fits equally well in more "
         "than one place, so its position is not reliable.\n"
         "- **Coloured ends of reads**: soft-clipped bases that did not match the reference.\n\n"
         "A few red or blue pairs scattered here and there are normal. Many of them stacked in one "
         "place, all spanning the same stretch, are evidence for a real structural change."),
        ('![IGV - mismatch](images/igv-mismatch.png "IGV - mismatch")', ""),
        # MD877717: example from this exercise's own BAM (screenshot in tools/images/).
        ("by hovering over the coverage track. This will open a yellow box",
         "by clicking on the coverage track (or hovering, depending on your IGV settings). This opens a box"),
        ("In the example shown below, 95 reads mapped, 50 forward and 45 reverse, all of which called A "
         "at position 202,768 on chromosome PccAS_05_v3. This is just an example for illustrative "
         "purposes, please do not try to look at this position in IGV here.",
         "In the example shown below (the small box on the left), 43 reads mapped at position "
         "chr7:87,481,430, 21 forward and 22 reverse, and all of them called C. You can go to this "
         "position and check it yourself."),
        ("Hovering over an individual read will display information about its alignment.\n\n"
         "(images/igv-read-information.png \"IGV - read information\")",
         "Clicking on (or hovering over) an individual read displays information about its "
         "alignment. In the screenshot above, the large box on the right shows one read: its name, "
         "mapping quality (MAPQ 60), CIGAR (`151M`: all 151 bases aligned), whether it is the first "
         "or second read of its pair, where its mate aligned and the insert size (392 bp)."),
        # MD877717: send students to the sequenced region straight after loading the BAM;
        # the sections below then explain what they see and how to move around.
        ("must be in the same directory for IGV to load them properly.",
         "must be in the same directory for IGV to load them properly.\n\n"
         "**Now go straight to the region our reads come from: click in the search box on the "
         "toolbar at the top, type `chr7:87480000-87485000` and click ' _Go_ '.**\n\n"
         "You should now see a coverage track and many reads. This region is around the *Tyr* "
         "gene. Our reads come only from a small part of chromosome 7 around here, so most of the "
         "genome looks empty. The sections below explain what you are looking at and how to "
         "move around in IGV."),
        # Old IGV "Load Genome From Server" screenshots; replaced by tools/images/ ones in GLOBAL.
        ('![IGV - loading the mouse genome](images/load-mouse-ref.png "IGV - loading the mouse genome")', ""),
        ('![IGV - list of available genomes](images/mouse-ref-dialog.png "IGV - list of available genomes")', ""),
        ("Start IGV by typing:", IGV_START),
        (" You can find a copy of this tutorial in your manual.", ""),
    ],
    ("variant_calling", "index"): [
        ("The final command should launch the genome viewer IGV.",
         "The final command should launch the genome viewer IGV." + IGV_NOTE),
    ],
    ("variant_calling", "filtering"): [
        # MD877717: Q5 command structure with <placeholders>.
        ('**Q5:** Use the bcftools norm command to normalize the filtered callset. Note that you will need to provide the `--fasta-ref` option. Check in the output how many indels were realigned.',
         '**Q5:** Use the bcftools norm command to normalize the filtered callset. Note that you will need to provide the `--fasta-ref` option. Check in the output how many indels were realigned.\n\n**Hint:** the command has this structure. Replace each `<…>` with the right file name:\n\n```\nbcftools norm --fasta-ref <reference genome .fa> <filtered VCF from bcftools filter above> -o <new output file name>\n```\n\n- `<reference genome .fa>`: the same reference you used for variant calling.\n- `<filtered VCF …>`: the file made by the `bcftools filter` command above.\n- `<new output file name>`: choose a name, for example `out.flt.norm.vcf`.\n\nWhen it finishes, bcftools prints one summary line in the Terminal: `Lines   total/split/joined/realigned/…`. The numbers after it are in the same order, so the 4th number is the count of realigned indels.'),
        # MD877717: give the Q2-Q4 commands; students interpret the results (plus ts/tv background).
        ('**Q2:** Calculate ts/tv of the set filtered as above by adding -i \'QUAL>=30 && AD[*:1]>=25\' to the bcftools stats  command. (Here the asterisk followed by a colon tells the program to apply the filtering to all samples. At least one sample must pass in order for a site to pass.) After applying the filter, you should observe an increased ts/tv value.\n\n\n**Q3:** Can you do the reverse and find out the ts/tv of the removed sites? Use the `-e` option instead of `-i`. The ts/tv of the removed low-quality sites should be lower.\n\n\n**Q4:** The test data come from an inbred homozygous mouse, therefore any heterozygous genotypes are most likely mapping and alignment artefacts. Can you find out what is the ts/tv of the heterozyous SNPs? Do you expect higher or lower ts/tv? Use the filtering expression `-i \'GT="het"\'` to select sites with heterozygous genotypes.',
         '> **Why ts/tv?** Transitions (A↔G, C↔T) happen more often in real genomes than transversions (all other changes). Real SNPs in mouse or human have a ts/tv of about 2. Random errors hit all 12 possible base changes equally, and only 4 of those 12 are transitions, so errors give a ts/tv of about 0.5. The higher the ts/tv, the cleaner the call set.\n\n**Q2:** Calculate the ts/tv of the filtered set only, using the same filter as in Q1:\n\n```bash\nbcftools stats -i \'QUAL>=30 && AD[*:1]>=25\' out.vcf | grep TSTV | cut -f5\n```\n\n(`AD[*:1]` applies the condition to all samples; at least one sample must pass for a site to pass.) Compare the number with the ts/tv of the raw call set above. Did it go up or down? What does that tell you about the sites the filter kept?\n\n**Q3:** Now do the reverse: `-e` (exclude) keeps only the sites that **fail** the filter.\n\n```bash\nbcftools stats -e \'QUAL>=30 && AD[*:1]>=25\' out.vcf | grep TSTV | cut -f5\n```\n\nHow does this ts/tv compare with Q2 and with the raw set? What kind of sites did the filter remove?\n\n**Q4:** The test data come from an inbred homozygous mouse, so any heterozygous genotype is most likely a mapping or alignment artefact. Select only the heterozygous sites:\n\n```bash\nbcftools stats -i \'GT="het"\' out.vcf | grep TSTV | cut -f5\n```\n\nIs this ts/tv higher or lower than the other sets? How does that fit the idea that these calls are mostly artefacts?'),
        # MD877717: Q1 "Remember" as a bulleted box, plus the shape of the full command.
        ('Remember, the first value of the AD tag is the number of reference reads, the second is the number of alternate reads, therefore you will need to query the second value of the AD tag. The first value can be queried as AD[0] and the second as AD[1] (the allele indexes are zero-based).  In case of FORMAT fields, also the queried sample must be selected as  AD[sample:subfield] . Therefore add to the expression the condition AD[0:1] >= 25 to select the first (and in our case the only one) sample or  AD[*:1] >= 25 to select any sample for which the condition is valid.',
         '> **Remember:**\n>\n> - The AD tag has two values: the **first** is the number of reference reads, the **second** is the number of alternate reads. You need the second one.\n> - The values are counted from zero: the first value is `AD[0]`, the second is `AD[1]`.\n> - AD is a FORMAT field (one value per sample), so you also choose the sample: `AD[sample:value]`.\n> - `AD[0:1] >= 25` means: first sample (the only one here), second value, at least 25.\n> - `AD[*:1] >= 25` means: any sample with at least 25 alternate reads.\n\n**Hint:** start from the last command above and add a third condition with `&&`. The full command has this structure:\n\n```\nbcftools query -f\'<same format as above>\' -i\'QUAL>=30 && type="snp" && <AD condition>\' out.vcf | head\n```'),
    ],
    ("variant_calling", "variant-calling"): [
        # MD877717: spell out every option of the main calling command, and recap VCF vs BCF.
        ("### Exercises\n\nLook at the content of the VCF file produced above",
         "What each part of the command above means:\n\n"
         "| Part | Meaning |\n|---|---|\n"
         "| `bcftools mpileup` | look at all reads at each position and work out how likely each genotype is |\n"
         "| `-a AD` | also write the **AD** tag (allelic depth): how many reads support the reference and the alternate allele |\n"
         "| `-f GRCm38_68.19.fa` | the reference genome (fasta) the reads were aligned to |\n"
         "| `A_J.bam` | the input alignments |\n"
         "| `-Ou` | output type `u` = uncompressed BCF, the fastest format to pass through a pipe |\n"
         "| `\\|` | pipe: send that output straight into the next command |\n"
         "| `bcftools call` | decide, from those likelihoods, which positions are variants and what the genotype is |\n"
         "| `-m` | use the multiallelic caller (the standard calling model) |\n"
         "| `-v` | write variant sites only, not every position |\n"
         "| `-o out.vcf` | the output file |\n\n"
         "Other output types you will meet with `-O`: `v` = plain-text VCF, `z` = compressed VCF (`.vcf.gz`), "
         "`b` = compressed BCF (`.bcf`). To see all options, type `bcftools mpileup` with nothing after it, "
         "or `bcftools call -h`." "\n\n"
         "The result of variant calling is a **VCF file** (Variant Call Format): a header of lines "
         "starting with `#`, then one line per variant. Here we write plain-text VCF so you can read "
         "it with `less`. In real projects it is good practice to store calls as **compressed BCF** "
         "(the binary version of VCF), which is smaller and faster, and to index it so tools can jump "
         "to a region. For example:\n\n"
         "Call variants and write compressed BCF (`-Ob`):\n\n"
         "```\nbcftools mpileup -a AD -f GRCm38_68.19.fa A_J.bam -Ou | bcftools call -mv -Ob -o out.bcf\n```\n\n"
         "Index it:\n\n"
         "```\nbcftools index out.bcf\n```\n\n"
         "Read it (BCF is binary, so use `bcftools view` rather than `less` alone):\n\n"
         "```\nbcftools view out.bcf | less -S\n```\n\n"
         "With this data, `out.bcf` is about 108 kB and `out.vcf` about 478 kB. "
         "You will do this in the multi-sample section. For now, keep working with `out.vcf`.\n\n"
         "### Exercises\n\nLook at the content of the VCF file produced above"),
        # MD877717: worked example of one pileup line (a real line from A_J.bam, not the Q1 site), after Q3.
        ("call the alternate allele at position 10001994?",
         "call the alternate allele at position 10001994?\n\n"
         "> 💡 **How to read one line.** Here is a real line from this file:\n>\n"
         "> ```\n> 19   10314027   G   14   ,$..T.,.,.,...^],   ?@@4D5>>>>>>>>\n> ```\n>\n"
         "> | Column | Value | Meaning |\n> |---|---|---|\n"
         "> | 1 | `19` | chromosome 19 |\n"
         "> | 2 | `10314027` | position on the chromosome |\n"
         "> | 3 | `G` | the reference base at this position |\n"
         "> | 4 | `14` | read depth: 14 reads cover this position |\n"
         "> | 5 | `,$..T.,.,.,...^],` | one symbol per read: what each of the 14 reads has here |\n"
         "> | 6 | `?@@4D5>>>>>>>>` | the base quality of each of those 14 bases, in Phred+33 (as in FASTQ): ASCII code − 33, so `?` (63) = Q30 |\n>\n"
         "> In column 5, `.` = same as the reference on a forward read, `,` = same as the reference on a "
         "reverse read, and `T` = this read has a **T** instead of the G (upper case = forward read, "
         "lower case `t` = reverse read). `$` after a symbol means that read ends here; `^` means a read "
         "starts here, and the character right after `^` (here `]`) is its mapping quality, not a base. It uses the same Phred+33 code: `]` is ASCII 93, so MAPQ = 93 − 33 = 60. "
         "So this line has 13 reads that agree with the reference G and 1 forward read with a T, "
         "probably a sequencing error.\n>\n"
         "> `less -S` cuts long lines at the edge of the screen. Press the right arrow key to see "
         "the rest of a line."),
        ("call varants against", "call variants against"),
    ],
    # MD877717: the original left empty boxes for students to fill; give the commands.
    ("variant_calling", "multi-sample-calling"): [
        # MD877717: other callers; germline vs somatic.
        ('Now continue to the next section of the tutorial: [Visualising variants](visualisation.ipynb)',
         '## Other variant callers, and germline vs somatic variants\n\n### Other variant callers\n\n`bcftools` is one of several widely used variant callers. They differ mainly in how they look at the reads:\n\n| Caller | How it works | Good to know |\n|---|---|---|\n| **bcftools mpileup + call** (today) | Looks at the pile of read bases at **each position** (a *pileup*) and works out the most likely genotype. Each candidate indel is tested on its own. | Fast, simple, few settings. Can struggle where several indels sit close together inside a repeat. |\n| **GATK HaplotypeCaller** | Finds "active regions" where reads disagree with the reference, **re-assembles the reads there into candidate haplotypes**, then re-aligns each read to those haplotypes before calling. | Better at indels and messy regions, because it does not trust the aligner\'s original placement. Slower. Part of the GATK "best practices" pipeline, with joint calling of many samples (GVCF). |\n| **FreeBayes** | Also haplotype-based: considers short stretches of sequence, not single positions. | Works for any ploidy (e.g. polyploid plants) and for pooled samples. |\n| **DeepVariant** (Google) | Turns the reads around each candidate site into an image and uses a trained neural network to decide the genotype. | Very accurate in benchmarks; models available for Illumina, PacBio and Nanopore reads. Needs more computing power. |\n| **Clair3**, **Sniffles**, **Manta**, **Delly** | Specialist tools: Clair3 for long reads; Sniffles, Manta and Delly for structural variants (large deletions, inversions, translocations). | Small-variant callers like bcftools are not designed to find large structural variants. |\n\n### Germline vs somatic variants\n\n- **Germline variants** are inherited. They are in every cell of the body, so in a diploid organism each one is present on one copy (heterozygous, about **50%** of reads) or on both copies (homozygous, about **100%** of reads).\n- **Somatic variants** arise during life in some cells only, for example in a tumour. They are not inherited and not in the rest of the body.\n\n**Today we did germline variant calling.** We called the genotypes of two inbred mouse strains (A_J and NZO), and the caller expects allele fractions close to 0%, 50% or 100%.\n\nSomatic variant calling (not covered today) is different:\n\n- **The allele fraction can be anything,** for example 5% or 20%. A tumour sample also contains normal cells, and a mutation may be in only one subclone of the tumour. A germline caller would dismiss many of these as errors.\n- **It needs a matched normal sample** (e.g. blood from the same patient). Variants found in both tumour and normal are germline and are removed; variants found only in the tumour are somatic.\n- **It uses specialised callers,** such as GATK **Mutect2**, **Strelka2** or **VarScan2**, often with a "panel of normals" to remove recurring artefacts, and usually deeper sequencing to detect low-fraction variants.\n- **Example of a full somatic workflow:** GATK\'s [Somatic short variant discovery (SNVs + Indels)](https://gatk.broadinstitute.org/hc/en-us/articles/360035894731-Somatic-short-variant-discovery-SNVs-Indels) shows the steps from tumour and normal BAM files to filtered somatic calls with Mutect2.\n\nNow continue to the next section of the tutorial: [Visualising variants](visualisation.ipynb)'),
        ('To begin, check that there are two BAM files in the directory.',
         'To begin, check that there are two BAM files in the directory. You should see `A_J.bam` and `NZO.bam`, one BAM file per mouse strain.'),
        ('Now modify the variant calling command from the previous section to use both BAM files. Write the output to a BCF file called `multi.bcf`. ',
         'Now modify the variant calling command from the previous section to use both BAM files. Write the output to a BCF file called `multi.bcf`. Compared with the single-sample command, three things change:\n\n- `*.bam` instead of `A_J.bam`: `*` matches every file ending in `.bam`, so both samples are called together.\n- `-Ob` instead of plain VCF: write compressed BCF (smaller and faster, as explained in the previous section).\n- `-o multi.bcf`: the new output file name.\n\n```bash\nbcftools mpileup -a AD -f GRCm38_68.19.fa *.bam -Ou | bcftools call -mv -Ob -o multi.bcf\n```'),
        ('Now index the file `multi.bcf`',
         'Now index the file `multi.bcf`, so that tools can jump straight to a region:\n\n```bash\nbcftools index multi.bcf\n```'),
        ('Filter the file `multi.bcf` using the same filters as the previous section and write the output to a BCF file called `multi.filt.bcf`.',
         "Filter the file `multi.bcf` using the same filters as the previous section and write the output to a BCF file called `multi.filt.bcf`. This is the same `bcftools filter` command as before: sites that fail are kept but labelled `LowQual` in the FILTER column, and sites that pass are labelled `PASS`.\n\n```bash\nbcftools filter -s LowQual -i'QUAL>=30 && AD[*:1]>=25' -g8 -G10 multi.bcf -Ob -o multi.filt.bcf\n```"),
        ('Now index the `multi.filt.bcf` file.',
         'Now index the `multi.filt.bcf` file.\n\n```bash\nbcftools index multi.filt.bcf\n```\n\nTo look inside a BCF file, use `bcftools view` (it is binary, so `less` alone shows nonsense):\n\n```bash\nbcftools view multi.filt.bcf | less -S\n```\n\nEach variant line now has **two** genotype columns at the end, one for each mouse.\n\n### How to read a line\n\nHere are three lines from `multi.filt.bcf`, with the header line that names the columns. (The INFO column is long, so only some of its tags are shown here, and `…` marks the rest. Your numbers may differ slightly with a different bcftools version.)\n\n```\n#CHROM POS       ID  REF  ALT  QUAL     FILTER          INFO                                       FORMAT    A_J                   NZO_HlLtJ\n19     10001994  .   A    G    216.025  PASS            DP=141;…;AC=2;AN=4;DP4=32,38,35,36;MQ=60   GT:PL:AD  1/1:255,189,0:1,68    0/0:0,208,255:69,0\n19     10000105  .   T    G    94.0063  SnpGap          DP=68;…;AC=2;AN=4;DP4=15,20,10,16;MQ=58    GT:PL:AD  1/1:133,78,0:0,26     0/0:0,105,255:35,0\n19     10000125  .   T    G    101.226  LowQual;SnpGap  DP=71;…;AC=1;AN=4;DP4=19,31,4,3;MQ=53      GT:PL:AD  0/1:135,0,61:13,6     0/0:0,111,222:37,0\n```\n\n| Column | Meaning |\n|---|---|\n| `CHROM`, `POS` | chromosome and position of the variant |\n| `ID` | a known variant ID, e.g. from dbSNP; `.` = none |\n| `REF`, `ALT` | the reference base(s) and the alternate base(s) found in the reads |\n| `QUAL` | how confident the caller is that there is a variant here (Phred scale: 30 = 1 in 1,000 chance of being wrong) |\n| `FILTER` | `PASS`, or the name of each filter the site failed. `LowQual` = failed `QUAL>=30 && AD[*:1]>=25`; `SnpGap` = a SNP within 8 bp of an indel (the `-g8` option). These names are defined in the header: `bcftools view -h multi.filt.bcf \\| grep FILTER` |\n| `INFO` | information about the site, from **all** samples together. `DP` = total read depth; `DP4` = reads that are reference-forward, reference-reverse, alternate-forward, alternate-reverse; `MQ` = average mapping quality; `AN` = number of alleles in the called genotypes (2 mice × 2 copies = 4); `AC` = how many of those are the ALT allele |\n| `FORMAT` | the order of the values in each sample column: here `GT:PL:AD` |\n| `A_J`, `NZO_HlLtJ` | one column per sample, values in the `FORMAT` order |\n\nInside each sample column:\n\n- `GT`, the genotype (**the answer**): `0/0` = both copies reference, `0/1` = one reference and one alternate (heterozygous), `1/1` = both copies alternate. `0` stands for the REF allele and `1` for the ALT allele.\n- `AD`, the number of reads that support the REF allele and the ALT allele (**the evidence**).\n- `PL` (optional): the maths behind GT. It gives how *unlikely* each genotype is, for `0/0`, `0/1` and `1/1` in that order, so smaller = more likely. Shortcut: **find the 0**. That genotype is the one called in GT. The second-smallest number shows how sure the call is: `255,220,0` = very sure it is `1/1`; `41,0,24` = only fairly sure it is `0/1`.\n\n**GT and AD are enough to answer every question in this tutorial.**\n\nReading the three lines:\n\n1. **10001994, A → G, PASS.** A_J is `1/1` with 1 reference and 68 alternate reads: this mouse has G on both copies. NZO is `0/0` with 69 reference reads: it has the reference A. `AC=2` of `AN=4`: 2 of the 4 copies carry G. Because both mice were called together, we know NZO really is reference here, rather than just not covered.\n2. **10000105, T → G, SnpGap.** The call itself is strong (QUAL 94, 26 alternate reads in A_J), but it was flagged because it lies within 8 bp of an indel, where alignment errors are common.\n3. **10000125, T → G, LowQual;SnpGap.** It failed two filters: only 6 alternate reads (fewer than 25), and it is next to an indel. A_J is called `0/1` (heterozygous), which is unexpected in an inbred mouse: another sign this is probably not real.'),
        ('**Q1:** What is the ts/tv of the raw calls and of the filtered set?',
         '**Q1:** What is the ts/tv of the raw calls and of the filtered set? Run these two commands one at a time.\n\n**All calls (the raw set):**\n\n```bash\nbcftools stats multi.filt.bcf | grep TSTV | cut -f5\n```\n\nIn plain words: *count the transitions and transversions in every variant in the file, whether it passed the filters or not, and show me the ts/tv ratio.* `multi.filt.bcf` still holds every call (failed ones are only labelled), so this is the raw set.\n\n**Only the calls that passed the filters:**\n\n```bash\nbcftools stats -i \'FILTER="PASS"\' multi.filt.bcf | grep TSTV | cut -f5\n```\n\nIn plain words: *do the same, but include (`-i`) only the variants whose FILTER column says `PASS`.*\n\nIn both commands, the part after `bcftools stats` is the same: `grep TSTV` keeps only the lines about transitions and transversions, and `cut -f5` takes the 5th column of those lines, which is the ts/tv ratio.\n\nHow do the two numbers compare, and how do they compare with the single-sample results?'),
        ('**Q2:** What is the ts/tv of the removed sites?',
         '**Q2:** What is the ts/tv of the removed sites?\n\n```bash\nbcftools stats -e \'FILTER="PASS"\' multi.filt.bcf | grep TSTV | cut -f5\n```\n\nIn plain words: *exclude (`-e`) the variants that passed, and show me the ts/tv of everything that is left*, i.e. only the calls the filters removed.\n\nDoes it fit what you found for the single sample?'),
    ],
    ("variant_calling", "visualisation"): [
        ('Use the IGV navigation bar, go to the region chr19:10072443 and inspect the SNP at position 10072443.',
         "Now let's move to a different region. Use the IGV navigation bar, go to the region chr19:10072443 and inspect the SNP at position 10072443."),
        ("Start IGV by typing:", IGV_START),
        ('Open the mouse reference genome"', "Open the mouse reference genome."),
        # IGV needs a .bai index next to the BAM; the original practical never makes one.
        ("Load the alignment file for the sample A_J (A_J.bam).",
         "IGV needs an index file (`A_J.bam.bai`) next to the BAM file. Make it first by "
         "typing this in the Terminal:\n\n"
         "```bash\nsamtools index A_J.bam\n```\n\n"
         "Then load the alignment file for the sample A_J (A_J.bam)."),
        ("Select the \"A_J.bam\" BAM file that you created in the previous section",
         "Go to `/home/manager/course_data/variant_calling/data`, select the \"A_J.bam\" BAM file"),
        # The BAM and BCF name the chromosome "19", not "chr19".
        ("bcftools view -H -r chr19:10001946 multi.filt.bcf",
         "bcftools view -H -r 19:10001946 multi.filt.bcf"),
        # MD877717: -r needs an index; -f makes it safe to run even if the index already exists.
        ("**Hint** Use `bcftools view -H -r 19:10001946 multi.filt.bcf` to verify",
         "**Hint** First make sure the BCF file has an index (`-r` needs it to jump to a position; "
         "`-f` overwrites an old index, so it is safe to run again):\n\n"
         "```bash\nbcftools index -f multi.filt.bcf\n```\n\n"
         "Then look up the position:\n\n"
         "```bash\nbcftools view -H -r 19:10001946 multi.filt.bcf\n```\n\n"
         "`-H` hides the header, so you see only the variant line (or nothing, if no variant was called there)."),
    ],
    ("variant_calling", "annotation"): [
        # MD877717: Q1 command skeleton and BCSQ fields; how other annotation tools differ.
        ('command to extract the consequence at position 19:10088937.',
         "command to extract the consequence at position 19:10088937.\n\n**Hint:** the command has this structure. Replace each `<…>` with the right value:\n\n```\nbcftools query -f '%BCSQ\\n' -r <chromosome:position> <annotated BCF file>\n```\n\n- `-f '%BCSQ\\n'`: print only the BCSQ tag that `bcftools csq` added, then a new line.\n- `-r`: the region to look at (this is why the file needs an index).\n- `<annotated BCF file>`: the file made by `bcftools csq` above.\n\nThe BCSQ value is a list of fields separated by `|`, in this order:\n\n```\nconsequence | gene | transcript | biotype | strand | amino acid change | DNA change\n```\n\nUse these fields to answer Q2 and Q3."),
        ('Congratulations you have reached the end of the variant calling tutorial.',
         '### How other annotation tools differ from bcftools csq\n\nAll annotation tools start the same way: they compare each variant with gene models (where the exons, coding sequences and reading frames are) to predict the consequence, using the same standard names (*missense_variant*, *stop_gained*, *frameshift_variant*, …). They differ in what else they add:\n\n| Tool | What is different |\n|---|---|\n| **bcftools csq** (today) | Light and fast; needs only the reference and a GFF3 gene file. **Haplotype-aware:** it looks at nearby variants on the same copy of the chromosome together. For example, two SNPs in the same codon are translated together, which can give a different amino acid than either SNP alone. It reports consequences only. |\n| **Ensembl VEP** | Annotates each variant against all Ensembl (and optionally RefSeq) transcripts, and can add much more: population frequencies (e.g. gnomAD), known variant IDs (dbSNP), clinical significance (ClinVar), damage predictions (SIFT, PolyPhen), regulatory regions, and plugins such as CADD and SpliceAI. Runs on the web for small files or locally with a downloaded cache. |\n| **SnpEff** | Fast, with ready-made databases for thousands of genomes. Adds an `ANN` field and ranks each effect by impact (**HIGH**, **MODERATE**, **LOW**, **MODIFIER**). Its companion **SnpSift** filters variants and adds annotations from databases such as dbSNP and ClinVar. |\n| **ANNOVAR** | Command-line tool that adds annotations from many databases (gene-based, region-based and filter-based). Free for academic use, with registration. |\n\nMost annotation tools look at **one variant at a time**, so they can report the wrong amino acid change when two variants fall in the same codon. bcftools csq avoids this, but it does not add frequencies or clinical information. In practice, people often use bcftools csq or VEP for the consequence, then add frequency and clinical databases with VEP, SnpSift or ANNOVAR.\n\nCongratulations you have reached the end of the variant calling tutorial.'),
        (" For the answers to the exercises in this tutorial please visit [answers](answers.ipynb).", ""),
    ],
    ("read_alignment", "workflows"): [
        # MD877717: make it clear at the top that this page is optional.
        ("# NGS Workflows\n",
         "# NGS Workflows (optional)\n\n"
         "> ⭐ **This section is optional.** Do it if you finish [Performing read alignment](01_alignment.md) "
         "and [Alignment visualisation](02_visualisation.md) early, or at home. "
         "The variant calling module does not need anything from this page.\n"),
        ("In a web browser open the file called plots.html to view the QC information.",
         "Open the file `plot/index.html` to view the QC information." + html_report_note("plot")),
        ("Start IGV by typing:", IGV_START),
    ],
}

# Whole code cells to replace: {(module, page): {old_cell: new_cell}}
CODE_CELL_FIXES = {
    ("read_alignment", "index"): {"igv": "igv &"},
    ("variant_calling", "index"): {"igv": "igv &"},
    # The igv command is already in IGV_START on these pages, so drop the original cell.
    ("variant_calling", "visualisation"): {"igv": "", "igv &": ""},
    # MD877717: one command per box, with a line saying what each step adds.
    ("variant_calling", "filtering"): {
        "bcftools stats out.vcf | less\nbcftools stats out.vcf | grep TSTV\nbcftools stats out.vcf | grep TSTV | cut -f5":
        "bcftools stats out.vcf | less\n```\n\n"
        "Press `q` to quit. Now keep only the lines about transitions and transversions:\n\n"
        "```bash\nbcftools stats out.vcf | grep TSTV\n```\n\n"
        "Finally, keep only the 5th column, which is the ts/tv ratio:\n\n"
        "```bash\nbcftools stats out.vcf | grep TSTV | cut -f5",
    },
    ("read_alignment", "visualisation"): {"igv": "", "igv &": ""},
    ("read_alignment", "workflows"): {"igv": "", "igv &": ""},
    # Added for MD877717: FastQC is part of the QC section.
    ("data_formats", "index"): {"picard -h": "picard -h\nfastqc --version"},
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
        # Screenshots added for MD877717 live in tools/images/ and win over the originals.
        own = Path(__file__).resolve().parent / "images" / Path(src).name
        shutil.copy2(own if own.exists() else nb_dir / src, OUT / folder / "images" / Path(src).name)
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
                if not src.strip():
                    continue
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
