> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Variant Calling

## Introduction
Variant calling is the process of identifying differences between the reference genome and the samples that have been sequenced. These differences can be single nucleotide polymorphisms (SNPs), multi-nucleotide polymorphisms (MNPs) or small insertions and deletions (indels) and examples of each of these are shown below.

![SNPs and small insertions and deletions](images/snps-and-indels.png "SNPs and small insertions and deletions")

## Learning outcomes
On completion of the tutorial, you can expect to be able to:

* Perform variant calling (SNPs and indels) using standard tools
* Assess the quality/confidence of a variant call
* Filter variant calls to remove low quality/confidence calls
* Perform variant calling across multiple samples
* Visualise variants using standard tools
* Annotate variants with consequence calls 

## Tutorial sections
This tutorial comprises the following sections:   
 1. [Performing variant calling](01_variant-calling.md)
 2. [Filtering variants](02_filtering.md)
 3. [Multi-sample variant calling](03_multi-sample-calling.md)
 4. [Visualising variants](04_visualisation.md) 
 
There is also an additional (optional) section: 
 5. [Variant annotation](05_annotation.md)    

## Authors
This tutorial was written by [Jacqui Keane](https://github.com/jacquikeane) based on material from [Thomas Keane](https://github.com/tk2) and [Petr Danecek](https://github.com/pd3).

## Running the commands from this tutorial
You can follow this tutorial by typing all the commands you see into a terminal window. This is similar to the "Command Prompt" window on MS Windows systems, which allows the user to type DOS commands to manage files.

To get started, type the command below into the Terminal on the right:

```bash
cd ~/course_data/variant_calling/data
```

Now you can follow the instructions in the tutorial from here.

## Let’s get started!
This tutorial assumes that you have samtools, bcftools and IGV installed on your computer. These are already installed in your codespace. To check that these are installed, you can run the following commands:

```bash
samtools --help
```

```bash
bcftools --help
```

```bash
igv &
```

This should return the help message for samtools and bcftools. The final command should launch the genome viewer IGV.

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

 You can close the IGV software, we will use it later in this tutorial to visualise variants.

To get started with the tutorial, go to to the first section: [Performing variant calling](01_variant-calling.md)

---

[Contents](00_introduction.md) · [Next ➡](01_variant-calling.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
