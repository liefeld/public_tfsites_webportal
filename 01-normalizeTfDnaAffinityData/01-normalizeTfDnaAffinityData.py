import sys, getopt
import tfsites as tf

helpMessage='''01-normalizeTfDnaAffinityData.py generates a relative affinity dataset to score binding sites.
  -r --raw_data                                  Raw affinity data
  -d --dna_sequence_column                       int, (1-indexed) Column of the DNA kmers in the input file
  -a --affinity_column                           int, (1-indexed) Column of the raw affinity values in the input file
  -p --header_present                            TRUE/FALSE, Is there a header sequence in the input file?
  -b --core_binding_site_definition              IUPAC definition of the site 
  -R --plot_resolution                           Resolution of the plot (in dpi)
  -S --output_image_as_svg                       Output image as svg
  -o --output_name                               Resolution of the plot (in dpi)'''

def main(argv):
   raw_data, dna_sequence_column, affinity_column, header_present, core_binding_site_definition, plot_resolution, output_image_as_svg, output_name = '', '', '', '', '', '', '', ''
   opts, args = getopt.getopt(argv,"h:r:d:a:p:b:R:S:o:",["raw_data=", "dna_sequence_column=", "affinity_column=", "header_present=", "core_binding_site_definition=", "plot_resolution=", "output_image_as_svg=", "output_name="]) 

   # define argument results
   for opt, arg in opts:
    if opt == '-h':
         print(helpMessage)
         sys.exit()
    elif opt in ("-r", "--raw_data"):
         raw_data = arg
    elif opt in ("-d", "--dna_sequence_column"):
         dna_sequence_column = arg
    elif opt in ("-a", "--affinity_column"):
         affinity_column = arg
    elif opt in ("-p", "--header_present"):
         header_present = arg
    elif opt in ("-b", "--core_binding_site_definition"):
         core_binding_site_definition = arg
    elif opt in ("-R", "--plot_resolution"):
         plot_resolution = arg
    elif opt in ("-S", "--output_image_as_svg"):
         output_image_as_svg = arg
    elif opt in ("-o", "--output_name"):
         output_name = arg

    # error messages
   if raw_data == '': print('Must specify input affinity file'); sys.exit()
   if dna_sequence_column == '': print('Must specify which column the DNA kmers are in'); sys.exit()
   if affinity_column == '': print('Must specify which column the raw affinity values are in'); sys.exit()
   if header_present == '': print('Must specify whether a header is present'); sys.exit()
   if core_binding_site_definition == '': print('Must specify binding site definition'); sys.exit()

   # optional parameters
   if plot_resolution == '':
       plot_resolution = 200
   if output_image_as_svg == '':
       output_image_as_svg = False
   if (output_name == '') or (output_name == 'None'):
       output_name = None


   tf.normalizeTfDnaAffinityData(raw_aff_data=raw_data, 
                                 column_of_kmers=int(dna_sequence_column), 
                                 column_of_values=int(affinity_column), 
                                 header_present=header_present, 
                                 binding_site_definition=core_binding_site_definition,
                                 plot_resolution=int(plot_resolution),
                                 output_svg=output_image_as_svg,
                                 output_name=output_name)

if __name__ == "__main__":
   main(sys.argv[1:])