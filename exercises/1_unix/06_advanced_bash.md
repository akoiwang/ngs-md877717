> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Advanced BASH

This section is additional material and provided for anyone who would like to learn more advanced bash scripting.

Before you start this section change into the `advanced_bash` directory:

```bash
cd ../advanced_bash
```

## Repeating analysis with loops
It is common in Bioinformatics to run the same analysis on many files. Suppose we had a script that ran one type of analysis, and wanted to repeat the same analysis on 100 different files. It would be tedious, and error-prone, to write the same command 100 times. Instead we can use a loop. As an example, we will just run the Unix command `wc` on each file but instead, in reality this would be a script that runs in-depth analysis.  We can run `wc` on each of the files in the directory `loop_files/` with the following command.

```bash
for filename in loop_files/*; do wc $filename; done
```

## Getting options from the terminal and printing a help message
Usually, we would like a script to read in options from the user, such as the name of an input file. This would mean a script can be run like this:

    my_script.sh input_file
    
Inside the script, the parameters provided by the user are given the names `$1`, `$2`, `$3` etc (do not confuse these with column names used by `awk`!). Here is a simple example that expects the user to provide a filename and a number. The script simply prints the filename to the screen, and then the first few lines of the file (the number of lines is determined by the number given by the user).

```bash
cat options_example.sh
```

```bash
./options_example.sh test_file 2
```

The options have been used by the script, but the script itself is not very readable. It is better to use names instead of `$1` and `$2`. Here is an improved version of the script that does exactly the same as the previous script, but is more readable.

```bash
cat options_example.2.sh
```

## Checking options from the user

The previous scripts will have strange behaviour if the input is not as expected by the script. Many things could go wrong. For example:

* The wrong number of options are given by the user
* The input file does not exist.

Try running the script with different options and see what happens.

A convention with scripts is that it should output a help message if it is not run correctly. This shows anyone how the script should be run (including you!) without having to look at the code inside the script.


A basic check for this script would be to verify that two options were supplied, and if not then print a help message. The code looks like this:
 
    if [ $# -ne 2 ]
    then
            echo "usage: options_example.3.sh filename number_of_lines"
            echo
            echo "Prints the filename, and the given first number of lines of the file"
            exit
    fi
    
You can copy this code into the start of any of your scripts, and easily modify it to work for that script. A little explanation:

* A special variable `$#` has been used, which is the number of options that were given by the user.
* The whole block of code has the form "`if [ $# -ne 2 ] then .... fi`".  This only runs the code between the `then` and `fi`, if `$#` (the number of options) is not 2.
* The line `exit` simply makes the script end, so that no more code is run.

```bash
./options_example.3.sh
```

Another check is that the input file really does exist. If it does not exist, then there is no point in trying to run any more code. This can be checked with another `if ... then ... fi` block of code:

    if [ ! -f $filename ]
    
    then
        echo "File '$filename' not found! Cannot continue"
        exit
    fi
    
Putting this all together, the script now looks like this:

```bash
cat options_example.3.sh
```

Two new features have also been introduced in this file:

1. The second line is "`set -eu`". Without this line, if any line
produces an error, the script will carry on regardless to the end of the script.
Using the `-e` option, an error anywhere in the file will result in the script stopping at the line
that produced the error, instead of continuing. In general, it is best that
the script stops at any error.  The `-u` creates an error if you try to use a variable which doesn't exist.
This helps to stop typos doing bad things to your analysis.
2. There are several lines starting with a hash `#`. These lines are "comment lines"
that are not run. They are used to document the code, containing explanations of
what is happening. It is good practice to comment your scripts!

The above script provides a template for writing your own scripts. The general method is:

1. Tell Unix that this is a BASH script, and to stop at the first error.
2. Check if the user ran the script correctly. If not, output a message telling the user how to run the script.
3. Check the input looks OK (in this case, that the input file exists).
4. Process the input.

## Using variables to store output from commands
It can be useful to run a command and put the results into a variable. Recall that we stored the input from the user in sensibly named variables:

    filename=$1

The part after the equals sign could actually be any command that returns some output. For example, running this in Unix

    wc -l filename | awk '{print $1}'
    
returns the number of lines. In case you are wondering why the command includes `| awk '{print $1}'`, check what happens with and without the pipe to `awk`:

```bash
wc -l options_example.3.sh
```

```bash
wc -l options_example.3.sh | awk '{print $1}'
```

With a small change, this can be stored in a variable and then used later.

```bash
filename=options_example.3.sh
line_count=$(wc -l $filename | awk '{print $1}')
echo There are $line_count lines in the file $filename
```

## Exercises
1. Write a script that gets a filename from the user. If the file exists, it prints a nice human-readable message telling the user how many lines are in the file.
2. Use a loop to run the script from Exercise 1 on the files in the directory `loop_files/`.
3. Write a script that takes a GFF filename as input. Make the script produce a summary of various properties of the file. There is an example input file provided called `exercise_3.gff` (in the `advanced_bash` directory). Use your imagination! You could have a look back at the `awk` section of the course for inspiration. Here are some ideas you may wish to try:

  * Does the file exist?
  * How many records (ie lines) are in the file?
  * How many genes are in the file?
  * Is the file badly formatted in any way (eg wrong number of columns, do the coordinates look like numbers)?



---

[⬅ Previous](05_bash_scripts.md) · [Contents](00_introduction.md) · [Next ➡](07_unix_cheat_sheet.md)

<sub>Unix crash course. Adapted from the WTAC-NGS `unix` course (https://github.com/WTAC-NGS/unix), CC BY 4.0. See README.md for credits and changes.</sub>
