> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# NGS Data formats and QC

## Introduction
There are several file formats for storing Next Generation Sequencing (NGS) data. In this tutorial we will look at some of the most common formats for storing NGS reads and variant data. We will cover the following formats:

__FASTQ__ - This format stores unaligned read sequences with base qualities  
__SAM/BAM__ - This format stores unaligned or aligned reads (text and binary formats)  
__CRAM__ - This format is similar to BAM but has better compression than BAM  
__VCF/BCF__ - Flexible variant call format for storing SNPs, indels, structural variations (text and binary formats)  

Following this, we will work through some examples of converting between the different formats.  

Further to understanding the different file formats, it is important to remember that all sequencing platforms have technical limitations that can introduce biases in your sequencing data. Because of this it is very important to check the quality of the data before starting any analysis, whether you are planning to use something you have sequenced yourself or publicly available data. In the latter part of this tutorial we will describe how to perform a QC assessment for your NGS data.

## Learning outcomes
On completion of the tutorial, you can expect to be able to:

* Describe the different NGS data formats available (FASTQ, SAM/BAM, CRAM, VCF/BCF)
* Perform a QC assessment of high throughput sequence data
* Perform conversions between the different data formats

## Tutorial sections
This tutorial comprises the following sections:   
 1. [Data formats](01_formats.md)     
 2. [QC assessment](02_assessment.md)    
 
 If you have time you can also complete:
 
 3. [File conversion](03_conversion.md) 

## Authors
This tutorial was written by [Jacqui Keane](https://github.com/jacquikeane) and [Sara Sjunnebo](https://github.com/ssjunnebo) based on material from [Petr Danecek](https://github.com/pd3) and [Thomas Keane](https://github.com/tk2).

## Running the commands from this tutorial
You can follow this tutorial by typing all the commands you see into a terminal window. This is similar to the "Command Prompt" window on MS Windows systems, which allows the user to type DOS commands to manage files.

To get started, type the command below into the Terminal on the right:

```bash
cd ~/course_data/data_formats/
```

Now you can follow the instructions in the tutorial from here.

## Let’s get started!
This tutorial assumes that you have samtools, bcftools and Picard tools installed on your computer. These are already installed in your codespace. To check that these are installed, you can run the following commands:

```bash
samtools --help
```

```bash
bcftools --help
```

```bash
picard -h
fastqc --version
```

This should return the help message for samtools, bcftools and picard tools respectively, and the FastQC version number.

To get started with the tutorial, go to the first section: [Data formats](01_formats.md)

---

[Contents](00_introduction.md) · [Next ➡](01_formats.md)

<sub>File formats and QC. Adapted from the WTAC-NGS `data_formats` course (https://github.com/WTAC-NGS/data_formats), CC BY 4.0. See README.md for credits and changes.</sub>
