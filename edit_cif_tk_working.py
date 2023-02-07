#import Tk in the 'recomended' way and import ttk for themed widgets
from tkinter import *
from tkinter import ttk
from tkinter.filedialog import askopenfilename, askdirectory, asksaveasfilename
import os
import re

def Set_Entry(*args):
    try:
        print(color.get(), habit.get(), min_size.get(), 
              mid_size.get(), max_size.get())
    except ValueError:
        pass        

def Get_Cif_Name():
    file_in = askopenfilename(title="Select a preliminary CIF ",
                                             filetypes=[("CIF file", "*.cif")])
    label_text = os.path.basename(file_in)
    ttk.Label(mainframe, text=label_text).grid(column=1, row=8, sticky=W)        
    
    cif_in.set(file_in)
    
    with open(file_in, 'r') as f:
        cif_contents = f.read()
        cif_contents = cif_contents.replace('_chemical_formula_sum\n','_chemical_formula_sum')
        m = re.search('_chemical_formula_sum(.*)', str(cif_contents) )
        if m:
            print(m.groups()[0])
            chem_formula.set(m.groups()[0] )
        
        f.close()
    
    ttk.Label(mainframe, text=chem_formula.get().replace("'",'')
              ).grid(column=1, row=7, sticky=W)        

def Get_Pcf_Name():
    file_in = askopenfilename(title="Select a PCF file",
                                             filetypes=[("PCF file", "*.pcf")])
    label_text = os.path.basename(file_in)
    ttk.Label(mainframe, text=label_text).grid(column=1, row=9, sticky=W)        
    
    pcf_in.set(file_in)

def Get_Abs_Name():
    file_in = askopenfilename(title="Select a Sadabs file ",
                                             filetypes=[("ABS file", "*.abs")])
    label_text = os.path.basename(file_in)
    ttk.Label(mainframe, text=label_text).grid(column=1, row=10, sticky=W)        
    
    abs_in.set(file_in)
    
def Finish_Cif():
    root.destroy()

def pcf_read(pcf_file):

    with open(pcf_file, 'r') as f:
        pcf_content = f.read()

        for line in pcf_content.split('\n'):
            m = re.search('_cell_measurement_reflns_used([ 0-9]*)', line)
            if m:
                ref_used = m.groups()[0].replace(' ', '')

            m = re.search('_cell_measurement_theta_min([ 0-9.0-9]*)', line)
            if m:
                theta_min = m.groups()[0].replace(' ', '')

            m = re.search('_cell_measurement_theta_max([ 0-9.0-9]*)', line)
            if m:
                theta_max = m.groups()[0].replace(' ', '')

            m = re.search("_diffrn_measurement_method([ ' \a-z']*)", line)
            if m:
                meas_method = m.groups()[0].replace('  ', '')

        f.close()

        return ref_used, theta_min, theta_max, meas_method


def abs_read(abs_file):

    with open(abs_file, 'r') as f:
        abs_content = f.read().split('..')

        sadabs_version_pattern = 'SADABS-([0-9/0-9]*)'

        min_max_pattern = (
            'Estimated minimum and maximum transmission:([0-9.0-9 0-9.0-9]*)'
        )

        reference_pattern = (
            'Reference: ([a-zA-Z, -a-zA-Z]*)Equivalent'
        )

        for line in abs_content:

            m = re.search(sadabs_version_pattern, line)
            if m:
                sadabs_version = m.groups()[0]

            m = re.search(min_max_pattern, line)
            if m:
                min_max = m.groups()[0]

        m = re.search(reference_pattern, str(abs_content), re.MULTILINE | re.DOTALL)
        
        if m: 
            sad_ref = m.groups()[0].split("\\n\\n")[0]
        f.close()
        
        min_transmission = min_max.split()[0]
        max_transmission = min_max.split()[1]

        return sadabs_version, min_transmission, max_transmission, sad_ref
# End function section


root = Tk() # setting up main window
root.title("Enter the crystal details") #setting main window title
#creat a frame widget which will hold our content
mainframe = ttk.Frame(root, padding="12 12 12 12")
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
root.columnconfigure(0, weight=1) #fits it fully to resized windows
root.rowconfigure(0, weight=1)
       
# creating our widgets and its size and position
color = StringVar()
color_entry = ttk.Combobox(mainframe, width=14, textvariable=color)
color_entry.grid(column=1, row=1, sticky=(W, E))
color_entry['values'] = ['colorless', 'white', 'black', 'gray', 'brown',
                         'red', 'pink', 'orange', 'yellow','green',
                         'blue', 'violet']
        
habit = StringVar()
habit_entry = ttk.Entry(mainframe, width=14, textvariable=habit)
habit_entry.grid(column=1, row=2, sticky=(W, E))

min_size = StringVar()
min_size_entry = ttk.Entry(mainframe, width=14, textvariable=min_size)
min_size_entry.grid(column=1, row=3, sticky=(W, E))

mid_size = StringVar()
mid_size_entry = ttk.Entry(mainframe, width=14, textvariable=mid_size)
mid_size_entry.grid(column=1, row=4, sticky=(W, E))

max_size = StringVar()
max_size_entry = ttk.Entry(mainframe, width=14, textvariable=max_size)
max_size_entry.grid(column=1, row=5, sticky=(W, E))

moeity_formula = StringVar()
moeity_formula_entry = ttk.Entry(mainframe, width=14, textvariable=moeity_formula)
moeity_formula_entry.grid(column=1, row=6, sticky=(W, E))

chem_formula = StringVar()
cif_in = StringVar()
pcf_in = StringVar()
abs_in = StringVar()

# create the other widgets and place them (labels and buttons)
# the textvariable=  is important because it auto updates when the widget entry gets changed
#ttk.Label(mainframe, textvariable=color).grid(column=2, row=1, sticky=(W, E))
#ttk.Label(mainframe, textvariable=habit).grid(column=2, row=2, sticky=(W, E))
#ttk.Label(mainframe, textvariable=min_size).grid(column=2, row=3, sticky=(W, E))
#ttk.Label(mainframe, textvariable=mid_size).grid(column=2, row=4, sticky=(W, E))
#ttk.Label(mainframe, textvariable=max_size).grid(column=2, row=5, sticky=(W, E))

ttk.Label(mainframe, text="Crystal color").grid(column=3, row=1, sticky=W)
ttk.Label(mainframe, text="Crystal shape description").grid(column=3, row=2, sticky=W)
ttk.Label(mainframe, text="Min. Size (micron)").grid(column=3, row=3, sticky=W)
ttk.Label(mainframe, text="Mid Size (micron)").grid(column=3, row=4, sticky=W)
ttk.Label(mainframe, text="Max. size (micron)").grid(column=3, row=5, sticky=W)
ttk.Label(mainframe, text="Moeity Formula").grid(column=3, row=6, sticky=W)
ttk.Label(mainframe, text="Chemical Formula").grid(column=3, row=7, sticky=W)

ttk.Button(mainframe, text="Okay", command=Set_Entry).grid(column=6, row=7, sticky=W)        
ttk.Button(mainframe, text="Open CIF", command= Get_Cif_Name).grid(column=6, row=8, sticky=W)        
ttk.Button(mainframe, text="Open PCF", command= Get_Pcf_Name).grid(column=6, row=9, sticky=W)        
ttk.Button(mainframe, text="Open ABS", command= Get_Abs_Name).grid(column=6, row=10, sticky=W)        
ttk.Button(mainframe, text="Make Final Cif", command= Finish_Cif).grid(column=6, row=11, sticky=W)        

# add padding to look cleaner
for child in mainframe.winfo_children(): 
    child.grid_configure(padx=5, pady=5)
# tells Tk that if a user presses the Return key (Enter on Windows), it should call our calculate routine, the same as if they pressed the Calculate button.
root.bind("<Return>", Set_Entry )

root.mainloop()

print(color.get())
print(habit.get())
print(min_size.get())
print(mid_size.get())
print(max_size.get())
print(os.path.basename(cif_in.get()))
print(os.path.basename(pcf_in.get()))
print(os.path.basename(abs_in.get()))

# Need to combined these
pcf_file = pcf_in.get()
abs_file = abs_in.get()
cif_file_in = cif_in.get()
# For testing purposes we just specify them here for now 

sadabs_version, min_transmission, max_transmission, sad_ref = abs_read(
    abs_file)
ref_used, theta_min, theta_max, meas_method = pcf_read(pcf_file)
cif_out = []

cif_out_name = os.path.join(os.path.dirname(cif_file_in), 
                            ('FINAL_' + os.path.basename(cif_file_in)))


with open(cif_out_name, 'w') as ff:
    ff.close()

with open(cif_file_in, 'r') as f:
    cif_in = f.read()
    cif_in = cif_in.replace('_chemical_formula_sum\n',
                            '_chemical_formula_sum            ')

    for line in cif_in.split('\n'):
        m = re.search('_chemical_formula_moiety', line)
        if m:
            line = line.replace("?", 
                                "'" + moeity_formula.get() + "'") 
        
        m = re.search('_exptl_crystal_description', line)
        if m:
            line = line.replace("?", "'" + habit.get() + "'")

        m = re.search('_exptl_crystal_colour', line)
        if m:
            line = line.replace("?", "'" + color.get() + "'")

        m = re.search('_exptl_crystal_size_max', line)
        if m:
            line = line.replace("?", str(
                "%.3f" % (10**-3*float(max_size.get()) ) ) )

        m = re.search('_exptl_crystal_size_mid', line)
        if m:
            line = line.replace("?", str( 
                "%.3f" % (10**-3*float(mid_size.get()) ) ) )

        m = re.search('_exptl_crystal_size_min', line)
        if m:
            line = line.replace("?", str(
                "%.3f" % (10**-3*float(min_size.get()) ) ) )
        
        m = re.search('_cell_measurement_reflns_used', line)
        if m:
            line = line.replace("?", ref_used)

        m = re.search('_cell_measurement_theta_min', line)
        if m:
            line = line.replace("?", theta_min)

        m = re.search('_cell_measurement_theta_max', line)
        if m:
            line = line.replace("?", theta_max)

        m = re.search('_diffrn_measurement_method', line)
        if m:
            line = line.replace("?", meas_method)

        # this is only if we aren't doing face indexing....
        m = re.search('_exptl_absorpt_correction_type', line)
        if m:
            line = line.replace("?", "'multi-scan'")
        # need to check what gets printed for face indexing abosrption correction
        
        m = re.search('_exptl_absorpt_correction_T_min', line)
        if m:
            line = line.replace("?", min_transmission)

        m = re.search('_exptl_absorpt_correction_T_max', line)
        if m:
            line = line.replace("?", max_transmission)

        m = re.search('_exptl_absorpt_process_details', line)
        if m:
            line = line.replace("?", '')
            if len(sad_ref.split('\\n')) == 2:
                sad_ref = sad_ref.split('\\n')
                edit_text = '\n;\n' + sad_ref[0] + '\n' + sad_ref[1] + '\n;'
            else:
                edit_text = '\n;\n' + str(sad_ref) + '\n;'
            line = line + edit_text

        m = re.search('_diffrn_measurement_device_type', line)
        if m:
            line = line.replace("?", "'apex duo with photon ii detector'")

        m = re.search('_diffrn_radiation_type([ A-Za-z\a-z]*)', line)
        if m:
            rad_type = str(m.groups()[0]).replace(' ','')
            if rad_type == "MoK\\a":
                rad_source = "'fine-focus sealed tube'"
            if rad_type == "CuK\\a":
                rad_source = "'ImuS microfocus sealed tube'"
        
        m = re.search('_diffrn_source', line)
        if m:
            line = line.replace("?", rad_source)

        cif_out.append(line)                

    f.close()
    
with open(cif_out_name, 'a') as ff:   
    for line in cif_out:
        ff.write(line)
        ff.write('\n')
    ff.close()
print('okay, your final cif is edited')
# end



