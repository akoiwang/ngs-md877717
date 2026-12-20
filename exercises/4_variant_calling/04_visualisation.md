> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Variant visualisation

It is often useful to visually inspect a SNP or indel of interest in order to assess the quality of the variant and interpret the genomic context of the variant. We can use the IGV tool to view some of the variant positions from the VCF file. 

Start IGV by typing:

```bash
igv &
```

> 🖥️ **IGV in the codespace.** IGV is a desktop program, so here it opens on a **virtual desktop** in another browser tab. After typing the command:
>
> 1. Open the **Ports** tab next to the Terminal, find **IGV desktop (6080)** and click the globe icon 🌐.
> 2. A new tab opens with the word **noVNC** and a **Connect** button in the middle. **Click Connect.**
> 3. Wait. IGV can take up to a minute to appear.
>
> To find your files in IGV's *Open* dialogs, go to `/home/manager/course_data/`.
>
> **Getting your Terminal prompt back.** While IGV runs, it prints messages in the Terminal, so the `manager ➜ ~ $` prompt can disappear. Press **Enter** to see the prompt again. If that doesn't work, do one of these:
>
> - Close IGV (*File → Exit*), or press **Ctrl+C** in the Terminal (Ctrl, also on a Mac). Both stop IGV.
> - To keep IGV open, start a second Terminal with the **+** button at the top of the Terminal panel and type your commands there.



## Load the reference genome

Open the mouse reference genome.

**Go to ' _Genomes -> Download Hosted Genome…_ ', type mm10 in the ' _Filter_ ' box, select "Mouse mm10". Leave the two options below the list on "Use remote sequence" and "Use remote annotations" (IGV then reads the genome over the internet as you browse, instead of downloading the whole mouse genome first), and click ' _OK_ '. mm10 is another name for GRCm38, the mouse reference genome our reads were aligned to. (The newest mouse assembly is GRCm39, also called mm39.)**

![IGV - the Genomes menu](images/igv-genomes-menu.png "IGV - the Genomes menu")

![IGV - Hosted Genomes window with Mouse mm10 selected](images/igv-hosted-genomes.png "IGV - Hosted Genomes")
 

## Load the alignment 

IGV needs an index file (`A_J.bam.bai`) next to the BAM file. Make it first by typing this in the Terminal:

```bash
samtools index A_J.bam
```

Then load the alignment file for the sample A_J (A_J.bam).

**Go to ' _File -> Load from File…_ '. Go to `/home/manager/course_data/variant_calling/data`, select the "A_J.bam" BAM file and click ' _Open_ '.**

## Exercises

Use the IGV navigation bar, go to the region chr19:10,001,874-10,002,017 and inspect the SNP at position 10001946.

**Q1:** How many forward aligned reads support the SNP call? 

**Hint** Hover the mouse pointer over the coverage bar at the top (or click, depending on the IGV settings) to get this information.

**Q2:** Was this SNP called by bcftools? 

**Hint** First make sure the BCF file has an index (`-r` needs it to jump to a position; `-f` overwrites an old index, so it is safe to run again):

```bash
bcftools index -f multi.filt.bcf
```

Then look up the position:

```bash
bcftools view -H -r 19:10001946 multi.filt.bcf
```

`-H` hides the header, so you see only the variant line (or nothing, if no variant was called there).

**Q3:** Did this SNP pass the filters?

**Hint** Look for this information in the BCF file

Now let's move to a different region. Use the IGV navigation bar, go to the region chr19:10072443 and inspect the SNP at position 10072443.

**Q4:** Was this SNP called by bcftools?

**Q5:** Did the SNP pass the filters? 

**Q6:** Does this look like a real SNP? Please explain why.

Now continue to the next section of the tutorial: [Variant annotation](05_annotation.md)

---

[⬅ Previous](03_multi-sample-calling.md) · [Contents](00_introduction.md) · [Next ➡](05_annotation.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
