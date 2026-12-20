> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# QC assessment of NGS data
QC is an important part of any analysis. In this section we are going to look at some of the metrics and graphs that can be used to assess the QC of NGS data. 


## Base quality
[Illumina sequencing](https://en.wikipedia.org/wiki/Illumina_dye_sequencing) technology relies on sequencing by synthesis. One of the most common problems with this is __dephasing__. For each sequencing cycle, there is a possibility that the replication machinery slips and either incorporates more than one nucleotide or perhaps misses to incorporate one at all. The more cycles that are run (i.e. the longer the read length gets), the greater the accumulation of these types of errors gets. This leads to a heterogeneous population in the cluster, and a decreased signal purity, which in turn reduces the precision of the base calling. The figure below shows an example of this.

![Mean Base Quality](images/base_qual.png)

Because of dephasing, it is possible to have high-quality data at the beginning of the read but really low-quality data towards the end of the read. In those cases you can decide to trim off the low-quality reads, for example using a tool called [Trimmomatic](http://www.usadellab.org/cms/?page=trimmomatic).



The figures below shows an example of a good sequencing run (left) and a poor sequencing run (right).

![Base quality](images/base_qual_comparison.png)

## Other base calling errors
There are several different reasons for a base to be called incorrectly, as shown in the figure below. __Phasing noise__ and __signal decay__ is a result of the dephasing issue described above. 
During library preparation, __mixed clusters__ can occur if multiple templates get co-located. These clusters should be removed from the downstream analysis. 
__Boundary effects__ occur due to optical effects when the intensity is uneven across each tile, resulting in higher intensity found toward the center. 
__Cross-talk__ occurs because the emission frequency spectra for each of the four base dyes partly overlap, creating uncertainty. 
Finally, for previous sequencing cycle methods __T fluorophore accumulation__ was an issue, where incomplete removal of the dye coupled to thymine lead to an ambient accumulation the nucleotides, causing a false high Thymine trend.

![Base Calling Errors](images/base_calling_errors.jpg)

_Base-calling for next-generation sequencing platforms_, doi: [10.1093/bib/bbq077](https://academic.oup.com/bib/article/12/5/489/268399)

## Mismatches per cycle
Aligning reads to a high-quality reference genome can provide insight to the quality of a sequencing run by showing you the mismatches to the reference sequence. This can help you detect cycle-specific errors. Mismatches can occur due to two main causes, sequencing errors and differences between your sample and the reference genome, which is important to bear in mind when interpreting mismatch graphs. The figure below shows an example of a good run (left) and a bad one (right). In the graph on the left, the distribution of the number of mismatches is even between the cycles, which is what we would expect from a good run. However, in the graph on the right, two cycles stand out with a lot of mismatches compared to the other cycles.

![Mismatches per cycle](images/mismatch_per_cycle_comparison.png)

## GC content
It is a good idea to compare the GC content of the reads against the expected distribution in a reference sequence. The GC content varies between species, so a shift in GC content like the one seen below could be an indication of sample contamination. In the left graph below, we can see that the GC content of the sample is about the same as for the reference, at ~38%. However, in the right graph, the GC content of the sample is closer to 55%, indicating that there is an issue with this sample. 

![GC Content](images/gc_bias.png)

## GC content by cycle
Looking at the GC content per cycle can help detect if the adapter sequence was trimmed. For a random library, it is expected to be little to no difference between the different bases of a sequence run, so the lines in this plot should be parallel with each other like in the graph on the left below. In the graph on the right, the initial spikes are likely due to adapter sequences that have not been removed. 

![GC content by cycle](images/acgt_per_cycle_comparison.png)

## Fragment size
For paired-end sequencing the size of DNA fragments also matters. In the first of the examples below, the fragment size peaks around 440 bp. In the second however, there is also a peak at around 200 bp. This indicates that there was an issue with the fragment size selection during library prep.

![Fragment size distribution](images/fragment_size_comparison.png)

### Exercises
__Q1: The figure below is from a 100bp paired-end sequencing. Can you spot any problems?__

![Q1 Insert size distribution](images/insert_size_quiz.png)

## Insertions/Deletions per cycle
Sometimes, air bubbles occur in the flow cell, which can manifest as false indels. The spike in the right image provides an example of how this can look.

![Indels per cycle](images/indels_per_cycle_comparison.png)

## Raw-read QC with FastQC
Everything above can also be checked **before** alignment, straight from the FASTQ files. [FastQC](https://www.bioinformatics.babraham.ac.uk/projects/fastqc/) is the most widely used tool for this. It reads a FASTQ file and writes an HTML report with one section (module) per check: base quality per position, GC content, N content, duplication, overrepresented sequences and adapter content. Each module gets a ✅ pass, ⚠️ warn or ❌ fail mark.

We will check the raw reads in `data/13681_1#18_1.fastq.gz` and `data/13681_1#18_2.fastq.gz` (read 1 and read 2 of one paired-end Illumina run). FastQC only writes into a folder that already exists, so make one first:

```bash
mkdir -p data/fastqc
```

Then run FastQC on both files:

```bash
fastqc -t 2 -o data/fastqc data/13681_1#18_1.fastq.gz data/13681_1#18_2.fastq.gz
```

`-t 2` uses two CPU cores (one file each) and `-o` sets the output folder. This takes about a minute. Then list what was made:

```bash
ls data/fastqc
```

There is one `.html` report and one `.zip` file (the same results as text) per FASTQ file. Open the two HTML reports.

> 📊 **Viewing the HTML report in the codespace.** There is no desktop web browser here, so start a small web server for the folder that holds the report:
>
> ```bash
> python3 -m http.server 8000 --directory data/fastqc
> ```
>
> A pop-up offers **Open in Browser**: click it. (Or open the **Ports** tab next to the Terminal and click the globe icon 🌐 beside port 8000.) When you have finished, click in the Terminal and press **Ctrl+C** to stop the web server.

The page that opens lists the files in the folder: click a `.html` report to open it.

> ⚠️ **Warn and fail are rules of thumb, not verdicts.** FastQC's thresholds were tuned for random human whole-genome libraries. Some marks are expected for other data, for example *Per base sequence content* for RNA-seq or *Sequence duplication* for amplicon data. Always ask whether a mark makes sense for your experiment.

### Exercises

__FQ1: How many reads are in each file, and how long are they? Why must the two numbers be the same?__

__FQ2: Which quality encoding does FastQC report? (Hint: look at the Basic Statistics table, and remember the Phred slides)__

__FQ3: Look at *Per base sequence quality*. How does quality change along the read? Is read 1 or read 2 better?__

__FQ4: Which modules got a warning or a failure?__

__FQ5: Look at *Overrepresented sequences* in each report. What are they, and are they a problem?__

__FQ6: Would you trim or remove reads before aligning this data? Why?__

## Generating QC stats
Now let's try this out! We will generate QC stats for two lanes of Illumina paired-end sequencing data from yeast. The reads have already been aligned to the [Saccromyces cerevisiae reference genome](ftp://ftp.ensembl.org/pub/current_fasta/saccharomyces_cerevisiae/dna) to produce the BAM file lane1.sorted.bam.

Now we will use __`samtools stats`__ to generate the stats for the primary alignments. The option __`-f`__ can be used to filter reads with specific tags, while __`-F`__ can be used to _filter out_ reads with specific tags. The following command will include only primary alignments:

```bash
samtools stats -F SECONDARY data/lane1.sorted.bam > data/lane1.sorted.bam.bchk
```

Have a look at the first 47 lines of the statistics file that was generated:

```bash
head -n 47 data/lane1.sorted.bam.bchk
```

This file contains a number of useful stats that we can use to get a better picture of our data, and it can even be plotted with __`plot-bamstats`__, as you will see soon. First let's have a closer look at some of the different stats. Each part of the file starts with a `#` followed by a description of the section and how to extract it from the file. Let's have a look at all the sections in the file:

```bash
grep ^'#' data/lane1.sorted.bam.bchk | grep 'Use'
```

### Summary Numbers (SN)
This initial section contains a summary of the alignment and includes some general statistics. In particular, you can see how many bases mapped, and how much of the genome that was covered.

### Exercises

Now look at the output and try to answer the questions below.

__Q2: What is the total number of reads?__

__Q3: What proportion of the reads were mapped?__

__Q4: How many pairs were mapped to a different chromosome?__

__Q5: What is the insert size mean and standard deviation?__

__Q6: How many reads were paired properly?__

### Generating QC plots
Finally, we will create some QC plots from the output of the stats command using the command __plot-bamstats__ which is included in the samtools package: 

```bash
plot-bamstats -p data/lane1-plots/ data/lane1.sorted.bam.bchk
```

Now open the file `data/lane1-plots/index.html` to view the QC information.

> 📊 **Viewing the HTML report in the codespace.** There is no desktop web browser here, so start a small web server for the folder that holds the report:
>
> ```bash
> python3 -m http.server 8000 --directory data/lane1-plots
> ```
>
> A pop-up offers **Open in Browser**: click it. (Or open the **Ports** tab next to the Terminal and click the globe icon 🌐 beside port 8000.) When you have finished, click in the Terminal and press **Ctrl+C** to stop the web server.



__Q7: How many reads have zero mapping quality?__

__Q8: Which read (forward/reverse) of the first fragments and second fragments are higher base quality on average?__  

Now continue to the next section of the tutorial: [File conversion](03_conversion.md).

---

[⬅ Previous](01_formats.md) · [Contents](00_introduction.md) · [Next ➡](03_conversion.md)

<sub>File formats and QC. Adapted from the WTAC-NGS `data_formats` course (https://github.com/WTAC-NGS/data_formats), CC BY 4.0. See README.md for credits and changes.</sub>
