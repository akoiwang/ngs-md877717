> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Performing Read Alignment

Here we will use the BWA aligner to align a smll set of Illumina sequencing data to the _Mus Musculus_ reference genome. We will align genomic sequence (from Whole-Genome Sequencing) from a mouse embryo which has been mutagenised while the one-cell stage using CRISPR-Cas9 and a gRNA targeting an exon of the Tyr gene. The successful mutation of the gene will delete one or both alleles. A bi-allelic null Tyr mouse will be albino, but otherwise healthy.

First, check you are in the correct directory.

```bash
pwd
```

It should display something like:

  ``/home/manager/course_data/read_alignment``

## Viewing the reference genome

Go to the `ref` directory that contains the fasta files of the reference genomes:

```bash
cd ~/course_data/read_alignment/data/ref
```

List the files in this directory:

```bash
ls
```

Fasta files (.fa) are used to store sequencing information before aligning data. A single chromosome from the mouse genome is contained in the file GRCm38.68.dna.toplevel.chr7.fa.gz

View the file with zless (we use zless instead of less because the file is compressed):

```bash
zless GRCm38.68.dna.toplevel.chr7.fa.gz
```

__Q1: What is the length of chromosome 7 of the mouse genome? (Hint: Look at the fasta header for chromosome 7)__

### Seeing the sequence (A, C, G, T)

The first lines of the file are all `N`. **N means an unknown base.** Every mouse chromosome starts with its centromere, a long stretch of repeats that could not be assembled, so the reference fills it with N.

Press `q` to leave zless. Now explore the file with a few commands. Show only the header line:

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | head -n 1
```

Find the first line that starts with a real base (`-n` prints the line number, `-m 1` stops at the first match):

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | grep -n -m 1 "^[ACGT]"
```

Print that line and the next few. Use the line number you just found:

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | sed -n '50002,50006p'
```

Each line holds 60 bases, so the line number tells you roughly where you are: line 50,002 is about base 3,000,000.

Now jump to the middle of the chromosome, around 87 million bases, near the *Tyr* gene we study today (87,000,000 ÷ 60 ≈ line 1,450,000):

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | sed -n '1450001,1450005p'
```

Count all the bases (everything except the header line and the line breaks), then count only the Ns:

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | grep -v ">" | tr -d '\n' | wc -c
```

```bash
zcat GRCm38.68.dna.toplevel.chr7.fa.gz | grep -v ">" | tr -cd 'N' | wc -c
```

Does the first number match the length in the header? What fraction of chromosome 7 is unknown?

> 💡 Inside `zless`, you can also type `/[ACGT]` and press **Enter** to jump to the first real base.


## Align the data with bwa

First, look at the reads you will align. Go to the `Exercise1/fastq` directory and list the files:

```bash
cd ~/course_data/read_alignment/data/Exercise1/fastq/
```

```bash
ls
```

You should see two files:

```
md5638a_7_87000000_R1.fastq.gz  md5638a_7_87000000_R2.fastq.gz
```

These are paired-end reads from the mouse embryo md5638. `R1` holds read 1 of each pair and `R2` holds read 2. `7_87000000` means the reads come from chromosome 7 around position 87,000,000, where the *Tyr* gene is.

Before aligning, the reference genome needs an index. Go back to the `ref` directory:

```bash
cd ~/course_data/read_alignment/data/ref
```

Similar to a BAM file, to allow fast retrieval of data, an index file is often required. Check whether the genome already has BWA index files:

```bash
ls
```

For now you see only the two `.fa.gz` files: there is no index yet. BWA index files have the same name as the genome plus `.amb`, `.ann`, `.bwt`, `.pac` and `.sa`:

``GRCm38.68.dna.toplevel.chr7.fa.gz.amb ... GRCm38.68.dna.toplevel.chr7.fa.gz.sa``

These are created by BWA: suffixtrees, bwt transform etc etc.
    
To create these index files for the reference, run the indexing with the command:    

```bash
bwa index GRCm38.68.dna.toplevel.chr7.fa.gz 
```

Indexing chromosome 7 takes a few minutes. When the prompt comes back, run `ls` again. You should now see five new files next to `GRCm38.68.dna.toplevel.chr7.fa.gz`, ending in `.amb`, `.ann`, `.bwt`, `.pac` and `.sa`.

Now navigate to the directory containing the fastq files that you will align against the reference:

```bash
cd ../Exercise1/fastq
```

Use the `bwa mem` command to align the fastq files to the mouse reference genome. By default bwa outputs SAM format directly to the standard output (in this case your terminal window), therefore you will have to redirect the result into a SAM file.

The `-R` option adds a **read group** to every read: a label saying which sample (`SM:md5638`) and which sequencing run (`ID:md5638`) the read came from. `\t` means a tab. Picard MarkDuplicates, used below, stops with an error if the reads have no read group.

```bash
bwa mem -R '@RG\tID:md5638\tSM:md5638' ../../ref/GRCm38.68.dna.toplevel.chr7.fa.gz md5638a_7_87000000_R1.fastq.gz md5638a_7_87000000_R2.fastq.gz > md5638.sam
```

This may take a few minutes, please be patient.

## Convert a SAM file to a BAM file

Now use samtools to convert the SAM file `md5638.sam` created in the previous step into a BAM file called `md5638.bam`.

```bash
samtools view -O BAM -o md5638.bam md5638.sam
```

__Q2: How much space is saved by using a BAM file instead of a SAM file?__

## Sort and index the BAM file

The BAM files produced by BWA are sorted by read name (same order as the original fastq files). However, most viewing and variant calling software require the BAM files to be sorted by reference coordinate position and indexed for rapid retrieval. Therefore, use ‘samtools sort’ to produce a new BAM file called `md5638.sorted.bam` that is sorted by position.

The options in the command below mean:

- `-T temp`: while sorting, samtools writes temporary files whose names start with `temp` (`temp.0000.bam`, `temp.0001.bam`, …). It deletes them when it finishes.
- `-O bam`: write the output in BAM format.
- `-o md5638.sorted.bam`: the name of the output file.
- `md5638.bam` (the last item, with no option in front): the input file.

> 📖 **Finding out what options mean.** Every samtools command has a manual page. Type `man samtools-sort` (or `man samtools-index`, `man samtools-view`, …) in the Terminal, use the arrow keys to scroll, and press `q` to quit. For a shorter list of options, type `samtools sort --help`. Most other tools work the same way, e.g. `bwa mem` with nothing after it prints its options.

```bash
samtools sort -T temp -O bam -o md5638.sorted.bam md5638.bam
```

Finally index the sorted BAM file using ‘samtools index’ command. 

__Note:__ indexing a BAM file is also a good way to check that the BAM file has not been truncated (e.g. your disk becomes full when writing the BAM file). At the end of every BAM file, a special end of file (EOF) marker is written. The Samtools index command will first check for this and produce an error message if it is not found.

```bash
samtools index md5638.sorted.bam
```

## Unix pipes to combine the commands together

To produce the sorted BAM file above we had to carry out several separate commands and produce intermediate files. The Unix pipe command allows you to feed the output of one command into the next command.

You can combine all of these commands together using unix pipes, and do all of this data processing together and avoid writing intermediate files. To do this type:

```bash
bwa mem -R '@RG\tID:md5638\tSM:md5638' ../../ref/GRCm38.68.dna.toplevel.chr7.fa.gz md5638a_7_87000000_R1.fastq.gz md5638a_7_87000000_R2.fastq.gz | samtools view -O BAM - | samtools sort -T temp -O bam -o md5638_2.sorted.bam -
```

Now index the BAM file:

```bash
samtools index md5638_2.sorted.bam
```

**Note: When the symbol `-` is used above, Unix will automatically replace `-` with the output produced by the preceeding command (i.e. the command before the `|` symbol).**

## Mark PCR Duplicates

We will use a program called ‘MarkDuplicates’ that is part of Picard tools (http://picard.sourceforge.net) to remove PCR duplicates that may have been introduced during the library construction stage. To find the options for ‘MarkDuplicates’ – type:

```bash
picard MarkDuplicates
```

Now run MarkDuplicates using the ‘I=’ option to specify the input BAM file and the ‘O=’ option to specify the output file (e.g. md5638.markdup.bam). You will also need to specify the duplication metrics output file using ‘M=’ (e.g. md5638.markdup.metrics).

> ⚠️ If MarkDuplicates stops with `NullPointerException … getReadGroup() is null`, your BAM file has no read group (it was aligned without `-R`). Add one, then run MarkDuplicates again.
>
> Add the read group (this writes a new file, `md5638.rg.bam`):
>
> ```bash
> samtools addreplacerg -r '@RG\tID:md5638\tSM:md5638' -o md5638.rg.bam md5638.sorted.bam
> ```
>
> Give the new file the old name, so the commands below still work:
>
> ```bash
> mv md5638.rg.bam md5638.sorted.bam
> ```
>
> Index it again:
>
> ```bash
> samtools index md5638.sorted.bam
> ```

```bash
picard MarkDuplicates I=md5638.sorted.bam O=md5638.markdup.bam M=md5638.metrics.txt
```

__Q3: From looking at the output metrics file - how many reads were marked as duplicates? What
was the percent duplication?__

**Hint:** In `md5638.metrics.txt`, look for the line starting with `LIBRARY` and the line below it: the column names and their values. The table is too wide to read easily, so this command prints one column per line:

```bash
grep -A1 "^LIBRARY" md5638.metrics.txt | awk -F'\t' 'NR==1{split($0,h)} NR==2{for(i=1;i<=NF;i++) print h[i]": "$i}'
```

- Reads marked as duplicates = `UNPAIRED_READ_DUPLICATES` + 2 × `READ_PAIR_DUPLICATES` (each pair is two reads).
- `PERCENT_DUPLICATION` is a fraction: 0.10 means 10%.
- `READ_PAIR_OPTICAL_DUPLICATES` are already counted in `READ_PAIR_DUPLICATES` (duplicates made by the sequencer rather than by PCR). You don't need them here.

To check your count, `samtools flagstat` reports the duplicate reads directly, on the line ending in `duplicates`:

```bash
samtools flagstat md5638.markdup.bam
```

Don't forget to generate an index for the new bam file using samtools.

```bash
samtools index md5638.markdup.bam
```

## Generate QC Stats

Use samtools to collect some statistics and generate QC plots from the alignment in the BAM file from the previous step. Make sure you save the output of the stats command to a file (e.g. `md5638.markdup.stats`).

```bash
samtools stats md5638.markdup.bam > md5638.markdup.stats
```

```bash
plot-bamstats -p md5638_plot/ md5638.markdup.stats
```

## Exercises

Q4–Q8 use the text file `md5638.markdup.stats` (the output of `samtools stats`). The summary numbers are on the lines starting with `SN`. Show only those lines:

```bash
grep ^SN md5638.markdup.stats | cut -f 2-
```

Use them to answer the following questions:

__Q4: What is the total number of reads?__

__Q5: What proportion of the reads were mapped?__

__Q6: How many reads were paired correctly/properly?__

__Q7: How many read pairs mapped to a different chromosome?__

__Q8: What is the insert size mean and standard deviation?__

Open the file `md5638_plot/index.html` to view the QC information and answer the following questions:

> 📊 **Viewing the HTML report in the codespace.** There is no desktop web browser here, so start a small web server for the folder that holds the report:
>
> ```bash
> python3 -m http.server 8000 --directory md5638_plot
> ```
>
> A pop-up offers **Open in Browser**: click it. (Or open the **Ports** tab next to the Terminal and click the globe icon 🌐 beside port 8000.) When you have finished, click in the Terminal and press **Ctrl+C** to stop the web server.



__Q9: How many reads have zero mapping quality?__

__Q10: Which of the first fragments or second fragments are higher base quality on average?__

Congratulations you have succesfully aligned some NGS data to a reference genome! Now continue to the next section of the tutorial: [Alignment visualisation](02_visualisation.md).

---

[⬅ Previous](00_introduction.md) · [Contents](00_introduction.md) · [Next ➡](02_visualisation.md)

<sub>Read alignment. Adapted from the WTAC-NGS `read_alignment` course (https://github.com/WTAC-NGS/read_alignment), CC BY 4.0. See README.md for credits and changes.</sub>
