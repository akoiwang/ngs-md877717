> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Unix for Bioinformatics

## Introduction

Unix is the standard operating system on most large computer systems in scientific research, in the same way that Microsoft Windows is the dominant operating system on desktop PCs.

Unix and MS Windows both perform the important job of managing the computer's hardware (screen, keyboard, mouse, hard disks, network connections, etc...) on your behalf. They also provide you with tools to manage your files and to run application software. They both offer a graphical user interface (desktop). These desktop interfaces look different between the operating systems, use different names for things (e.g. directory versus folder) and have different images but they mostly offer the same functionality.

Unix is a powerful, secure, robust and stable operating system which allows dozens of people to run programs on the same computer at the same time. This is why it is the preferred operating system for large-scale scientific computing. It runs on all kinds of machines, from mobile phones (Android), desktop PCs... to supercomputers.


### Why Unix?

Increasingly, the output of biological research exists as in silico data, usually in the form of large text files. Unix is particularly suitable for working with such files and has several powerful and flexible commands that can be used to process and analyse this data. One advantage of learning Unix is that many of the commands can be combined in an almost unlimited fashion. So if you can learn just six Unix commands, you will be able to do a lot more than just six things.

Unix contains hundreds of commands, but to conduct your analysis you will probably only need 10 or so to achieve most of what you want to do. In this tutorial we will introduce you to some basic Unix commands followed by some more advanced commands and provide examples of how they can be used in bioinformatics analyses.

## Learning outcomes
This tutorial consists of two sections, **Introduction to UNIX** and **Advanced UNIX for Bioinformatics**. By the end of the first section you can expect to be able to:

* Describe why UNIX is sutable for analysing NGS data
* Know what the UNIX command line is
* Understand the UNIX directory structure and navigate around this structure
* Manipulate (move, copy and delete ) files using the command line 
* Look at and sort the contents of a file
* Find the unique items in a list
* Use the man command to find out more information about UNIX commands

By the end of the second section you can expect to be able to:

* Extract information from large files
* Use regular expressions to search for particular patterns in a file
* Use the AWK programming language to extract and filter information from a file
* Create a bash script to perform several tasks at once

## Sections of the Unix tutorial
**Introduction to UNIX** comprises the following sections: 
  1. [Basic unix](01_basic.md)   
  2. [Files](02_files.md)   

**Advanced UNIX for Bioinformatics** comprises the following sections:
  3. [grep](03_grep.md)   
  4. [awk](04_awk.md)
  5. [Bash scripts](05_bash_scripts.md)
  6. [Advanced bash](06_advanced_bash.md)   

**Note:** We do not expect you to get through all the material in the time allocated and a good target to aim for is the end of section 3 ([grep](03_grep.md)). The remaining sections are optional and are for students who would like to expand their UNIX skills and can be completed outside the course hours.

## Authors
This tutorial was created by [Jacqui Keane](https://github.com/jacquikeane) and [Martin Hunt](https://github.com/martinghunt).

## Running the commands in this tutorial

You can follow this tutorial by typing all the commands you see into a terminal window. This is similar to the "Command Prompt" window on MS Windows systems, which allows the user to type DOS commands to manage files.

To get started, type the command below into the Terminal on the right:

```bash
cd /home/manager/course_data/unix/practical/Notebooks
```

Now you can follow the instructions in the tutorial from here.

## Cheat sheet

We've also included a [cheat sheet](07_unix_cheat_sheet.md) at the end of this tutorial. It probably won't make a lot of sense now, but it might be a useful reminder of this module later in the tutorial.

## Let’s get started!
    
To get started with the tutorial, go to the next section: [Basic unix](01_basic.md)

---

[Contents](00_introduction.md) · [Next ➡](01_basic.md)

<sub>Unix crash course. Adapted from the WTAC-NGS `unix` course (https://github.com/WTAC-NGS/unix), CC BY 4.0. See README.md for credits and changes.</sub>
