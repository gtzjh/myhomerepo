# LaTeX layout and float placement

Use for page spacing, figure placement, stranded headings, split figures, or
sparse Supplementary Information. These remedies come from the existing
layout troubleshooting notes. Their measurements and examples describe
particular documents, not Nature submission requirements.

## Diagnose and verify

1. Inspect the current PDF and compilation log. `Float too large for page`
   indicates that the float and caption exceed the available height;
   `Overfull \vbox` can indicate vertical overflow. Resolve undefined
   references or citations using the project's build sequence. With
   `xr-hyper`, the referenced document may need to be built before the main
   document.
2. Render the affected pages and inspect them. A contact sheet helps locate
   whitespace, split floats, and headings separated from their content.
   PyMuPDF's `get_pixmap` can generate page images.
3. Measure the source figure and the actual text area. For a figure fitted to
   text width, `displayed height = text width / aspect ratio`. Include the
   heading, introduction, subcaptions, caption, and spacing in the page budget.
4. Apply the remedy matching the symptom, then compile and inspect the
   affected pages and their neighbours. Check the final log and page sequence
   for overflow, missing references, and displaced content.

Layout cannot be verified from TeX alone. If compilation or rendering is
unavailable or outside the authorized scope, report that the layout remains
unverified. Follow the project's build rules and the user's compilation
instructions.

## Float-page spacing

A page containing only floats can have large gaps because LaTeX stretches
`\@fptop`, `\@fpsep`, and `\@fpbot`. If top alignment is desired, the following
example collects spare space below the floats:

```latex
\makeatletter
\setlength{\@fptop}{0pt}
\setlength{\@fpsep}{14pt}
\setlength{\@fpbot}{0pt plus 1fil}
\makeatother
```

The recorded case used this in an SI preamble to align two tables. Apply it
only when the class permits the change and the affected float pages need it.
Placement parameters can also be adjusted when LaTeX is reserving unnecessary
text space. These are example values to test, not a required block:

```latex
\renewcommand{\topfraction}{0.95}
\renewcommand{\bottomfraction}{0.95}
\renewcommand{\textfraction}{0.06}
\renewcommand{\floatpagefraction}{0.80}
\setlength{\textfloatsep}{16pt plus 3pt minus 3pt}
\setlength{\floatsep}{14pt plus 3pt minus 3pt}
```

## Figures constrained by width

A wide, short figure cannot become taller at a fixed display width without
changing its aspect ratio. For example, an aspect ratio of 3.3:1 at about
468 pt wide gives a height of about 142 pt. Stretching only the displayed
height distorts the figure.

When the task includes figure regeneration, a taller source layout can improve
readability and page use. The original notes used roughly 1.9:1 to 2.2:1 for
two stacked panels. Treat this as a starting point for that arrangement;
calculate the ratio from the actual page and caption budget. Changing a
plotting size from `(17, 4.1)` to `(17, 6.8)` illustrates increasing height,
not a universal target.

Before regeneration, reproduce the current figure with the original settings
and compare it with the supplied version. Confirm data, labels, fonts, colours,
and panel order; use a pixel comparison when the rendering environment permits
it. Modify only the source function and asset requested by the user. Main-text
and SI figures may be generated separately.

Increasing source height at a fixed display width does not enlarge text.
To enlarge labels, increase the source font size or reduce source width while
checking the resulting layout. Leave room for captions: the recorded example
allocated about 80 pt to a five- or six-line caption, but actual line spacing
and wrapping determine the required height.

Prefer an upright arrangement when it preserves readability. Rotation can be
appropriate for a genuinely wide table or figure if the target requirements
allow it. The original notes did not supply a source for a general Nature ban
on landscape pages; verify the applicable journal instructions before treating
orientation as a compliance requirement.

## Headings separated from their figures

A large deferred float can leave later section headings ahead of their figures.
First make the figure, caption, heading, and introduction fit within the text
area. For a figure-focused SI section that should occupy its own page,
`\clearpage` and `[H]` can keep the section together:

```latex
\clearpage
\section{Per-dataset context scaling}
Figure~\ref{fig:scaling} shows ...
\begin{figure}[H]
  ...
  \caption{...}\label{fig:scaling}
\end{figure}
```

`[H]` requires the `float` package and prevents floating. If the figure does
not fit, it can move to the next page or overflow. Inspect the preceding
section too: flushing its trailing float can strand that section's text.
Resize or adjust that float only if the combined layout requires it.

`\usepackage[section]{placeins}` inserts a `\FloatBarrier` at each section.
It can prevent a backlog, but an oversized figure can still leave a heading
alone. Use barriers with a measured fit, not as a substitute for sizing.
Likewise, avoid adding `\clearpage` to every section; short sections can then
produce nearly empty pages.

## Multiple panels

For wide panels, a vertical stack can preserve readable labels better than a
2 by 2 grid. It may fit on a dedicated float page using `[p]`. For example,
with the `subcaption` package:

```latex
\begin{figure}[p]
  \centering
  \begin{subfigure}{0.66\textwidth}
    \includegraphics[width=\textwidth]{example-a}
    \caption{}
  \end{subfigure}
  \vspace{0.3em}
  \begin{subfigure}{0.66\textwidth}
    \includegraphics[width=\textwidth]{example-b}
    \caption{}
  \end{subfigure}
  \caption{...}\label{fig:example}
\end{figure}
```

The file names and dimensions are illustrative. Choose panel width from
readability and the total height. If overflow is only a few points, reduce
inter-panel spacing or slightly reduce panel width before redesigning the
source. The original notes used `0.3em` to `0.8em` spacing and about a 2% width
reduction for small overflows.

Judge the result by readable figures, balanced spacing, and headings attached
to their content. Page count may increase when figures become legible or
decrease when unnecessary breaks are removed; neither change alone proves
that the layout improved.
