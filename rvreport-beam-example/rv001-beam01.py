#! python3
"""This rivt report example covers publishing a report with a single rivt file.
See the tutorial at https://www.rivt.info for additional information (use
ctrl+leftclick to navigate links)

1. This example illustrates:
    - APIs: rv.R(), rv.I(), rv.V(), rv.D()
    - rivt commands and tags
    - Run API - executes scripts
    - Insert API - inserts static text and images
    - Values API - evalates rivt variables, equations and functions
    - Doc API - formats and publishes the rivt doc
    - Non-printing comments
    - rivt Help - with cursor in markup press alt-p or right click and Open File Under Cursor)
    - Navigation - section folding and runtime cells (ctrl-alt-c)
    - Images and tables
    - Url links and footnotes
    - Metadata and publishing

Examples that illustrate additional features and tools may be downloaded at
http://openModels.engineering:

2. rivt-example-02 covers rv.T() tasks and reports from multiple docs

3. rivt-example-03 covers the use of rivt handbooks

4. rivt-example-04 covers the use of rivt tools
"""

import rivtlib.rvapi as rv

# A rivt file is a .py file beginning with the rivtlib import statement.
# It is followed by comment settings where they differ from (defaults).
# rv set_width = 80  ; character width of text output (80)
# rv no_tag = true ; if false, the API type is added to the section number (true)
# rv private = true ; if false, default section heading changed to public (true)
# rivt API methods follow in any order or frequency with a single rv.D() method
# at the end that generates a publication.


# %% rv.I("""Overview
rv.I("""Overview

    The rv.I() API inserts static resources including text, equations and
    images. 

    This example calculates the maximum stress and deflection in a simply
    supported, uniformly loaded beam _[N] .  It is organized in sections with
    the section title provided in the API header. When cell labels are inserted
    with ctrl+alt+C (cursor in the section title), the navigation panel to the
    left can be used to navigate and run specific sections of the file during
    development. Sections can also be folded for overview and navigation using
    buttons on the action bar at the bottom of the screen.  
    
    The file may be published as a text, PDF or HTML doc by changing the doc
    type in the Doc API - rv.D() located at the end of the file (see navigation
    panel).

    ## rivt provides interactive help. With the cursor on a rivt markup word 
    ## pressing alt-P or right click and "Open file under cursor" provides a 
    ## Command Pallet option to open the specific rivt help file.
    ## Any file name in a command or a reference in brackets [ ref ] can be 
    ## opened this way. Note that comment lines with double hashes do not 
    ## appear in the doc. 
    
    """)

# %% rv.I("""Load Effects
rv.I("""Load Effects 

    Load factors from ASCE 7-05 are used in the calculation _[N] . 

    _[[TABLE]]  Load Factors
    ============= ================================================
    Equation No.    Load Combination
    ============= ================================================
    16-1           1.4(D+F)
    16-2           1.2(D+F+T) + 1.6(L+H) + 0.5(Lr or S or R)
    16-3           1.2(D+F+T) + 1.6(Lr or S or R) + (f1L or 0.8W)
    ============= ================================================
    _[[END]]

""")

# %% rv.V("""Loads and Geometry
rv.V("""Loads and Geometry 
    
    The rv.V() API evaluates rivt values, equations and functions. 
    
    The IS assignment defines variable values with units and formatting.
    Variable naming conventions use an underscore_number (subscript) to
    maintain unique variables. Units with underscore signify denominators. For
    built-in units click on [ units ]. 
    
    When definitions are grouped they are formatted to a table in the doc. 

    Define Unit Loads _[T]
    D_1 [IS] 3.8 * lbf_ft2 | lbf_ft2, kPA, 2 | joists DL         
    D_2 [IS] 2.1 * lbf_ft2 | lbf_ft2, kPA, 2 | plywood DL          
    D_3 [IS] 10.0 * lbf_ft2 | lbf_ft2, kPA, 2 | partitions DL       
    D_4 [IS] 2 * 1.5 * kip_ft | kip_ft, kN_m, 2 | fixed machinery DL
    L_1 [IS] 40 * lbf_ft2 | lbf_ft2, kPA, 2 | ASCE7-O5 LL
    b_1 [IS] 10 * inch | inch, mm, 2 | beam width
    h_1 [IS] 18 * inch | inch, mm, 2 | beam depth
    E_1 [IS] 29000 * kip_in2 | kip_in2, MPA, 2 | modulus of elasticity
    Fb_1 [IS] 20000 * lbf_in2 | lbf_in2, MPA, 2 | allowable stress   
    
    """)


rv.V("""Beam
    This command reads definitions from a file.
    | VALTABLE | data/beam1.csv | Beam Geometry, all, num

    This command reads and inserts an image.
    | IMAGE | image/beam1.png | Beam Diagram, 60, num, --

    The CALC assignment evaluates equations with variables. Formatting
    parameters are similar to definitions. 

    Uniform Distributed Loads _[C]
    dl_1 [CALC] 1.2 * (spc_1 * (D_1 + D_2 + D_3) + D_4) | kip_ft, kN_m, 2 | Dead load [ASCE7-05 2.3.2]

    ll_1 [CALC] 1.6 * spc_1 * L_1 | kip_ft, kN_m, 2 | Live load [ASCE7-05 2.3.2]
    
    omega_1 [CALC] dl_1 + ll_1 | kip_ft, kN_m, 2 | Total load [ASCE7-05 2.3.2]
    
    """)

# %% rv.V("""Beam Response
rv.V("""Beam Response

    The FUNCTION command imports one or more functions from a Python file.  Once
    imported they may be invoked in EVAL assignments using previously defined
    values as arguments. In this exammple the functions calculate section
    properties, moments and deflections. The function file, like any file, can
    be opened with alt+p when the cursor is in the file name.
    
    | FUNCTION | sectprop.py | Beam functions

    The EVAL assignment evaluates a function using previously defined variables.
    Formatting parameters are similar to definitions. 

    modulus_1 [EVAL] rectmod(b_1, h_1) | in3, cm3, 2 | rectangle - S (sectprop.py)

    inertia_1 [EVAL] rectinertia(b_1, h_1) | in4, cm4, 1 | rectangle - I (sectprop.py)
    
    | IMAGE2 | ss-beam2.png, ss-beam1.png | Moment diagram, Deflection diagram, 46, 54, num, num
    
    σ1 = M1 / S1 _[M]  

    The following equations calculate, evaluate and compare values.

    Maximum bending _[B]
    m_1 [CALC] omega_1 * spn_1**2 / 8 | ftkips, mkN, 2 | Mid-span UDL moment 
    fb_1 [CALC] m_1 / modulus_1 | lbf_in2, MPA, 1 | Bending stress 

    Comparison assignments evaluate to true or false and provide corresponding
    output text. For the comparison operator help file open [ compare ].

    Check stress ratio _[B]    
    fb_1 [<] Fb_1 | kip_in2, 2, OK, >>> NOT OK | Stress ratio 

    Maximum deflection _[B]
    delta_1 [EVAL] midspan_delta(spn_1, omega_1, E_1, inertia_1) | inch, mm, 2 | mid-span deflection (sectprop.py)

    """)

# %% rv.R("""Beam Functions
rv.R("""Beam Geometry

    The rv.R() API runs scripts. Short scripts can be defined using inline
    blocks. Longer programs are read from files stored in the rvsrc/scripts
    folder using the SCRIPT command.

    _[[SCRIPT]] PYTHON


    _[[END]] 
    
    
    _[[ENDNOTES]]
    "Euler–Bernoulli beam theory", Wikipedia, Wikimedia Foundation. [Online].
    https://en.wikipedia.org/wiki/Euler_Bernoulli_beam_theory. 
    [Accessed: Jun. 15, 2026].

    ASCE/SEI 7-05, Minimum Design Loads for Buildings and Other Structures,
    American Society of Civil Engineers, 2005.
    _[[END]]
    
    """)

# %% rv.D("""Publish Doc
rv.D("""Publish Doc 
    
     The rv.D() Doc API is included at the end of a rivt file. It includes the
    |PUBLISH| command which specifies the publication type as txt or text, pdf
    or html. Files are written to sub-folders of the _published folder. 
    
    A text version of the doc or report is always written to the rivt- project
    and _rvpublic- folders as a README.txt file - displayed and searchable on
    the first page of a GitHub repo.
    
    | PUBLISH | Example 1 - rivt Doc | html
    
    The [[METADATA]] block provides file and formatting data.  Parameters are
    separated with semi-colons and options with commas.

    _[[METADATA]] 
    [doc]
    ;----------------------- file metadata
    authors = R Holland
    version = 1.0.0a17
    repo = https://github.com/rivt-info/rivt-example-01
    cloud = https://github.com/rivt-info/rivt-example-01
    license = https://opensource.org/license/mit/
    [layout]
    ;----------------------- TOC levels
    ;----- 1: doc and division titles   2: add section labels
    toc_level = 2
    ;----------------------- cover and runner page labels and logos
    ;----- add logo files to rvsrc/img folder, size is % page width
    subtitle =  UDL Beam
    copyright = --
    client = Single Doc Report
    coverpage = true
    coverlogo_size = 30
    coverlogo = logo1.png
    runninglogo = logo2.png
    runninglogo_size = 150
    runninglabel = rivt
    project_ref = proj. 0001
    ;------------------------ PDF settings
    ;----- colors: black, gray, red, blue, green, brown, maroon, olive, cyan
    pdf_link_color = brown
    pdf_link_underline = false
    pdf_pagesize = letter ; letter, legal, A4    
    pdf_margins = 1in, 1in, 1in, 1in ; top, right, bottom, left
    pdf_page = false ; if true, start sections on new page 
    [process]
    ;-----------------------------------------
    doc_verbose = true; if false minmize output during doc processing
    auto_cfg = true; if false, config files are not overwritten by rivt
    _[[END]]    
    
    """)
