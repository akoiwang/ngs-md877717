> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Calling Variants Across Multiple Samples

In many types of experiments we sequence multiple samples and compare their genetic variation across samples. The single-sample variant calling we have done so far has the disadvantage of not providing information about reference genotypes. Because only variant sites are stored, we are not able to distinguish between records missing due to reference genotypes versus records missing due to lack of coverage.

In this section we will call variants across two mouse samples.

To begin, check that there are two BAM files in the directory.

```bash
ls *.bam
```

Now modify the variant calling command from the previous section to use both BAM files. Write the output to a BCF file called `multi.bcf`. 

Now index the file `multi.bcf`

Filter the file `multi.bcf` using the same filters as the previous section and write the output to a BCF file called `multi.filt.bcf`.

Now index the `multi.filt.bcf` file.

## Exercises

**Q1:** What is the ts/tv of the raw calls and of the filtered set?

**Q2:** What is the ts/tv of the removed sites?

Now continue to the next section of the tutorial: [Visualising variants](04_visualisation.md)

---

[⬅ Previous](02_filtering.md) · [Contents](00_introduction.md) · [Next ➡](04_visualisation.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
