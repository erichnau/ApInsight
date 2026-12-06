---
title: 'ApInsight: Interactive analysis and visualization of three-dimensional ground-penetrating radar data'
tags:
  - Python
  - archaeology
  - ground-penetrating radar
  - geophysical prospection
  - visualization
  - research software
authors:
  - name: Erich Nau
    orcid: 0000-0002-1573-3544
    affiliation: 1
    corresponding: true
  - name: Markus Angermann
    affiliation: 2
affiliations:
  - name: Norwegian Institute for Cultural Heritage Research (NIKU), Norway
    index: 1
  - name: Angermann IT-Services GmbH, Vienna, Austria
    index: 2
date: 7 October 2026
bibliography: paper.bib
---

# Summary

Ground-penetrating radar (GPR) is widely used in archaeological prospection to map buried structures without excavation. Modern motorised multi-channel systems can survey several hectares per day at high spatial resolution, producing dense three-dimensional datasets containing information about the horizontal extent and vertical geometry of subsurface reflections [@trinks2018]. Archaeological interpretation often relies on horizontal time- or depth-slice images exported to geographic information systems (GIS). While this makes survey results accessible, vertical relationships within the processed volume are more difficult to investigate.

ApInsight is an open-source Python application developed to bridge this gap between specialist GPR processing and archaeological interpretation. It works with already processed, georeferenced three-dimensional GPR volumes. Users can explore horizontal depth slices and extract arbitrary vertical sections along lines chosen according to archaeological questions. The linked views, optional topographic correction, project storage, and GIS exchange allow the same dataset to be revisited as interpretation develops.

ApInsight was developed primarily for archaeological surveys processed with ApRadar and currently supports its `.fld` volume format [@apinsight2024]. Its main purpose is to give archaeological interpreters access to more of the processed three-dimensional information without requiring them to return to the original processing environment.

# Statement of need

Motorised multi-channel systems have substantially increased the coverage and spatial sampling of archaeological GPR surveys [@trinks2018]. However, improvements in acquisition and processing have not been matched by equivalent advances in archaeological interpretation [@verdonck2019]. Modern multichannel GPR systems can readily generate tens of gigabytes of raw data during a single day of fieldwork, making repeated handling of the complete raw dataset increasingly impractical for routine archaeological interpretation.

Landscape-scale surveys introduce different requirements. Acquisition and initial processing require geophysical expertise, whereas archaeological assessment may take place much later, involve several researchers, or be repeated during excavation. Requiring every interpreter to handle the complete raw dataset and specialist processing software adds practical and, for commercial software, financial barriers. Raw measurements remain essential for archiving and reprocessing, but routine interpretation can instead use a prepared survey product.

Exporting georeferenced time- or depth-slices to GIS provides an accessible way to map anomalies and combine them with excavation plans, historical maps, and terrain models. However, reducing a three-dimensional GPR volume to a stack of horizontal images limits direct access to its vertical structure. Vertical sections can reveal relationships between reflections that are difficult to follow in plan, particularly where buildings overlap, buried surfaces survive, or archaeological structures occur within complex deposits. Interpretation also depends on relating these observations to archaeological context and other sources of evidence [@verdonck2019].

ApInsight retains the practical separation between geophysical processing and archaeological interpretation while keeping the processed volume available for further investigation. Processing specialists can prepare suitable datasets, which archaeologists can subsequently explore independently according to their research questions. This enables the examination of internal construction, stratigraphic relationships, and the vertical extent of archaeological structures, as well as the formulation of interpretations that can be evaluated against subsequent excavation evidence.

# State of the field

Established GPR software already provides extensive processing, visualization, and interpretation capabilities. ReflexW supports two- and three-dimensional GPR processing and visualization, while GPR-SLICE is widely used in archaeological prospection and provides tools for processing, time- and depth-slice generation, and 2D/3D visualization [@reflexw; @gprslice]. ApRadar represents a research-oriented processing environment developed specifically for large-scale archaeological prospection. It originated at ZAMG ArcheoProspections and was further developed within LBI ArchPro [@apsoft2], with subsequent archaeological processing work represented by @hinterleitner2023. ApInsight does not aim to replace these processing environments. Instead, it uses the processed `.fld` volumes produced by ApRadar as the starting point for subsequent archaeological visualization and interpretation.

Open-source alternatives also overlap with parts of this workflow. GPRPy provides processing and visualization tools and can assemble processed profiles into three-dimensional data cubes [@plattner2020; @gprpycube]. RGPR supports importing, processing, gridding, time/depth slices, and three-dimensional exploration [@huber2018; @rgprdocs]. The more specialized `readgssi` provides reading and preprocessing of GSSI measurements [@readgssi2018]. Within QGIS, the Archaeological Geophysics Toolbox provides tools for resistivity, magnetic, and electromagnetic-induction data [@agt].

ApInsight thus occupies an intermediate position between specialist GPR processing and GIS-based interpretation: a lightweight, open-source interface for exploring already processed 3D GPR volumes.

Its present dependence on `.fld` is a limitation. Additional importers could reuse the analysis tools, but would need to supply compatible coordinates, sampling, time/depth metadata, and no-data conventions alongside the numerical array.

# Software design

ApInsight separates processed GPR data from the project used to explore them. JSON project files link volumes, depth-slice images, digital terrain models, and saved section geometries without duplicating the underlying data (Figure 1). Linked files must remain accessible when projects are shared.

The Tkinter-based plan viewer acts as a simplified GIS interface: users can browse georeferenced depth slices, read coordinates, measure distances and areas, and draw section lines. These lines link the horizontal view to the corresponding vertical section, allowing observations in profile to be located directly in plan. Figure 2 shows the linked plan and section views for a burial mound at Melhus, where the mound survives beneath a quick-clay slide and is visible both in plan and in the extracted section.

FLD data are converted to NumPy arrays and associated with spatial and vertical coordinates through xarray. An optional compiled C++ converter accelerates decoding of large volumes. This avoids repeated decoding during subsequent use; the reduction from raw measurements to an interpretation product occurs during upstream processing rather than through NumPy conversion itself.

Processed GPR products commonly use amplitude-envelope values, derived using the Hilbert transform, to emphasize reflection strength in time- or depth-slices [@verdonck2019]. ApInsight also supports every-sample `.fld` volumes, retaining the samples of the processed traces rather than only interval-based slices. Envelope processing and vertical sampling are separate choices: an every-sample volume may contain signed amplitudes or envelope values, depending on its processing history.

For section extraction, the user defines two endpoints on a depth slice. ApInsight samples the line through the volume by linear interpolation, independently of the original acquisition direction. Sections can therefore cross a building, mound, or sequence of anomalies according to the question being investigated. Finer display sampling improves visual continuity but does not increase geophysical resolution.

Where a terrain model is available, elevation differences along the line are used to shift section columns vertically for topographic display. Section geometries can be saved or exchanged as Shapefiles, and section images exported as PNG files. Automated tests cover coordinate calculations, interpolation, topographic shifts, project-file operations, application resources, configuration management, and fallback to Python-based FLD conversion. Continuous integration builds, installs, and tests the software on Windows and Ubuntu using Python 3.12, 3.13, and 3.14. ApInsight is distributed through the Python Package Index (PyPI), with automated dependency installation and a graphical application entry point. Publicly available sample datasets, a worked example, and a video tutorial support reproducible use of the software.

![ApInsight workflow and data structure. External processed GPR products are linked through a JSON project to the plan and section views; section geometries and images can be exported to GIS and other workflows.](figures/apinsight_workflow.png){width="100%"}

![Linked plan and section views for a burial mound at Melhus, Norway, preserved beneath a quick-clay slide. The A–B line in plan defines the corresponding vertical section. \label{fig:gui}](figures/apinsight_gui_plan_section.png){width="100%"}

# Research impact statement

Development began as a private Python project in 2020 and expanded into **Schlitzi+** within the Vestfold Monitoring Project (VEMOP). The project required comparison of more than 100 repeated GPR surveys with environmental observations. Its public accounts describe project-based organization, arbitrary profiles, and individual-trace extraction, and identify generalization and documentation for wider archaeological use as the next development step [@vemop2021; @vemop2022]. Refactoring supported from 2023 led to the public release of ApInsight in 2024.

Schlitzi+ was also used in archaeological survey work outside the monitoring project. At Nergården, Bjarkøy, a profile through the southern part of a presumed boat workshop helped examine a reflective layer interpreted as a floor extending beneath a cultivation bank. The report explicitly identifies Schlitzi+ as the software used to produce the profile [@bjarkoy, p. 18, fig. 7]. This documents an application of the predecessor before release under the ApInsight name.

The investigation of Myklebusthaugen illustrates how ApInsight addresses the methodological needs outlined above. GPR data were processed by the first author at NIKU, while Grethe Moéll Pedersen and Kristoffer Hillesland at the Archaeological Museum, University of Stavanger, independently used ApInsight for archaeological analysis, interpretation, and extraction of digital profiles [@hillesland2024myklebust, p. 19]. The ability to extract vertical sections according to archaeological research questions helped investigate the internal construction of the burial mound and identify the trench excavated by Anders Lorange in 1874.

Subsequent excavation by the University Museum of Bergen confirmed the layered construction and trench location, while also revealing deeper features that had not been recognized in the GPR data [@hillesland2024myklebust, pp. 21--27, 50--51]. This case demonstrates how ApInsight enables archaeological researchers to independently investigate processed geophysical data, formulate interpretations of subsurface structures, and relate these to direct archaeological evidence.

Independent technical reuse is documented by @blochberger2025, who based an FLD-to-point-cloud conversion script on ApInsight for joint surface and subsurface visualization. Within NIKU, ApInsight sections supported investigation of former riverbanks at Mørstad [@niku2026morstad].

The anthology *Arkeologisk geofysikk i Norge* discusses ApInsight's place in Norwegian methodological development and illustrates its plan/profile approach [@nau2026history; @nau2026visualization]. Ongoing extensions include QGIS integration, polyline sections, and assisted feature detection. Together, these applications demonstrate the value of making processed three-dimensional GPR volumes accessible beyond the specialist processing environment, both for systematic methodological research and for the investigation and interpretation of archaeological sites.

# AI usage disclosure

The original Schlitzi+/ApInsight concept, software architecture, core analytical functionality, and first public release predate the use of generative AI in this work. In subsequent development, ChatGPT (OpenAI) has assisted software maintenance, code refactoring, regression-test development, Python packaging, and improvements to user documentation. It has also supported literature and software searches, manuscript preparation, and revision.

AI-assisted contributions were evaluated through manual code inspection, numerical regression tests, functional application testing, clean-environment installation tests, and cross-platform continuous integration. The authors retain responsibility for the software design, scientific methodology, implementation, and manuscript.

# Acknowledgements

Development was supported by strategic research funding from the Norwegian Institute for Cultural Heritage Research (NIKU), through institutional basic funding administered by the Research Council of Norway. The predecessor software was developed within VEMOP, supported by the regional research fund Oslofjordfondet. GeoSphere Austria provided additional financial support. The funding bodies had no role in the preparation of this manuscript or the decision to submit it for publication. The authors thank Alois Hinterleitner for assistance with the ApRadar `.fld` format.
