.. |s| unicode:: 0xA0 



.. |blklogo| image:: ./_static/logo2.png
   :width: 150px
   :align: bottom
   :alt: running logo


    
.. header::
    .. list-table::
        :class: header-box
        :align: left
        :widths: 90 10
        
        * - **Example 1 - Typical rivt doc** - v1.0.0a20 |s| |s| |s| |s|  **###Section###**
          - p. **###Page###**   

          

.. footer:: 
    .. list-table::
        :class: footer-box
        :align: left
        :widths: 50 30 20
        
        * - 2026-12-30 |s| |s| |s| **|** |s| |s| |s| R Holland        
          - **rivt**        
          - |blklogo|

.. role:: cite
   :class: citation-reference

.. role:: btext
   :class: big-text

.. role:: mtext
    :class: medium-text

.. role:: stext
    :class: small-text

.. role:: mbtext
   :class: medbold-text

.. role:: ttext
   :class: tiny-text

                  

|
|
|
|
        
.. image:: _static/logo1.png
   :width: 30%
   :align: center
   :alt: cover logo

|
|
|
|
|

.. rst-class:: center

    :mtext:`UDL Beam`

|

.. rst-class:: center

    :btext:`Example 1 - Typical rivt doc`
    
|
|
|
|
|


.. rst-class:: center

    :mtext:`Single Doc Report`

|

.. rst-class:: center

    :stext:`proj. 0001`

   

.. raw:: pdf

   PageBreak noHead


.. list-table::
    :class: header-box
    :align: left
    :widths: 80 20

    * - **Example 1 - Typical rivt doc**
      - v-1.0.0a20        

|

.. contents:: Table of Contents 
  :depth: 2

  
.. raw:: pdf
 
   PageBreak mainPage
   SetPageCounter 1



.. _[0.1.1]:

**0.1-1** | Overview and Load Effects
================================================================================ 
The rv.I() API inserts static resources including text, equations and
images. 
 
This example calculates the maximum stress and deflection in a simply
supported, uniformly loaded beam  `[0.1.1]-1`_  .  It is organized in sections with
the section title provided in the API header. 
 
When cell labels are inserted with ctrl+alt+C (cursor in the section title),
the navigation panel to the left is populated and can be used to navigate
and incrementally run sections of the file during development. Sections can
be folded using buttons on the action bar at the bottom of the screen. 
 
The file may be published as a text, PDF or HTML doc by changing the doc
type in the Doc API - rv.D() located at the end of the file.
 

**Table 1.1**: Load Effects


============= ================================================
Equation No.    Load Combination
============= ================================================
16-1           1.4(D+F)
16-2           1.2(D+F+T) + 1.6(L+H) + 0.5(Lr or S or R)
16-3           1.2(D+F+T) + 1.6(Lr or S or R) + (f1L or 0.8W)
============= ================================================
 
Load factors are from ASCE 7-05  `[0.1.1]-2`_  . 
 
 
 


|

-------------------------



.. _[0.1.2]:

**0.1-2** | Loads and Geometry
-------------------------------------------------------------------------------- 
The rv.V() API evaluates rivt values, equations and functions. 
 
The IS assignment defines variable values with units and formatting.
Variable naming conventions use an underscore_number (subscript) to
maintain unique variables. Units with underscore signify denominators. For
a list of built-ins right click on -> stdunits .
 
When variable definitions are grouped they are formatted into a doc table.
 

**Table 2.1**: Define Unit Loads


==========  ================  =============  =====================
variable    value             [value]        description
==========  ================  =============  =====================
D_1         3.80 lbf_ft2      0.18 kPA       joists DL
D_2         2.10 lbf_ft2      0.10 kPA       plywood DL
D_3         10.00 lbf_ft2     0.48 kPA       partitions DL
D_4         3.00 kip_ft       43.78 kN_m     fixed machinery DL
L_1         40.00 lbf_ft2     1.92 kPA       ASCE7-O5 LL
b_1         10.00 inch        254.00 mm      beam width
h_1         18.00 inch        457.20 mm      beam depth
E_1         29000.00 kip_in2  199947.96 MPA  modulus of elasticity
Fb_1        20000.00 lbf_in2  137.90 MPA     allowable stress
==========  ================  =============  =====================
 
This command reads definitions from a file.
|

**Table 2.2**: Beam Geometrydata/beam1.csv

==========  ========  =========  =============
variable    value     [value]    description
==========  ========  =========  =============
spc_1       2.00 ft   0.61 m     beam spacing
spn_1       16.00 ft  4.88 m     beam span
==========  ========  =========  =============


 
This command reads and inserts an image.

.. figure:: ../rvsrc/image/beam1.png
   :width: 60%
   :align: center

   **Fig. 2.1** - Beam Diagram   
    


 
The CALC assignment evaluates equations with variables. Formatting
parameters are similar to definitions. 
 
Uniform Distributed Loads _[C]


|


**Eq. 2.1:**  Dead load [ASCE7-05 2.3.2]

.. code-block:: text 

           dl₁ = 1.2⋅(D₄ + spc₁⋅(D₁ + D₂ + D₃))

           dl₁ = 3.64 kip_ft     [dl₁] = 53.09 kN_m   | Dead load [ASCE7-05 2.3.2]

           D₃             spc₁          D₂            D₄                  D₁
           —————————————  ————————————  ————————————  ——————————————————  ————————————
           10.00 lbf_ft2  2.00 ft       2.10 lbf_ft2  3.00 kip_ft         3.80 lbf_ft2
           —————          —————         —————         —————               —————
           partitions DL  beam spacing  plywood DL    fixed machinery DL  joists DL
           —————————————  ————————————  ————————————  ——————————————————  ————————————


 


|


**Eq. 2.2:**  Live load [ASCE7-05 2.3.2]

.. code-block:: text 

           ll₁ = 1.6⋅L₁⋅spc₁

           ll₁ = 0.13 kip_ft     [ll₁] = 1.87 kN_m   | Live load [ASCE7-05 2.3.2]

           spc₁          L₁
           ————————————  —————————————
           2.00 ft       40.00 lbf_ft2
           —————         —————
           beam spacing  ASCE7-O5 LL
           ————————————  —————————————


 


|


**Eq. 2.3:**  Total load [ASCE7-05 2.3.2]

.. code-block:: text 

           ω₁ = dl₁ + ll₁

           ω₁ = 3.77 kip_ft     [ω₁] = 54.96 kN_m   | Total load [ASCE7-05 2.3.2]

           dl₁                  ll₁
           ———————————————————  ———————————————————
           3.64 kip_ft          128.00 ft·lbf_ft2
           —————                —————
           Dead load [ASCE7-05  Live load [ASCE7-05
           2.3.2]               2.3.2]
           ———————————————————  ———————————————————


 
 


|

-------------------------



.. _[0.1.3]:

**0.1-3** | Beam Response
-------------------------------------------------------------------------------- 
The FUNCTION command imports functions from a Python file and generates a
summary table.  Once imported they may be invoked in EVAL assignments using
previously defined values as arguments. In this exammple the functions
calculate section properties, moments and deflections. The function file,
(or any file), can be opened with alt+p when the cursor is in the file name.
 

**Table 3.1**: Beam functions (sectprop.py)


==========================  ============================================
Function                    Docstring
==========================  ============================================
rectmod(b, d)               section modulus of rectangle
rectinertia(b, d)           moment of inertia of rectangle
midspan_delta(ln, w, e, i)  mid-span deflection of simply supported beam
                            with UDL
==========================  ============================================

 
The EVAL assignment evaluates a function using previously defined variables.
Formatting parameters are similar to definitions. 
 


|


**Eq. 3.2:**  rectangle - S (sectprop.py)

.. code-block:: text 

           modulus₁ = rectmod(b₁, h₁)

           modulus₁ = 540.00 in3     [modulus₁] = 8849.01 cm3   | rectangle - S (sectprop.py)

           b₁          h₁
           ——————————  ——————————
           10.00 inch  18.00 inch
           —————       —————
           beam width  beam depth
           ——————————  ——————————


 


|


**Eq. 3.3:**  rectangle - I (sectprop.py)

.. code-block:: text 

           inertia₁ = rectinertia(b₁, h₁)

           inertia₁ = 4860.0 in4     [inertia₁] = 202288.5 cm4   | rectangle - I (sectprop.py)

           b₁          h₁
           ——————————  ——————————
           10.0 inch   18.0 inch
           —————       —————
           beam width  beam depth
           ——————————  ——————————


 

.. list-table::
    :widths: 46 54
    :header-rows: 0

    * - .. figure:: ../rvsrc/image/ss-beam2.png
          :width: 100%

          **Fig. 3.1 -** Moment diagram 
      - .. figure:: ../rvsrc/image/ss-beam1.png
          :width: 100%
            
          **Fig. 3.2 -** Deflection diagram 

                     

 

|

**Eq.3.4:**  

.. code-block:: text 

                M₁
           σ₁ = ──
                S₁




 
The following equations calculate, evaluate and compare values.
 
Maximum bending _[B]


|


**Eq. 3.4:**  Mid-span UDL moment

.. code-block:: text 

                       2
                ω₁⋅spn₁ 
           m₁ = ────────
                   8    

           m₁ = 120.52 ftkips     [m₁] = 163.40 mkN   | Mid-span UDL moment

           spn₁       ω₁
           —————————  ————————————————————
           16.00 ft   3.77 kip_ft
           —————      —————
           beam span  Total load [ASCE7-05
           -          2.3.2]
           —————————  ————————————————————




|


**Eq. 3.5:**  Bending stress

.. code-block:: text 

                    m₁   
           fb₁ = ────────
                 modulus₁

           fb₁ = 2678.2 lbf_in2     [fb₁] = 18.5 MPA   | Bending stress

           m₁                   modulus₁
           ———————————————————  —————————————
           120.5 ft2·kip_ft     540.0 inch3
           —————                —————
           Mid-span UDL moment  rectangle - S
           -                    (sectprop.py)
           ———————————————————  —————————————


 
Comparison assignments evaluate to true or false and provide corresponding
output text. For the comparison operator help file open [ compare ].
 
Check stress ratio _[B]    

|
|

**Eq.3.7:** Stress ratio

.. code-block:: text 

  ▮ fb₁ < Fb₁
  ▮
  ▮ [1] fb₁       [2] Fb₁        ratio [1]/[2]    check    reference
  ▮ ————————————  —————————————  ———————————————  ———————  ————————————
  ▮ 2.68 kip_in2  20.00 kip_in2  0.13             OK       Stress ratio
  ▮ ————————————  —————————————  ———————————————  ———————  ————————————

 
Maximum deflection _[B]


|


**Eq. 3.8:**  mid-span deflection (sectprop.py)

.. code-block:: text 

           δ₁ = midspan_δ(spn₁, ω₁, E₁, inertia₁)

           δ₁ = 0.04 inch     [δ₁] = 1.00 mm   | mid-span deflection (sectprop.py)

           spn₁       E₁                ω₁                    inertia₁
           —————————  ————————————————  ————————————————————  —————————————
           16.00 ft   29000.00 kip_in2  3.77 kip_ft           4860.00 inch4
           —————      —————             —————                 —————
           beam span  modulus of        Total load [ASCE7-05  rectangle - I
           -          elasticity        2.3.2]                (sectprop.py)
           —————————  ————————————————  ————————————————————  —————————————


 
The following rv.R() API is merged. It runs a script from the rvsrc/script
folder and dynamically generates a plot that is inserted in a merged rv.I()
IMAGE command. The processing details of rv.R() are determined by the script
type. The namespace is specified in the comment headers.
 
 

.. code python
    
    
    # A script that writes a png plot file of Deflection vs. Span
    # namespace newspc
    # mergefile mid-deflect.py
    #
    spans_ft = list(range(10, 25))  # spans, ft
    w_klf = 1.0  # uniform load, kip/ft
    e_ksi = 29000.0  # modulus of elasticity, ksi (steel)
    i_in4 = 301.0  # moment of inertia, in^4
    png_file = r"*_img*\bm_deflect.png"
    deflection() # write plot 

    
 

.. figure:: ../_rvstor/img/bm_deflect.png
   :width: 65%
   :align: center

   **Fig. 3.1** - Deflection vs. Span   
    


 
 


|

-------------------------



.. _[0.1.4]:

**0.1-4** | End Notes
--------------------------------------------------------------------------------

.. _[0.1.1]-1:

 :ref:`[0.1.1]<[0.1.1]>`\-1 
    "Euler–Bernoulli beam theory", Wikipedia, Wikimedia Foundation.https://en.wikipedia.org/wiki/Euler_Bernoulli_beam_theory.[Online] [Accessed: Jun. 15, 2026].





.. _[0.1.1]-2:

 :ref:`[0.1.1]<[0.1.1]>`\-2 
    ASCE/SEI 7-05, Minimum Design Loads for Buildings and Other Structures,American Society of Civil Engineers, 2005.



