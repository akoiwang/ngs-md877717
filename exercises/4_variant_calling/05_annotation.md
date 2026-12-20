> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Variant annotation

Variant annotation is used to help researchers filter and prioritise functionally important variants for further study. There are several popular programs available for annotating variants. These include:

 * bcftools csq
 * Ensembl VEP (Variant Effect Predictor)
 * SnpEff

These tools can be used to to predict the functional consequence of the variants on the protien (e.g. whether a variant is mis-sense, stop-gain, frameshift inducing etc).

## bcftools csq

Here we will use the lightweight `bcftools csq` command to annotate the variants. Type the command:

```bash
bcftools view -i 'FILTER="PASS"' multi.filt.bcf | bcftools csq -p m -f GRCm38_68.19.fa -g Mus_musculus.part.gff3.gz -Ob -o multi.filt.annot.bcf
```

The command takes VCF as input, the `-f` option specifies the reference file that the data was aligned too and the `-g` option specifies the GFF file that contains the gene models for the reference. Because our data is not phased, we provide the `-p` option (which does not actually phase the data, but tells the program to make an assumption about the phase). The `-Ob` option ensures the command produces compressed BCF as output.

Now index the BCF file:

```bash
bcftools index multi.filt.annot.bcf
```

### Exercises

**Q1** Use the bcftools query -f '%BCSQ\n' command to extract the consequence at position 19:10088937.

**Hint:** the command has this structure. Replace each `<…>` with the right value:

```
bcftools query -f '%BCSQ\n' -r <chromosome:position> <annotated BCF file>
```

- `-f '%BCSQ\n'`: print only the BCSQ tag that `bcftools csq` added, then a new line.
- `-r`: the region to look at (this is why the file needs an index).
- `<annotated BCF file>`: the file made by `bcftools csq` above.

The BCSQ value is a list of fields separated by `|`, in this order:

```
consequence | gene | transcript | biotype | strand | amino acid change | DNA change
```

Use these fields to answer Q2 and Q3. 

**Q2** What is the functional annotation at this site?

**Q3** What is the amino acid change?

### How other annotation tools differ from bcftools csq

All annotation tools start the same way: they compare each variant with gene models (where the exons, coding sequences and reading frames are) to predict the consequence, using the same standard names (*missense_variant*, *stop_gained*, *frameshift_variant*, …). They differ in what else they add:

| Tool | What is different |
|---|---|
| **bcftools csq** (today) | Light and fast; needs only the reference and a GFF3 gene file. **Haplotype-aware:** it looks at nearby variants on the same copy of the chromosome together. For example, two SNPs in the same codon are translated together, which can give a different amino acid than either SNP alone. It reports consequences only. |
| **Ensembl VEP** | Annotates each variant against all Ensembl (and optionally RefSeq) transcripts, and can add much more: population frequencies (e.g. gnomAD), known variant IDs (dbSNP), clinical significance (ClinVar), damage predictions (SIFT, PolyPhen), regulatory regions, and plugins such as CADD and SpliceAI. Runs on the web for small files or locally with a downloaded cache. |
| **SnpEff** | Fast, with ready-made databases for thousands of genomes. Adds an `ANN` field and ranks each effect by impact (**HIGH**, **MODERATE**, **LOW**, **MODIFIER**). Its companion **SnpSift** filters variants and adds annotations from databases such as dbSNP and ClinVar. |
| **ANNOVAR** | Command-line tool that adds annotations from many databases (gene-based, region-based and filter-based). Free for academic use, with registration. |

Most annotation tools look at **one variant at a time**, so they can report the wrong amino acid change when two variants fall in the same codon. bcftools csq avoids this, but it does not add frequencies or clinical information. In practice, people often use bcftools csq or VEP for the consequence, then add frequency and clinical databases with VEP, SnpSift or ANNOVAR.

Congratulations you have reached the end of the variant calling tutorial.

---

[⬅ Previous](04_visualisation.md) · [Contents](00_introduction.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
