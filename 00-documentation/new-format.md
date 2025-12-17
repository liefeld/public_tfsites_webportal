<!-- remove all comments before releasing -->
<!-- This is the name of the module as it will appear in GenePatter, and its version, for clarity -->
# tfsites.MapTfDNAInteractions (v1)

<!-- A brief text description of the module, usually one sentence in length. -->
**Description**: 

<!-- This field is for the author or creator of the module. If the algorithm of the module is from a published paper, this is usually the first or corresponding author from the paper. If the module algorithm is unpublished, this is usually the developer of the module itself. This field can simply be a name of a person or group. -->
**Authors**: Joe Solvason - Farley Lab, UCSD; Simran Jandu - Farley Lab, UCSD; Ted Liefeld - Mesirov Lab, Broad Institute

<!--This field is used for responding to help requests for the module, and should be an email address or a link to a website with contact information or a help forum. -->
**Contact**: [Forum Link](https://groups.google.com/forum/?utm_medium=email&utm_source=footer#!forum/genepattern-help)


<!-- Why use this module? What does it do? If this is one of a set of modules, how does this module fit in the set? How does it work? write overview as if you are explaining to a novice. Include any links or images which would serve to clarify -->
## Summary



<!-- appropriate papers should be cited here -->
## References

<!-- links to your source repository **specific to the release version**, the Docker image used by the module (as specified in your manifest), and (if applicable) the sha link to the Dockerfile used to build your Docker image -->
## Source Links
* [Source repository]()

## Parameters
<!-- short description of the module parameters and their default values, as well as whether they are required -->

| Name | Description <!--short description--> | Default Value |
---------|--------------|----------------
| enhancer dna alignment table * | File containing list of aligned sequences and the group they belong to. |
| enhancer functional group table * | File containing list of groups and their corresponding labels.   |
| tf affinity information | File containing information about transcription factors to analyze using affinity data. |
| pwm input | File containing position weight matrices for transcription factors to analyze. |
| analysis name | Base name of the output files. |
| minimum binding change | The minimum change need to detect an optimization or reduction in the affinity or score of a binding site. | 0.1 |
| minimum pwm score | The minimum value required to predict a binding site using PWM data. | 0.8 |
| hypothesis | Whether to search for a gain of site, loss of site, or both. | both |

\*  required

## Input Files
<!-- longer descriptions of the module input files. Include information about format and/or preprocessing...etc -->

1. pdb or cif file
- This file can be either a PDB file (.pdb extension) or mmCIF file (.cif extension). If add hydrogens is set to true, then this file will be modified to add hydrogens to the crystal structure. 
    
## Output Files
<!-- list and describe any files output by the module -->
1. output filename
- This file outputted as an SVG (.svg extension). This file contains the two-dimensional map that displays the interactions between the TF and DNA. 

## Example Data
<!-- provide links to example data so that users can see what input & output should look like and so that they and we can use it to test -->

PDB Input: [Example file](https://github.com/jsolvason/tfsites-webportal/blob/genepattern/05-mapTfDnaInteractions/05-input_1pue.pdb)

CIF Input: [Example file](https://github.com/jsolvason/tfsites-webportal/edit/genepattern/05-mapTfDnaInteractions/05-input_1pue.cif)

SVG Output: [Example file](https://github.com/jsolvason/tfsites-webportal/blob/genepattern/05-mapTfDnaInteractions/05-output/05-output_crystal-structure-map.svg)


## Requirements
<!--This section is typically used to list any special requirements for running the module, such as, language/operating system requirements and Docker images. -->

Requires the [genepattern/tfsites:15.5.1 or later Docker image](https://hub.docker.com/r/genepattern/tfsites).

## License

`tfsites.MapTfDNAInteractions` is distributed under a modified BSD license available at [https://github.com/genepattern/tfsites.MapTfDNAInteractions/blob/develop/LICENSE](https://github.com/genepattern/tfsites.MapTfDNAInteractions/blob/develop/LICENSE)

## Version Comments
<!--For each version of a module, provide a short comment about what was changed in the new version of a module. Version comments consist of 3 parts: a date, a version number, and a short description. The date should be the release date of that version of the module, and the version number should match the version of the module for which it corresponds to. The description can be short, but should be informative (e.g. "added support for log transformed data", or "fixed bug with out of memory exception"). When a user views the documentation, all version comments up to and including the current version will be displayed, and act as a short version history for the module. -->

| Version | Release Date | Description                                 |
----------|--------------|---------------------------------------------|
| 1 | March 11, 2025 | Initial version for team use. |
