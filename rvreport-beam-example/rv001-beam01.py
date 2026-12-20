#! python3
"""This is a rivt report example that uses a single rivt file (see the
tutorial at https://www.rivt.info ). Use ctrl+click to navigate links.

This example illustrates:
    - Four APIs: rv.R(), rv.I(), rv.V(), rv.D() (Run, Insert,  Values, Doc)
    - Non-printing API comments
    - Markup help (place cursor in markup and hit alt-p and enter)
    - Footnotes
    - Navigation- runtime cell creation (Ctrl-Alt-C) and section folding
    - Url links
    - Image and Table commands
    - Line and block tags
    - Variables, Equations, and Functions
    - Metadata and Publishing

Additional examples may be downloaded at http://openModels.engineering. They
include:

rivt-example-02 (multiple rivt files)
    In addition to Example 1 this also convers, handbooks, scripts.

rivt-example-03 (demonstrates handbooks)
    In addition to Example 1 this also convers, handbooks, scripts.

rivt-example-04 (demonstrates tools)
    In addition to Example 1 this also convers, handbooks, scripts.
"""

# A rivt file is a .py file that always starts with the following import
# statement followed by comment settings if needed.  They are only needed
# if settings are different from the defaults shown below in parenthesis.

import rivtlib.rvapi as rv

# rv set_width = 80  ; character width of text output (80)
# rv no_tag = true ; if false, the API type is added to the section number (true)
# rv private = true ; if false, default section heading changed to public (private)

# %% rv.I("""Summary and Loads
rv.I("""Summary and Loads

    ## Indented comments with double hashes will not appear in the doc.
    ## For rivt help place the cursor in a markup and hit alt-p. 
    ## Select the entry in the Command Pallete and hit enter - the help file
    ## is generally the first selection. Alternatively, right click in
    ## the rivt markup and select "Open file under cursor". 

    The following example file calculates the maximum stress and deflection in a
    simply supported, uniformly loaded beam using E-B theory _[N] . Its purpose
    is to illustrate the use of some of the most common rivt markup syntax. The
    file may be published as a text, PDF or HTML doc by changing the doc type
    in the Doc API - rv.D(), located at the end of the file.

    The rv.I() API inserts static resources including text, equations and
    images. 

    Dead and live loads effects are taken from ASCE 7-05 _[N]

    _[[TABLE]]  Load Effects 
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
    
    The rv.V() API calculates values. 
    
    The IS assignment defines variable values used in subsequent equations.
    Variable name conventions include underscore-number for subscripting.
    This helps maintain unique values. Unit input conventions include underscore
    for division.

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
    

    This command reads additional definitions from a file.
    | VALTABLE | *rvsrc/beam1.csv | Beam Geometry, all, num

    This command inserts an image.
    | IMAGE | *rvsrc/beam1.png | Beam Diagram, 60, num, --

    The CALC assignment evaluates equations with multiple variables. Formatting
    parameters are similar to definitions. 

    Uniform Distributed Loads _[C]
    dl_1 [CALC] 1.2 * (spc_1 * (D_1 + D_2 + D_3) + D_4) | kip_ft, kN_m, 2 | Dead load [ASCE7-05 2.3.2]

    ll_1 [CALC] 1.6 * spc_1 * L_1 | kip_ft, kN_m, 2 | Live load [ASCE7-05 2.3.2]
    
    omega_1 [CALC] dl_1 + ll_1 | kip_ft, kN_m, 2 | Total load [ASCE7-05 2.3.2]
    
    """)

# %% rv.R("""Beam Functions
rv.R("""Beam Functions 

    The rv.R() API processes scripts and functions. Short scripts and functions
    can be defined using blocks. Longer programs are read from files stored in
    rvsrc/scripts. The following command imports functions that calculate
    section properties, moments and deflections. They are used in subsequent
    sections.

    | FUNCTIONS | sectprop.py | Beam functions

    """)

# %% rv.V("""Beam Response
rv.V("""Beam Response

    The EVAL assignment evaluates a function using previously defined arguments.
    Formatting parameters are similar to definitions. 

    section_1 [EVAL] rectsect(b_1, h_1) | in3, cm3, 2 | rectangle - S (sectprop.py)

    inertia_1 [EVAL] rectinertia(b_1, h_1) | in4, cm4, 1 | rectangle - I (sectprop.py)
    
    | IMAGE2 | ss-beam2.png, ss-beam1.png | Moment diagram, Deflection diagram, 46, 54, num, num
    
    σ1 = M1 / S1 _[M]  

    The following equations calculate, evaluate and compare values.

    Maximum bending _[B]
    m_1 [CALC] omega_1 * spn_1**2 / 8 | ftkips, mkN, 2 | Mid-span UDL moment 
    fb_1 [CALC] m_1 / section_1 | lbf_in2, MPA, 1 | Bending stress 


    Comparison assignments evaluate to true or false and provide corresponding
    output text.
    fb_1 [<] Fb_1 | kip_in2, 2, OK, >>> NOT OK | Stress ratio 

    Maximum deflection _[B]
    delta_1 [EVAL] midspan_delta(spn_1, omega_1, E_1, inertia_1) | inch, mm, 2 | mid-span deflection (sectprop.py)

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
