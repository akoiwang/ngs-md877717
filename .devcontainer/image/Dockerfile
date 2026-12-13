# Image for the NGS course codespace.
# Built and tested by .github/workflows/build-and-test.yml and published to
# ghcr.io/akoiwang/ngs-md877717, which .devcontainer/devcontainer.json uses.
FROM mcr.microsoft.com/devcontainers/base:ubuntu-22.04

# The course material assumes a user called "manager" (/home/manager/...).
# Rename the image's default "vscode" user so those paths are real.
RUN usermod -l manager vscode \
 && groupmod -n manager vscode \
 && usermod -d /home/manager -m manager \
 && sed -i 's/vscode/manager/g' /etc/sudoers.d/vscode \
 && mv /etc/sudoers.d/vscode /etc/sudoers.d/manager

# Restore man pages (the Unix module uses `man`) and add small utilities.
RUN apt-get update \
 && (yes | unminimize || true) \
 && apt-get install -y --no-install-recommends man-db manpages less rsync nano \
 && rm -rf /var/lib/apt/lists/*

# Bioinformatics tools from Bioconda, installed with micromamba.
ARG MICROMAMBA_VERSION=1.5.10-0
ENV MAMBA_ROOT_PREFIX=/opt/conda
ENV PATH=/opt/conda/bin:$PATH
RUN curl -fsSL "https://github.com/mamba-org/micromamba-releases/releases/download/${MICROMAMBA_VERSION}/micromamba-linux-64" \
      -o /usr/local/bin/micromamba \
 && chmod +x /usr/local/bin/micromamba \
 && micromamba install -y -n base -c conda-forge -c bioconda \
      samtools=1.21 bcftools=1.21 htslib=1.21 bwa=0.7.18 picard=3.3.0 fastqc=0.12.1 igv \
      gnuplot python=3.12 \
 && micromamba clean -a -y \
 && echo 'export PATH=/opt/conda/bin:$PATH' > /etc/profile.d/conda-path.sh
