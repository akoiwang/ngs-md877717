> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Performing Variant Calling

When performing variant calling we need the aligned sequences in SAM, BAM or CRAM format and the reference genome that we want to call variants against.

First, check you are in the correct directory. 

```bash
pwd
```

It should display something like:

  ``/home/manager/course_data/variant_calling/data``

## Assessing the input data

 To list the files in the current directory, type

```bash
ls -lh
```

The listing shows aligned data for two mouse strains A/J and NZO (A_J.bam and NZO.bam) and the chromosome 19 of the mouse reference genome (GRCm38_68.19.fa).

Before performing variant calling, it is important to check the quality of the data that you will be working with. We have already seen how to do this in the QC and Data Formats and Read Alignment sessions. The commands would look like:

`samtools stats -r GRCm38_68.19.fa A_J.bam > A_J.stats`

`samtools stats -r GRCm38_68.19.fa NZO.bam > NZO.stats`

`plot-bamstats -r GRCm38_68.19.fa.gc -p A_J.graphs/ A_J.stats`

`plot-bamstats -r GRCm38_68.19.fa.gc -p NZO.graphs/ NZO.stats`

You do not need to run these QC checks on this data and for this we will assume that QC has already been performed and the data is of good quality.

## Generating pileup

The command `samtools mpileup` prints the read bases that align to each position in the reference genome. Type the command:

```bash
samtools mpileup -f GRCm38_68.19.fa A_J.bam | less -S
```

Each line corresponds to a position on the genome. 

The columns are: chromosome, position, reference base, read depth, read bases (dot . and comma , indicate match on the forward and on the reverse strand; ACGTN and acgtn a mismatch on the forward and the reverse strand) and the final column is the base qualities encoded into characters. The caret symbol ^ marks the start of a read (followed by the mapping quality encoded as an ASCII character), the dollar sign $ the end of a read, deleted bases are represented by asterisk *.

This output can be used for a simple consensus calling. One rarely needs this type of output. Instead, for a more sophisticated variant calling method, see the next section.

### Exercises
Look at the output from the `mpileup` command above and answer the following questions.

**Q1:** What is the read depth at position 10001994? (Rather than scrolling to the position, use the substring searching capabilities of less: press /, then type 10001994 followed by enter to find the position.)

**Q2:** What is the reference allele and the alternate allele at position 10001994? 

**Q3:** How many reads call the reference allele at position 10001994 and how many reads call the alternate allele at position 10001994?

> 💡 **How to read one line.** Here is a real line from this file:
>
> ```
> 19   10314027   G   14   ,$..T.,.,.,...^],   ?@@4D5>>>>>>>>
> ```
>
> | Column | Value | Meaning |
> |---|---|---|
> | 1 | `19` | chromosome 19 |
> | 2 | `10314027` | position on the chromosome |
> | 3 | `G` | the reference base at this position |
> | 4 | `14` | read depth: 14 reads cover this position |
> | 5 | `,$..T.,.,.,...^],` | one symbol per read: what each of the 14 reads has here |
> | 6 | `?@@4D5>>>>>>>>` | the base quality of each of those 14 bases, in Phred+33 (as in FASTQ): ASCII code − 33, so `?` (63) = Q30 |
>
> In column 5, `.` = same as the reference on a forward read, `,` = same as the reference on a reverse read, and `T` = this read has a **T** instead of the G (upper case = forward read, lower case `t` = reverse read). `$` after a symbol means that read ends here; `^` means a read starts here, and the character right after `^` (here `]`) is its mapping quality, not a base. It uses the same Phred+33 code: `]` is ASCII 93, so MAPQ = 93 − 33 = 60. So this line has 13 reads that agree with the reference G and 1 forward read with a T, probably a sequencing error.
>
> `less -S` cuts long lines at the edge of the screen. Press the right arrow key to see the rest of a line.

## Generating genotype likelihoods and calling variants

The `bcftools mpileup` command can be used to generate genotype likelihoods. (Beware: the command mpileup is present in both samtools and bcftools, but in both they do different things. While `samtools mpileup` produces the text pileup output seen in the previous exercise, `bcftools mpileup` generates a VCF file with genotype likelihoods.)

Run the following command (when done, press q to quit the viewing mode):

```bash
bcftools mpileup -f GRCm38_68.19.fa A_J.bam | less -S
```

This generates an intermediate output which contains genotype likelihoods and other raw information necessary for variant calling. This output is usually streamed directly to the caller like this

 `bcftools mpileup -f GRCm38_68.19.fa A_J.bam | bcftools call -m | less -S`

The output above contains both variant and non-variant positions. Check the input/output options section of the `bcftools call` usage page and see if there is an option to print out only variant sites. Then construct a command to print out variant sites only:

The INFO and FORMAT fields of each entry tells us something about the data at the position in the genome. It consists of a set of key-value pairs with the tags being explained in the header of the VCF file (see the ##INFO and ##FORMAT lines in the header).

We can tell mpileup to add additional ##INFO and ##FORMAT information to the output. For example, we can ask it to add the FORMAT/AD tag which informs about the number of high-quality reads that support alleles listed in REF and ALT columns. The list of all available tags can be printed with the command:

```bash
bcftools mpileup -a ?
```

Now let's run the variant calling again, this time adding the `-a AD` option. We will also add the `-Ou` option so that it streams a binary uncompressed BCF into call. This is to avoid the unnecessary CPU overhead of formatting the internal binary format to plain text VCF only to be immediately formatted back to the internal binary format again.

```bash
bcftools mpileup -a AD -f GRCm38_68.19.fa A_J.bam -Ou | bcftools call -mv -o out.vcf
```

What each part of the command above means:

| Part | Meaning |
|---|---|
| `bcftools mpileup` | look at all reads at each position and work out how likely each genotype is |
| `-a AD` | also write the **AD** tag (allelic depth): how many reads support the reference and the alternate allele |
| `-f GRCm38_68.19.fa` | the reference genome (fasta) the reads were aligned to |
| `A_J.bam` | the input alignments |
| `-Ou` | output type `u` = uncompressed BCF, the fastest format to pass through a pipe |
| `\|` | pipe: send that output straight into the next command |
| `bcftools call` | decide, from those likelihoods, which positions are variants and what the genotype is |
| `-m` | use the multiallelic caller (the standard calling model) |
| `-v` | write variant sites only, not every position |
| `-o out.vcf` | the output file |

Other output types you will meet with `-O`: `v` = plain-text VCF, `z` = compressed VCF (`.vcf.gz`), `b` = compressed BCF (`.bcf`). To see all options, type `bcftools mpileup` with nothing after it, or `bcftools call -h`.

The result of variant calling is a **VCF file** (Variant Call Format): a header of lines starting with `#`, then one line per variant. Here we write plain-text VCF so you can read it with `less`. In real projects it is good practice to store calls as **compressed BCF** (the binary version of VCF), which is smaller and faster, and to index it so tools can jump to a region. For example:

Call variants and write compressed BCF (`-Ob`):

```
bcftools mpileup -a AD -f GRCm38_68.19.fa A_J.bam -Ou | bcftools call -mv -Ob -o out.bcf
```

Index it:

```
bcftools index out.bcf
```

Read it (BCF is binary, so use `bcftools view` rather than `less` alone):

```
bcftools view out.bcf | less -S
```

With this data, `out.bcf` is about 108 kB and `out.vcf` about 478 kB. You will do this in the multi-sample section. For now, keep working with `out.vcf`.

### Exercises

Look at the content of the VCF file produced above and answers the questions that follow. 

```bash
less -S out.vcf
```

**Q1:** What is the reference allele and the alternate allele at position 10001994?

**Q2:** What is the total raw read depth at position 10001994? 

**Note:** This number may be different from the values we obtained earlier, because some low quality reads or bases might have been filtered previously.

**Q3:** What is the number of high-quality reads supporting the SNP call at position 10001994? How many reads support the reference allele and how many support the alternate allele? 

**Hint:** Look up the AD tag in the FORMAT column: the first value gives the number of reads calling the reference allelle and the second gives the number of reads calling the alternate alleles.

**Q4:** What sort of event is happening at position 10003648? 

Congratulations, you have sucessfully called variants from some NGS data. Now continue to the next section of the tutorial: [filtering variants](02_filtering.md)

---

[⬅ Previous](00_introduction.md) · [Contents](00_introduction.md) · [Next ➡](02_filtering.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
