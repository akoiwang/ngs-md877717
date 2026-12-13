> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Basic Unix

## The Commandline

The commandline or 'terminal' is an interface you can use to run programs and analyse your data.  If this is your first time using one it will seem pretty daunting at first but, with just a few commands, you'll start to see how it helps you to get things done much quicker.  You're probably more familiar with software which uses a graphical user interface, also known as a GUI.

## Getting started

Let's check that you're in the right place. Type the command below in the terminal window followed by the `Enter` key:

```bash
pwd
```

It should display something like:

  ``/home/manager/course_data/unix/practical/Notebooks``

Then continue through the course, entering any commands that you encounter (highlighted in a grey box with a keyboard symbol) into your terminal window. Let's start by moving into the directory called `basic`:

```bash
cd basic
```

Before getting started there are some general points to remember that will make your life easier:

* Unix is case sensitive - typing `ls` is not the same as typing `LS`.
* Often when you have problems with Unix, it is due to a spelling mistake.  Check that you have not missed or added a space.  Pay careful attention when typing commands across a couple of lines.

## Files and directories

_Directories_ are the Unix equivalent of folders on a PC or Mac. They are organised in a hierarchy, so directories can have sub-directories and so on. Directories are very useful for organising your work and keeping your account tidy - for example, if you have more than one project, you can organise the files for each project into different directories to keep them separate. You can think of directories as rooms in a house. You can only be in one room (directory) at a time. When you are in a room you can see everything in that room easily. To see things in other rooms, you have to go to the appropriate door and crane your head around. Unix works in a similar manner, moving from directory to directory to access files. The location or directory that you are in is referred to as the current working directory.

For the file called `index.ipynb` under the `unix` directory, the location or full pathname can be expressed as:

```bash
ls /home/manager/course_data/unix/practical/Notebooks/index.ipynb
```

![Directory structure](../../course_data/unix/practical/Notebooks/basic/directory_structure.png)

## pwd - find where you are

The command `pwd` stands for print working directory. A _command_ (also known as a _program_) is something which tells the computer to do something.  Commands are therefore often the first thing that you type into the terminal.

As described above, directories are arranged in a hierarchical structure. To determine where you are in the hierarchy you can use the `pwd` command to display the name of the current working directory. The current working directory may be thought of as the directory you are in, i.e. your current position in the file-system tree.

To find out where you are, type the following:

```bash
pwd
```

Remember that Unix is case sensitive, `PWD` is not the same as `pwd`.

`pwd` will list each of the folders you would need to navigate through to get from the `root` (top level directory) of the file system to your current directory.  This is sometimes refered to as your 'absolute path' to distinguish that it gives a complete route rather than a 'relative path' which tells you how to get from the current working directory to another directory.  More on that shortly.

## ls - list the contents of a directory

The command `ls` stands for list.  The `ls` command can be used to list the contents of a directory.

To list the contents of your current working directory type:

```bash
ls
```

You should see that there are 4 items in this directory.

To list the contents of a directory with extra information about the items type:

```bash
ls -l
```

Instead of printing out a simple list, this should have printed out additional information about each file. Note that there is a space between the command `ls` and the `-l`. There is no space between the dash and the letter l.

`-l` is our first example of an _option_.  Many commands have options which change their behaviour but are not always required. 

What do each of the columns represent? (file permissions, file owner, group owner, size, date)

To list all contents of a directory including hidden files and directories (hidden files and directories are not shown by default and are used to help important data from being deleted) type:

```bash
ls -a -l
```

This is an example of a command which can take multiple options at the same time.

How many hidden files and directories are there?

Try the same command but with the `-h` option:

```bash
ls -alh
```

You'll also notice that we've combined `-a -l -h` into what appears to be a single `-alh` option.  It's almost always ok to do this for options which are made up of a single dash followed by a single letter.

What does the `-h` option do?

To list the contents of the directory called Pfalciparum with extra information type:

```bash
ls -l Pfalciparum/
```

In this case we gave `ls` an _argument_ describing the _relative path_ to the directory `Pfalciparum` from our current working directory. Arguments are very similar to options but they often refer to things which are not prefixed with dashes.

How many files are there in this directory?

## Tab completion

Typing out directory or file names is really boring and you're likely to make typos which will at best make your command fail with a strange error and at worst overwrite some of your carefully crafted analysis.  _Tab completion_ is a trick which normally reduces this risk significantly.

Instead of typing out `ls Pfalciparum/`, try typing `ls P` and then press the `tab` key (instead of `Enter`).  The rest of the folder name should just appear.  If you have two files of directories with simiar names (e.g. `directory_structure.png` and `directory_structure2.png`) then you might need to give your terminal a bit of a hand to work out which one you want.  In this case you would type `ls -l d`, when you press `tab` the terminal would read `ls -l directory_structure`, you could then type `2` followed by another `tab` and it would work out that you meant `directory_structure2.png`

## File permissions

Every file and directory have a set of permissions which restrict what can be done with a file or directory.

* Read (r): permission to read from a file/directory
* Write (w): permission to modify a file/directory
* Execute (x): Tells the operating system that the file contains code for the computer to run, as opposed to a file of text which you open in a text editor.

In the terminal window type:

```bash
ls -l
```

This shows the permissions associate with each file and directory. The first set of permissions (characters 2,3,4) refer to what the owner of the file can do, the second set of permissions (5,6,7) refers to what members of the Unix group can do and the third set of permissions (8,9,10) refers to what everyone else can do.

## cd - change current working directory

The command `cd` stands for change directory.

The `cd` command will move you from the current working directory to another directory, in other words allow you to move up or down in the directory hierarchy. 

To move into the `Styphi` directory type the following.  Note, you'll remember this more easily if you type this rather than copying and pasting.  Also remember that you can use tab completion to save typing all of it.

```bash
cd Styphi/
```

Now use the `pwd` command to check your location in the directory hierarchy and the `ls` command to list the contents of this directory.     

```bash
pwd   
```

```bash
ls
```

You should see that there are 3 files called:
`Styphi.fa`, `Styphi.gff`, `Styphi.noseq.gff`

## Tips

There are some short cuts for referring to directories:

* . Current directory (one full stop)
* .. Directory above in the hierarchy (two full stops)
* ~ Home directory (tilde)
* / Root of the file system (like C:\ in Windows)

Try the following commands, what do they do?

```bash
ls .
```

```bash
ls ..
```

```bash
ls ~
```

As you may remember, `ls` will only _list_ what is in the directories. To move to the directory, you need to use `cd`. Try moving between directories a few times. Can you get into the `Pfalciparum/` and then back into `Styphi/`? It might be useful to look at Figure 1 when attempting this task.

When you are finished moving between directories and have moved to the Styphi directory type the command below.

```bash
pwd
```

It should return the result below, if not then you are not in the Styphi directory. 

  ``/home/manager/course_data/unix/practical/Notebooks/basic/Styphi``

## cp - copy a file

The command `cp` stands for copy.

The `cp` command will copy a file from one location to another and you will end up with two copies of the file.

To copy the file `Styphi.gff` to a new file called `StyphiCT18.gff` type:

```bash
cp Styphi.gff StyphiCT18.gff
```

Use `ls` to check the contents of the current directory for the copied file:

```bash
ls
```

## mv - move a file

The `mv` command stand for move.

The `mv` command will move a file from one location to another. This moves the file rather than copies it, therefore you end up with only one file rather than two. When using the command, the path or pathname is used to tell Unix where to find the file. You refer to files in other directories by using the list of hierarchical names separated by slashes. For example, the file called `StyphiCT18.gff` in the directory `Styphi` has the path `Styphi/StyphiCT18`. If no path is specified, Unix assumes that the file is in the current working directory.

To move the file `StyphiCT18.gff` from the `Styphi` directory to the current directory type:

```bash
cd ..
```

```bash
mv Styphi/StyphiCT18.gff .
```

Use the `ls` command to check the contents of the `Styphi` directory and the current directory to see that `StyphiCT18.gff` has been moved.

```bash
ls Styphi
```

```bash
ls
```

## rm - delete a file

The command `rm` stands for remove.

The `rm` command will delete a file permanently from your computer so take care!

To remove the copy of the S. typhi file, called `StyphiCT18.gff` type:

```bash
rm StyphiCT18.gff
```

Use the `ls` command to check the contents of the current directory to see that the file `StyphiCT18.gff` has been removed.

```bash
ls
```

Unfortunately there is no "recycle bin" on the command line to recover the file from, so you have to be careful!

## find - find a file

The `find` command can be used to find files matching a given pattern. It can be used to recursively search the directory tree for a specified name, seeking files and directories that match the given name.

To find all files in the current directory and all its subdirectories that end with the suffix gff:

```bash
find . -name *.gff
```

How many gff files did you find?

To find all the subdirectories contained in the current directory type:

```bash
find . -type d
```

How many subdirectories did you find?

## Exercises

Many people panic when they are confronted with a Unix prompt! Don’t! All the commands you need to solve these exercises are provided above and don't be afraid to make a mistake. If you get lost ask an instructor. If you are a person skilled at Unix, be patient this is only a short exercise.

To begin, open a terminal window and navigate to the `basic` directory under the the `unix` directory (remember use the Unix command `cd`) and then complete the exercise below.

1. Use the `ls` command to show the contents of the `basic` directory.
2. How many files are there in the `Pfalciparum` directory?
3. What is the largest file in the `Pfalciparum` directory?
4. Move into the `Pfalciparum` directory.
5. How many files are there in the `fasta` directory?
6. Copy the file `Pfalciparum.bed` in the `Pfalciparum` directory into the `annotation` directory.
7. Move all the fasta files in the directory `Pfalciparum` to the `fasta` directory.
8. How many files are there in the `fasta` directory?
9. Use the `find` command to find all gff files in the `unix` directory (`~/course_data/unix`), how many files did you find?
10. Use the `find` command to find all the fasta files in the `unix` directory (`~/course_data/unix`), how many files did you find?

When you have completed these exercises move on to the next part of the tutorial, [looking inside files](02_files.md). 

---

[⬅ Previous](00_introduction.md) · [Contents](00_introduction.md) · [Next ➡](02_files.md)

<sub>Unix crash course. Adapted from the WTAC-NGS `unix` course (https://github.com/WTAC-NGS/unix), CC BY 4.0. See README.md for credits and changes.</sub>
