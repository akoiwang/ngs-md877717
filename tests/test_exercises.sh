#!/usr/bin/env bash
# Runs key commands from each module inside the course image, exactly as
# students type them. Used by .github/workflows/build-and-test.yml after
# .devcontainer/setup.sh has copied the data to ~/course_data.
# No pipefail: `cmd | head` and `bwa` (help exits 1) are expected in the
# exercises. Key outputs are checked with `test -s` instead.
set -eu
step() { echo; echo "=== $*"; }

step "Environment"
whoami; echo "HOME=$HOME"
[ "$HOME" = /home/manager ] || { echo "HOME should be /home/manager"; exit 1; }
for t in samtools bcftools bwa picard fastqc plot-bamstats gnuplot igv python3 man less zless; do
  p=$(command -v "$t") || { echo "MISSING TOOL: $t"; exit 1; }
  printf '%-14s %s\n' "$t" "$p"
done
samtools --version | head -1; bcftools --version | head -1
bwa 2>&1 | grep Version; picard MarkDuplicates --version 2>&1 | tail -1; fastqc --version

step "Module 1: Unix"
cd /home/manager/course_data/unix
ls /home/manager/course_data/unix/basic/Styphi/Styphi.fa
cd basic && ls Pfalciparum Styphi && cd Styphi && ls Styphi.fa Styphi.gff Styphi.noseq.gff
[ "$(pwd)" = /home/manager/course_data/unix/basic/Styphi ]
cd ../../files && wc -l Pfalciparum.bed
cd ../grep && grep -c '>' sequences.fasta
cd ../awk && awk -F"\t" '$3=="gene"' genes.gff | wc -l
cd ../advanced_bash
for filename in loop_files/*; do wc $filename; done
./options_example.sh test_file 2
./options_example.3.sh || true   # prints its usage message
test -s exercise_3.gff
[ "$(find ~/course_data/unix -name '*.gff' | wc -l)" -gt 0 ]
man -P cat grep | head -3

step "Module 2: File formats and QC"
cd ~/course_data/data_formats/
samtools view -H data/NA20538.bam | head -3
samtools view data/NA20538.bam | head -n 1 | cut -f1-6
samtools sort -o data/NA20538_sorted.bam data/NA20538.bam
samtools index data/NA20538_sorted.bam
test -s data/NA20538_sorted.bam.bai
bcftools index -f data/1kg.bcf
bcftools view -H -r 20:24042765-24043073 data/1kg.bcf | cut -f1-5 | head -3
bcftools query -l data/1kg.bcf | head -3
bcftools query -f'%POS\t%REF\t%ALT\n' -s HG00131 data/1kg.bcf | head -3
bcftools query -f'%CHROM\t%POS\n' -i 'AC[0]>2' data/1kg.bcf | head -3
mkdir -p data/fastqc
fastqc -t 2 -o data/fastqc data/13681_1#18_1.fastq.gz data/13681_1#18_2.fastq.gz
test -s 'data/fastqc/13681_1#18_1_fastqc.html'
test -s 'data/fastqc/13681_1#18_2_fastqc.html'
samtools stats -F SECONDARY data/lane1.sorted.bam > data/lane1.sorted.bam.bchk
plot-bamstats -p data/lane1-plots/ data/lane1.sorted.bam.bchk
test -s data/lane1-plots/index.html
samtools view -h data/NA20538.bam > data/NA20538.sam
samtools view -b data/NA20538.sam > data/NA20538_2.bam
samtools view -C -T data/Saccharomyces_cerevisiae.EF4.68.dna.toplevel.fa -o data/yeast.cram data/yeast.bam
samtools view -b -T data/Saccharomyces_cerevisiae.EF4.68.dna.toplevel.fa -o data/yeast.bam data/yeast.cram
picard FastqToSam -F1 data/13681_1#18_1.fastq.gz -F2 data/13681_1#18_2.fastq.gz -O data/13681_1#18.sam -SM 13681_1#18
test -s 'data/13681_1#18.sam'
samtools collate --reference data/Saccharomyces_cerevisiae.EF4.68.dna.toplevel.fa data/yeast.cram data/yeast.collated
samtools fastq -1 data/yeast.collated_1.fastq -2 data/yeast.collated_2.fastq data/yeast.collated.bam
bcftools view -O z -o data/1kg.vcf.gz data/1kg.bcf
bcftools view -O b -o data/1kg_2.bcf data/1kg.vcf.gz
test -s data/1kg_2.bcf && test -s data/yeast.collated_1.fastq && samtools quickcheck data/yeast.cram

step "Module 3: Read alignment (yeast workflow, lane 2)"
cd /home/manager/course_data/read_alignment/data/Exercise2/60A_Sc_DBVPG6044/library1
bwa index ../../../ref/Saccharomyces_cerevisiae.R64-1-1.dna.toplevel.fa.gz
cd lane2
bwa mem -M -R '@RG\tID:lane2\tSM:60A_Sc_DBVPG6044' ../../../../ref/Saccharomyces_cerevisiae.R64-1-1.dna.toplevel.fa.gz s_7_1.fastq.gz s_7_2.fastq.gz \
  | samtools view -bS - | samtools sort -T temp -O bam -o lane2.sorted.bam -
samtools quickcheck lane2.sorted.bam
[ "$(samtools view -c -F 4 lane2.sorted.bam)" -gt 1000 ] || { echo "too few mapped reads"; exit 1; }
samtools index lane2.sorted.bam
samtools stats lane2.sorted.bam > lane2.stats.txt
plot-bamstats -p plot/ lane2.stats.txt
picard MarkDuplicates -I lane2.sorted.bam -O lane2.markdup.bam -M lane2.markdup.metrics.txt
samtools index lane2.markdup.bam
test -s lane2.markdup.bam.bai

step "Module 4: Variant calling (mouse chr19, A/J and NZO)"
cd ~/course_data/variant_calling/data
ls A_J.bam NZO.bam GRCm38_68.19.fa Mus_musculus.part.gff3.gz
samtools mpileup -f GRCm38_68.19.fa A_J.bam | awk '$2==10001994' | cut -f1-4
bcftools mpileup -a ? 2>&1 | head -3
bcftools mpileup -a AD -f GRCm38_68.19.fa A_J.bam -Ou | bcftools call -mv -o out.vcf
grep -v '^#' out.vcf | awk '$2==10001994' | cut -f1-6
[ "$(grep -vc '^#' out.vcf)" -gt 2000 ] || { echo "too few variants called"; exit 1; }
bcftools query -f'%POS %QUAL [%GT %AD] %REF %ALT\n' -i'QUAL>=30 && type="snp"' out.vcf | head -3
bcftools stats -i'QUAL>=30 && AD[*:1]>=25' out.vcf | grep TSTV | cut -f5
bcftools filter -s LowQual -i'QUAL>=30 && AD[*:1]>=25' -g8 -G10 out.vcf -o out.flt.vcf
bcftools norm -f GRCm38_68.19.fa out.flt.vcf -o out.flt.norm.vcf
bcftools mpileup -a AD -f GRCm38_68.19.fa *.bam -Ou | bcftools call -mv -Ob -o multi.bcf
bcftools index multi.bcf
bcftools filter -s LowQual -i'QUAL>=30 && AD[*:1]>=25' -g8 -G10 multi.bcf -Ob -o multi.filt.bcf
bcftools index multi.filt.bcf
[ "$(bcftools query -l multi.filt.bcf | wc -l)" -eq 2 ] || { echo "multi.filt.bcf should have 2 samples"; exit 1; }
bcftools view -H -r 19:10001946 multi.filt.bcf | cut -f1-7
samtools index A_J.bam && test -s A_J.bam.bai
bcftools view -i 'FILTER="PASS"' multi.filt.bcf | bcftools csq -p m -f GRCm38_68.19.fa -g Mus_musculus.part.gff3.gz -Ob -o multi.filt.annot.bcf
bcftools index multi.filt.annot.bcf
bcftools query -f '%BCSQ\n' -r 19:10088937 multi.filt.annot.bcf | grep missense

step "All exercise checks passed"
