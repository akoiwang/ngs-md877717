> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Calling Variants Across Multiple Samples

In many types of experiments we sequence multiple samples and compare their genetic variation across samples. The single-sample variant calling we have done so far has the disadvantage of not providing information about reference genotypes. Because only variant sites are stored, we are not able to distinguish between records missing due to reference genotypes versus records missing due to lack of coverage.

In this section we will call variants across two mouse samples.

To begin, check that there are two BAM files in the directory. You should see `A_J.bam` and `NZO.bam`, one BAM file per mouse strain.

```bash
ls *.bam
```

Now modify the variant calling command from the previous section to use both BAM files. Write the output to a BCF file called `multi.bcf`. Compared with the single-sample command, three things change:

- `*.bam` instead of `A_J.bam`: `*` matches every file ending in `.bam`, so both samples are called together.
- `-Ob` instead of plain VCF: write compressed BCF (smaller and faster, as explained in the previous section).
- `-o multi.bcf`: the new output file name.

```bash
bcftools mpileup -a AD -f GRCm38_68.19.fa *.bam -Ou | bcftools call -mv -Ob -o multi.bcf
```

Now index the file `multi.bcf`, so that tools can jump straight to a region:

```bash
bcftools index multi.bcf
```

Filter the file `multi.bcf` using the same filters as the previous section and write the output to a BCF file called `multi.filt.bcf`. This is the same `bcftools filter` command as before: sites that fail are kept but labelled `LowQual` in the FILTER column, and sites that pass are labelled `PASS`.

```bash
bcftools filter -s LowQual -i'QUAL>=30 && AD[*:1]>=25' -g8 -G10 multi.bcf -Ob -o multi.filt.bcf
```

Now index the `multi.filt.bcf` file.

```bash
bcftools index multi.filt.bcf
```

To look inside a BCF file, use `bcftools view` (it is binary, so `less` alone shows nonsense):

```bash
bcftools view multi.filt.bcf | less -S
```

Each variant line now has **two** genotype columns at the end, one for each mouse.

## Exercises

**Q1:** What is the ts/tv of the raw calls and of the filtered set? `multi.filt.bcf` still contains every call, so the whole file is the raw set, and `FILTER="PASS"` selects the filtered set:

```bash
bcftools stats multi.filt.bcf | grep TSTV | cut -f5
bcftools stats -i 'FILTER="PASS"' multi.filt.bcf | grep TSTV | cut -f5
```

How do the two numbers compare, and how do they compare with the single-sample results?

**Q2:** What is the ts/tv of the removed sites? Use `-e` to keep only the sites that did **not** pass:

```bash
bcftools stats -e 'FILTER="PASS"' multi.filt.bcf | grep TSTV | cut -f5
```

Does it fit what you found for the single sample?

Now continue to the next section of the tutorial: [Visualising variants](04_visualisation.md)

---

[⬅ Previous](02_filtering.md) · [Contents](00_introduction.md) · [Next ➡](04_visualisation.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
