> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# BASH scripts

So far, we have run single commands in a terminal. However, it is useful to be able to run multiple commands that process some data and produce output. These commands can be put into a file (i.e. a script), and run on input data. This has the advantage of reproducibility, so that the same analysis can be run on many input data sets.


## First script

It is traditional when learning a new language (in this case BASH), to write a script that says "Hello World!". Open a terminal and make a new directory in your home called `scripts`, by typing

```bash
cd
mkdir ~/scripts
```

Next open a text editor, which you will use to write the script. Do not try to use a word processor, such as Word! In the codespace you can use the built-in text editor. This command creates the file `hello.sh` in your `scripts` directory and opens it in the editor:

```bash
code ~/scripts/hello.sh
```

Type this into the text editor:

    echo Hello World!

and save it with **Ctrl+S** (**Cmd+S** on a Mac). The file is `hello.sh` in your new `scripts` directory. This script will print `Hello World!` to the screen when we run it. First, check that the script is saved in the correct place.

```bash
cd scripts 
```

```bash
ls hello.sh
```

Now try to run the script. For now, we need to tell Unix that this is a BASH script and where it is:

```bash
bash hello.sh
```

## Setting up a scripts directory

It would be nice if our scripts could be run from anywhere in the filesystem, without having to tell Unix where the script is, or that it is a BASH script. This is how built-in commands work, like `cd` or `ls`.

To tell Unix that the script is a BASH script, make this the first line of the script:

    #!/usr/bin/env bash
    
and remember to save the script again. This special line at the start of the file tells Unix that the file is a bash script, so that it expects bash commands throughout the file. There is one more change to be made to the file to tell Unix that it is a program to be run (it is "executable"). This is done with the command `chmod`. Type this into the terminal to make the file executable:

```bash
chmod +x hello.sh
```

Now, the script can be run, but we must still tell Unix where the script is in the filesystem. In this case, it is in the current working directory, which is called "`./`".

```bash
./hello.sh
```

We need to change our setup so that Unix can find the script without us having to explicitly say where it is. Whenever a command is typed into Unix, it has a list of directories that it searches through to look for the command. We need to add the new scripts directory to this list using:

```bash
echo $PATH
```

It returns a list of directories, which are all the places Unix will look for a command. First, check what happens if we try to run the script without telling Unix where it is:

    hello.sh
    bash: hello.sh: command not found
    
Unix did not find it! The command to run to add the scripts directory to `$PATH` is:

```bash
export PATH=$PATH:~/scripts/
```

If you want this change to be permanent, ie so that Unix finds your scripts after you restart or logout and login, add that line to the end of a file called `~/.bashrc`. If you are using a Mac, then the file should instead be `~/.bash_profile`. If the file does not already exist, then create it and put that line into it.

Now the script works, no matter where we are in the filesystem. Unix will check the scripts directory and find the file `hello.sh`. You can be *anywhere* in your filesystem, and simply running

    hello.sh
    
will always work. Try it now.

```bash
hello.sh
```

In general, when making a new script, you can now copy and edit an existing script, or make a new one like this:

    cd ~/scripts
    touch my_new_script.sh
    chmod +x my_new_script.sh

and then open `my_new_script.sh` in a text editor.

**Congratulations** you have reached the end of the Unix tutorial! If you would like to learn more advanced bash scripting we have provided some optional material in [Advanced BASH](06_advanced_bash.md).

---

[⬅ Previous](04_awk.md) · [Contents](00_introduction.md) · [Next ➡](06_advanced_bash.md)

<sub>Unix crash course. Adapted from the WTAC-NGS `unix` course (https://github.com/WTAC-NGS/unix), CC BY 4.0. See README.md for credits and changes.</sub>
