> ⌨️ **Type every command into the Terminal on the right.**
> This page is a guide to read, not a notebook: nothing on it can be run, and there are no Run buttons like in Colab.
> Commands are shown in grey boxes. Typing them yourself is the best way to learn.

# Alignment Visualisation

You have now made it to the interesting part!

Integrative Genome Viewer (IGV) [http://www.broadinstitute.org/igv/](http://www.broadinstitute.org/igv/) allows you to visualise genomic datasets and is a very useful tool for looking at the alignment of reads onto a reference genome from BAM files.

Start IGV by typing:

```bash
igv &
```

> 🖥️ **IGV in the codespace.** IGV is a desktop program, so here it opens on a **virtual desktop** in another browser tab. After typing the command:
>
> 1. Open the **Ports** tab next to the Terminal, find **IGV desktop (6080)** and click the globe icon 🌐.
> 2. A new tab opens with the word **noVNC** and a **Connect** button in the middle. **Click Connect.**
> 3. Wait. IGV can take up to a minute to appear.
>
> To find your files in IGV's *Open* dialogs, go to `/home/manager/course_data/`.
>
> **Getting your Terminal prompt back.** While IGV runs, it prints messages in the Terminal, so the `manager ➜ ~ $` prompt can disappear. Press **Enter** to see the prompt again. If that doesn't work, do one of these:
>
> - Close IGV (*File → Exit*), or press **Ctrl+C** in the Terminal (Ctrl, also on a Mac). Both stop IGV.
> - To keep IGV open, start a second Terminal with the **+** button at the top of the Terminal panel and type your commands there.



## IGV main window

When you start IGV, it will open a main window. At the top of this window you have a toolbar and genome ruler for navigation. The largest area in the main window is the data viewer where your alignments, annotations and other data will be displayed. To do this, IGV uses horizontal rows called tracks. Finally, at the bottom, there is a sequence viewer which contains the base level information for your reference genome.

![IGV - main window](images/igv-main-window.png "IGV - main window")

## Load the reference genome

IGV provides several genomes which can be selected with the "Genome drop-down box" on the toolbar.

**Go to ' _Genomes -> Download Hosted Genome…_ ', type mm10 in the ' _Filter_ ' box, select "Mouse mm10". Leave the two options below the list on "Use remote sequence" and "Use remote annotations" (IGV then reads the genome over the internet as you browse, instead of downloading the whole mouse genome first), and click ' _OK_ '. mm10 is another name for GRCm38, the mouse reference genome our reads were aligned to. (The newest mouse assembly is GRCm39, also called mm39.)**

![IGV - the Genomes menu](images/igv-genomes-menu.png "IGV - the Genomes menu")

![IGV - Hosted Genomes window with Mouse mm10 selected](images/igv-hosted-genomes.png "IGV - Hosted Genomes")
 





### IGV toolbar and genome ruler

Once the genome has loaded, the chromosomes will be shown on the **genome ruler** with their names/numbers above. When a region is selected, a red box will appear. This represents the visible region of the genome.

Above the genome ruler is the **toolbar** which has a variety controls for navigating the genome:

  * **Genome drop-down** - load a genome
  * **Chromosome drop-down** - zoom to a chromosome 
  * **Search** - zoom to a chromosome, locus or gene
  
There are several other buttons which can be used to control the visible portion of the genome.

  * **Whole genome** - zoom back out to whole genome view
  * **Previous/next view** - move backward/forward through views (like the back/forward buttons in a web browser)
  * **Refresh** - refresh the display
  * **Zoom** - zooms in (+) / out (-) on a chromosome

![IGV - toolbar and genome ruler](images/igv-toolbar.png "IGV - toolbar and genome ruler")

### Sequence viewer

The **sequence viewer** shows the genome at the single nucleotide level. You won't be able to see the sequence until you are zomed in. Let's try it, select the zooom in (+) option in the top right of the screeen. As you start to zoom in (+), you will see that each nucleotide is represented by a coloured bar (red=T, yellow=G, blue=C and green=A). This makes it easier to spot repetitive regions in the genome. Carry on zooming in (+) and you will see the individual nucleotides.

![IGV - sequence viewer](images/igv-sequence-viewer.png "IGV - sequence viewer")

## Navigation in IGV

There are several views in IGV

* Genome view
* Chromosome view
* Region view

There are several ways to to zoom in and out to these views to look at specific regions or base level information.

### Whole genome view

To get a view of the entire genome select the zoom to whole genome icon (house icon) found in the toolbar at the top of the IGV window. 

![IGV - whole genome view](images/whole-genome-view.png "IGV - whole genome view")

### Chromosome view

To get a view of a specific chromosome select the chromosome from the chromosome drop down list in the toolbar of the IGV window.

![IGV - chromosome view](images/chromosome-view.png "IGV - chromosome view")

### Region view

#### Jump to region

If you know the co-ordinates of the region you want to view, you can enter them into the "_Search_" and click "_Go_". The format is chromosome:start-stop. For example, to view from 100,000 to 100,100 on chr7, you would enter chr7:100,000-100,100 in the search box. We will practice this later in an exercise.

#### Select region
If you don't know the specific co-ordinates of the region you want to look at, you can click and drag to select a region on the genome toolbar.

![IGV - search region](images/igv-search-region.png "IGV - search region")

_Note: the visible region of the chromosome is indicated by the red box on the genome ruler._

### Zooming in and out
You can zoom in and out from each view by using the "+" and "-" buttons on the zoom control at the right-hand side of the toolbar. This will also work with the "+" and "-" keys on your keyboard.

![IGV - zoom in/out](images/igv-zoom-in-out.png "IGV - zoom in/out")

## Load the alignment

IGV can be used to visualise many different types of data, including read alignments. Each time you load an alignment file it will be added to the **data viewer** as a new major **track**. 

**Go to ' _File -> Load from File…_ '. Select the "md5638.markdup.bam" BAM file that you created in the previous section and click ' _Open_ '.**

![IGV - loading alignment from file](images/igv-load-alignment-1.png "IGV - loading alignment from file")

![IGV - loading alignment from file](images/igv-load-alignment-2.png "IGV - loading alignment from file")

**Note:** BAM files and their corresponding index files must be in the same directory for IGV to load them properly.

**Now go straight to the region our reads come from: click in the search box on the toolbar at the top, type `chr7:87480000-87485000` and click ' _Go_ '.**

You should now see a coverage track and many reads. This region is around the *Tyr* gene. Our reads come only from a small part of chromosome 7 around here, so most of the genome looks empty. The sections below explain what you are looking at and how to move around in IGV.

For each read alignment, a major track will appear containing two minor tracks for that sample: 

* coverage information 
* read alignments 

For the total number of visible tracks, see the bottom left of main window. 

At the genome level view, there will be no coverage plot or read alignments visible. At the chromosome level view, there are two messages displayed: Zoom in to see coverage/alignments. Finally, once you have zoomed in (+) you will see a density plot in the coverage track and your read alignments.

![IGV - alignment views](images/igv-alignment-views.png "IGV - alignment views")

## Visualising alignments

### Coverage information

When zoomed in to view a region, you can get alignment information for each position in the genome by clicking on the coverage track (or hovering, depending on your IGV settings). This opens a box which tells you the total number of reads mapped at that position, a breakdown of the mapped nucleotide frequencies and the number of reads mapping in a forward/reverse orientation. In the example shown below (the small box on the left), 43 reads mapped at position chr7:87,481,430, 21 forward and 22 reverse, and all of them called C. You can go to this position and check it yourself.

![IGV - coverage information](images/igv-coverage-stats.png "IGV - coverage information")

### Viewing individual read alignment information

Read are represented by grey or transparent/white bars which are stacked together where they align to the reference genome. Reads are pointed to indicate the orientation in which they mapped i.e. on the forward or reverse strand. Clicking on (or hovering over) an individual read displays information about its alignment. In the screenshot above, the large box on the right shows one read: its name, mapping quality (MAPQ 60), CIGAR (`151M`: all 151 bases aligned), whether it is the first or second read of its pair, where its mate aligned and the insert size (392 bp).

Mismatches occur where the nucleotide in the aligned read is not the same as the nucleotide in that position on the reference genome. A mismatch is indicated by a coloured bar at the relevant position on the read. The colour of the bar represents the mismatched base in the read (red=T, yellow=G, blue=C and green=A).



## IGV configuration

Follow the instructions that follow to set up your IGV view: 

**Select the little yellow “speech bubble” icon in the toolbar and set the option to "Show Details on Click" (or you will go mad, I promise!).**

![IGV Set popups on click only](images/igv-set-popup-on-click.png "IGV - Set popups on click only")

**Zoom in so you can see sequence reads and go to region chr7:87480000-87485000 using the navigation bar at the top.**

![IGV - View of region of chromosome 7](images/igv-chr7-zoomed-view.png "IGV - View of region of chromosome 7")

**Control-click or right-click in the data view window. Choose sort alignments by insert size, then choose colour alignments by insert size and finally choose “View as pairs”.**

**Go to ' _View -> Preferences..._ ' select the ' _Alignments_ ' tab and ensure the "Show soft-clipped bases" option is ticked. This colour highlighting emphasises soft-clips on the read itself.** 

![IGV - Configuring the view](images/igv-configure-soft-clip-1.png "Configuring IGV view")

![IGV - Configuring the view](images/igv-configure-soft-clip-2.png)

Your IGV session should look similar to:

![IGV](images/igv-final-view.png)

### What the read colours mean

With *colour alignments by insert size*, IGV compares how far apart the two reads of each pair are on the reference with what is normal for this library:

- **Grey**: a normal pair. The two reads are the expected distance apart and face each other.
- **Red**: the two reads are **further apart** on the reference than expected (larger insert size). In the sample they were close together, so something that is in the reference is missing from the sample between them: usually a **deletion**.
- **Blue**: the two reads are **closer** than expected (smaller insert size), for example because the sample has extra DNA (an insertion) between them.
- **Other colours** (green, teal, …): the mates face the wrong way, or the mate is on another chromosome. This can point to inversions, duplications or translocations.
- **White / transparent reads**: mapping quality 0. The read fits equally well in more than one place, so its position is not reliable.
- **Coloured ends of reads**: soft-clipped bases that did not match the reference.

A few red or blue pairs scattered here and there are normal. Many of them stacked in one place, all spanning the same stretch, are evidence for a real structural change.

## Exercises
1. Go to chromosome chr7, positions 87,483,625-87,484,330 using the navigation bar across the top. Take in the glorious view of a genome pileup. Stop and smell the roses! Click on stuff! Scroll around, zoom in and out a bit!

2. Go back to chromosome 7:87,483,625-87,484,330. What is the (rough) coverage across this region? (__Hint:__ Look at the coverage track)

3. Can you spot the three mutant variants (two small and one larger) in this region? State what the evidence is for them?

__Hints__

   * Hint1: Look around 87,483,960 for an insertion. How large is it? How many reads does it occur in?
   * Hint2: Look around 87,483,960 for a deletion. How large is it? How many reads does it occur in?
   * Hint3: Zoom out slightly and watch the coverage track between 87,483,700 - 87,484,200. Once you’ve spotted the large change look at reference sequence the edges of the mutation to hazard a guess as to its mechanism.

4. Can you venture a guess as to what happened here? Why are these mutations present?

**Congratulations** you have completed the Read Alignment tutorial. If you have time left then continue to the next (optional) section of the tutorial: [Alignment workflows](03_workflows.md).

Here is an additional IGV tutorial and refresher: [https://github.com/sanger-pathogens/pathogen-informatics-training/blob/master/Notebooks/IGV/IGV.pdf](https://github.com/sanger-pathogens/pathogen-informatics-training/blob/master/Notebooks/IGV/IGV.pdf). Unfortunately, there is not enough time to complete this tutorial now but you may find it useful to look at it after the course.

---

[⬅ Previous](01_alignment.md) · [Contents](00_introduction.md) · [Next ➡](03_workflows.md)

<sub>Read alignment. Adapted from the WTAC-NGS `read_alignment` course (https://github.com/WTAC-NGS/read_alignment), CC BY 4.0. See README.md for credits and changes.</sub>
