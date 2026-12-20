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

### How to read a line

Here are three lines from `multi.filt.bcf`, with the header line that names the columns. (The INFO column is long, so only some of its tags are shown here, and `…` marks the rest. Your numbers may differ slightly with a different bcftools version.)

```
#CHROM POS       ID  REF  ALT  QUAL     FILTER          INFO                                       FORMAT    A_J                   NZO_HlLtJ
19     10001994  .   A    G    216.025  PASS            DP=141;…;AC=2;AN=4;DP4=32,38,35,36;MQ=60   GT:PL:AD  1/1:255,189,0:1,68    0/0:0,208,255:69,0
19     10000105  .   T    G    94.0063  SnpGap          DP=68;…;AC=2;AN=4;DP4=15,20,10,16;MQ=58    GT:PL:AD  1/1:133,78,0:0,26     0/0:0,105,255:35,0
19     10000125  .   T    G    101.226  LowQual;SnpGap  DP=71;…;AC=1;AN=4;DP4=19,31,4,3;MQ=53      GT:PL:AD  0/1:135,0,61:13,6     0/0:0,111,222:37,0
```

| Column | Meaning |
|---|---|
| `CHROM`, `POS` | chromosome and position of the variant |
| `ID` | a known variant ID, e.g. from dbSNP; `.` = none |
| `REF`, `ALT` | the reference base(s) and the alternate base(s) found in the reads |
| `QUAL` | how confident the caller is that there is a variant here (Phred scale: 30 = 1 in 1,000 chance of being wrong) |
| `FILTER` | `PASS`, or the name of each filter the site failed. `LowQual` = failed `QUAL>=30 && AD[*:1]>=25`; `SnpGap` = a SNP within 8 bp of an indel (the `-g8` option). These names are defined in the header: `bcftools view -h multi.filt.bcf \| grep FILTER` |
| `INFO` | information about the site, from **all** samples together. `DP` = total read depth; `DP4` = reads that are reference-forward, reference-reverse, alternate-forward, alternate-reverse; `MQ` = average mapping quality; `AN` = number of alleles in the called genotypes (2 mice × 2 copies = 4); `AC` = how many of those are the ALT allele |
| `FORMAT` | the order of the values in each sample column: here `GT:PL:AD` |
| `A_J`, `NZO_HlLtJ` | one column per sample, values in the `FORMAT` order |

Inside each sample column:

- `GT`, the genotype (**the answer**): `0/0` = both copies reference, `0/1` = one reference and one alternate (heterozygous), `1/1` = both copies alternate. `0` stands for the REF allele and `1` for the ALT allele.
- `AD`, the number of reads that support the REF allele and the ALT allele (**the evidence**).
- `PL` (optional): the maths behind GT. It gives how *unlikely* each genotype is, for `0/0`, `0/1` and `1/1` in that order, so smaller = more likely. Shortcut: **find the 0**. That genotype is the one called in GT. The second-smallest number shows how sure the call is: `255,220,0` = very sure it is `1/1`; `41,0,24` = only fairly sure it is `0/1`.

**GT and AD are enough to answer every question in this tutorial.**

Reading the three lines:

1. **10001994, A → G, PASS.** A_J is `1/1` with 1 reference and 68 alternate reads: this mouse has G on both copies. NZO is `0/0` with 69 reference reads: it has the reference A. `AC=2` of `AN=4`: 2 of the 4 copies carry G. Because both mice were called together, we know NZO really is reference here, rather than just not covered.
2. **10000105, T → G, SnpGap.** The call itself is strong (QUAL 94, 26 alternate reads in A_J), but it was flagged because it lies within 8 bp of an indel, where alignment errors are common.
3. **10000125, T → G, LowQual;SnpGap.** It failed two filters: only 6 alternate reads (fewer than 25), and it is next to an indel. A_J is called `0/1` (heterozygous), which is unexpected in an inbred mouse: another sign this is probably not real.

## Exercises

**Q1:** What is the ts/tv of the raw calls and of the filtered set? Run these two commands one at a time.

**All calls (the raw set):**

```bash
bcftools stats multi.filt.bcf | grep TSTV | cut -f5
```

In plain words: *count the transitions and transversions in every variant in the file, whether it passed the filters or not, and show me the ts/tv ratio.* `multi.filt.bcf` still holds every call (failed ones are only labelled), so this is the raw set.

**Only the calls that passed the filters:**

```bash
bcftools stats -i 'FILTER="PASS"' multi.filt.bcf | grep TSTV | cut -f5
```

In plain words: *do the same, but include (`-i`) only the variants whose FILTER column says `PASS`.*

In both commands, the part after `bcftools stats` is the same: `grep TSTV` keeps only the lines about transitions and transversions, and `cut -f5` takes the 5th column of those lines, which is the ts/tv ratio.

How do the two numbers compare, and how do they compare with the single-sample results?

**Q2:** What is the ts/tv of the removed sites?

```bash
bcftools stats -e 'FILTER="PASS"' multi.filt.bcf | grep TSTV | cut -f5
```

In plain words: *exclude (`-e`) the variants that passed, and show me the ts/tv of everything that is left*, i.e. only the calls the filters removed.

Does it fit what you found for the single sample?

## Other variant callers, and germline vs somatic variants

### Other variant callers

`bcftools` is one of several widely used variant callers. They differ mainly in how they look at the reads:

| Caller | How it works | Good to know |
|---|---|---|
| **bcftools mpileup + call** (today) | Looks at the pile of read bases at **each position** (a *pileup*) and works out the most likely genotype. Each candidate indel is tested on its own. | Fast, simple, few settings. Can struggle where several indels sit close together inside a repeat. |
| **GATK HaplotypeCaller** | Finds "active regions" where reads disagree with the reference, **re-assembles the reads there into candidate haplotypes**, then re-aligns each read to those haplotypes before calling. | Better at indels and messy regions, because it does not trust the aligner's original placement. Slower. Part of the GATK "best practices" pipeline, with joint calling of many samples (GVCF). |
| **FreeBayes** | Also haplotype-based: considers short stretches of sequence, not single positions. | Works for any ploidy (e.g. polyploid plants) and for pooled samples. |
| **DeepVariant** (Google) | Turns the reads around each candidate site into an image and uses a trained neural network to decide the genotype. | Very accurate in benchmarks; models available for Illumina, PacBio and Nanopore reads. Needs more computing power. |
| **Clair3**, **Sniffles**, **Manta**, **Delly** | Specialist tools: Clair3 for long reads; Sniffles, Manta and Delly for structural variants (large deletions, inversions, translocations). | Small-variant callers like bcftools are not designed to find large structural variants. |

### Germline vs somatic variants

- **Germline variants** are inherited. They are in every cell of the body, so in a diploid organism each one is present on one copy (heterozygous, about **50%** of reads) or on both copies (homozygous, about **100%** of reads).
- **Somatic variants** arise during life in some cells only, for example in a tumour. They are not inherited and not in the rest of the body.

**Today we did germline variant calling.** We called the genotypes of two inbred mouse strains (A_J and NZO), and the caller expects allele fractions close to 0%, 50% or 100%.

Somatic variant calling (not covered today) is different:

- **The allele fraction can be anything,** for example 5% or 20%. A tumour sample also contains normal cells, and a mutation may be in only one subclone of the tumour. A germline caller would dismiss many of these as errors.
- **It needs a matched normal sample** (e.g. blood from the same patient). Variants found in both tumour and normal are germline and are removed; variants found only in the tumour are somatic.
- **It uses specialised callers,** such as GATK **Mutect2**, **Strelka2** or **VarScan2**, often with a "panel of normals" to remove recurring artefacts, and usually deeper sequencing to detect low-fraction variants.
- **Example of a full somatic workflow:** GATK's [Somatic short variant discovery (SNVs + Indels)](https://gatk.broadinstitute.org/hc/en-us/articles/360035894731-Somatic-short-variant-discovery-SNVs-Indels) shows the steps from tumour and normal BAM files to filtered somatic calls with Mutect2.

Now continue to the next section of the tutorial: [Visualising variants](04_visualisation.md)

---

[⬅ Previous](02_filtering.md) · [Contents](00_introduction.md) · [Next ➡](04_visualisation.md)

<sub>Variant calling. Adapted from the WTAC-NGS `variant_calling` course (https://github.com/WTAC-NGS/variant_calling), CC BY 4.0. See README.md for credits and changes.</sub>
