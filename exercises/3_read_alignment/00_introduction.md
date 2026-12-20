> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Read Alignment

## Introduction
Sequence alignment in NGS is the process of determining the most likely source of the observed DNA sequencing read within the reference genome sequence.

![NGS Read Alignment](images/alignment.png "NGS Read Alignment")

### Why align?
There are typical inferences you can make from an alignment of NGS data against a reference genome:

* Variation from the reference – could have functional consequence.
* Transcript abundance: Instead of a microarray, you could use alignment to genome to quantify expression: more sensitive
* Ab-initio transcript discovery: you can see a pileup from RNA seq data showing evidence for an exon which was previously missed or an exon which is being skipped in a transcript.

![Uses of Read Alignment](images/alignment-uses.png "Uses of Read Alignment")

## Learning outcomes
On completion of the tutorial, you can expect to be able to:

* Perform read alignment using standard tools (BWA-MEM)
* Perform the following task and understand their effect on analysis results
  * Mark Duplicates
* Visualise read alignments using IGV (Integrated Visualisation Tool)

If there is time you will learn how to:

* Merge the results from multiple alignments and understand when it is appropriate to perform a merge

## Tutorial sections
This tutorial comprises the following sections:   
 1. [Performing read alignment](01_alignment.md)   
 2. [Alignment visualisation](02_visualisation.md)   
 
There is also an additional (optional) section: 
 3. [Alignment workflows](03_workflows.md)    

## Authors
This tutorial was written by [Jacqui Keane](https://github.com/jacquikeane) based on material from [Thomas Keane](https://github.com/tk2), [Vivek Iyer](https://github.com/vviyer) and [Victoria Offord](https://github.com/vo1).

## Running the commands from this tutorial
You can follow this tutorial by typing all the commands you see into a terminal window. This is similar to the "Command Prompt" window on MS Windows systems, which allows the user to type DOS commands to manage files.

To get started, type the command below into the Terminal on the right:

```bash
cd /home/manager/course_data/read_alignment
```

Now you can follow the instructions in the tutorial from here.

## Let’s get started!
This tutorial assumes that you have samtools, bwa, Picard tools and IGV installed on your computer. These are already installed in your codespace. To check that these are installed, you can run the following commands:

```bash
samtools --help
```

```bash
bwa
```

```bash
picard -h
```

```bash
igv &
```

This should return the help message for samtools, bwa and Picard tools respectively. The final command should launch the genome viewer IGV.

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

 You can close the IGV software, we will use it later in this tutorial to visualise alignments.

To get started with the tutorial, head to the first section: [Performing read alignment](01_alignment.md)

---

[Contents](00_introduction.md) · [Next ➡](01_alignment.md)

<sub>Read alignment. Adapted from the WTAC-NGS `read_alignment` course (https://github.com/WTAC-NGS/read_alignment), CC BY 4.0. See README.md for credits and changes.</sub>
