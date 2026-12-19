> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Welcome to the NGS course

Everything you need is already installed in this codespace: the course data and the tools (`samtools`, `bcftools`, `bwa`, `picard`, `fastqc`, `IGV`). You don't need to install anything.

## How this screen works

| Left side | Right side |
|---|---|
| **Instructions** (this page). Read them, then type the commands. | **Terminal**. This is where you type and run every command. |

Try it now: click in the Terminal on the right, type the command below and press **Enter**.

```bash
pwd
```

The Terminal should print `/home/manager`, your home directory. The course data is in `/home/manager/course_data` (or `~/course_data` for short).

## Modules

1. [Unix crash course](1_unix/00_introduction.md)
2. [File formats and QC](2_file_formats_and_qc/00_introduction.md)
3. [Read alignment](3_read_alignment/00_introduction.md)
4. [Variant calling](4_variant_calling/00_introduction.md)

Each page has **Previous**, **Contents** and **Next** links at the bottom.

## Useful tips

- **Copy and paste.** To copy from a grey box, select the text and press **Ctrl+C** (**Cmd+C** on a Mac). To paste into the Terminal, press **Ctrl+Shift+V** (**Cmd+V** on a Mac). If the browser asks for permission to use the clipboard, click **Allow**. Typing is better for learning, but copying helps with long commands.
- **Lost the Terminal?** Press **Ctrl+`** (the key above Tab), or use the menu ☰ → **View → Terminal**. To put it back on the right: ☰ → **View → Appearance → Panel Position → Right**.
- **Lost this page?** Open the file explorer (the top icon on the far left) and click a page in the `exercises` folder.
- **Opening a text file in the editor:** type `code` followed by the file name, for example `code hello.sh`.
- **HTML reports and IGV.** Some exercises ask you to open an HTML report in a web browser or to start IGV. The exercise pages explain how to do this in the codespace.

## New modules

When a new module is added, your codespace picks it up by itself the next time it starts. If a module listed above is missing from the left or from `~/course_data`, type this into the Terminal:

```bash
cd /workspaces/ngs-md877717 && git pull && bash .devcontainer/setup.sh && cd ~
```

It downloads the new pages and data. Your own files are not changed. If the **Explorer** still shows the old list, reload the browser tab.

## When you finish

Your work is saved in the codespace, even after you close the browser tab. To avoid using up your free hours, stop the codespace when you are done: go to **https://github.com/codespaces**, click **⋯** next to your codespace and choose **Stop codespace**. Next time, open the same codespace from that page and everything will be where you left it.

---

<sub>Course material adapted from the WTAC-NGS courses (CC BY 4.0). See README.md for credits and changes.</sub>
