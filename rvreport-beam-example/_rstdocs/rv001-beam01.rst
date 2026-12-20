**Example 1 - rivt Doc**
================================================================================

 
.. raw:: pdf

   PageBreak

      


.. _[0.1.1]:

**0.1-1** | Summary and Loads
================================================================================
 
This rivt file example calculates the maximum stress and deflection in a
simply supported, uniformly loaded beam using E-B theory  `[0.1.1]-1`_\ . It also
serves as an annotated example of a single rivt doc with multiple sections
that is not part of a report.
 
The example illustrates the use of some of the most common API functions,
commands and tags. Further details are provided in the 
`rivt user manual <https://www.rivt.info>`_ .
 
The file may be formatted as a text, PDF or HTML doc by changing the type
parameter in the Doc API | PUBLISH | command at the end of each 
rivt file (rv.D()). Published files are found in the 
_published folder.
 


-------------------------



.. _[0.1.2]:

**0.1-2** | Load Combinations
--------------------------------------------------------------------------------
 
 
Dead and live loads effects are taken from ASCE 7-05  `[0.1.2]-2`_\ 
 

|

**Table 2.1:** Load Effects (stored: t001-1.csv) 

============= ================================================
Equation No.    Load Combination
============= ================================================
16-1           1.4(D+F)
16-2           1.2(D+F+T) + 1.6(L+H) + 0.5(Lr or S or R)
16-3           1.2(D+F+T) + 1.6(Lr or S or R) + (f1L or 0.8W)
============= ================================================

 


-------------------------



.. _[0.1.3]:

**0.1-3** | Loads and Geometry
--------------------------------------------------------------------------------
 
Successive value definitions are formatted as a table. Variable values are
defined with the define operator. The line tag [T] labels and numbers the
table.
 

**Table 3.1**: Define Unit Loads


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
 
The VALTABLE command reads variable values from a file in the rvsrc/data
folder. The description is the table title, followed by the max
column width. 
 
|

**Table 3.2**: Beam Geometry (beam1.csv)

==========  ========  =========  =============
variable    value     [value]    description
==========  ========  =========  =============
spc_1       2.00 ft   0.61 m     beam spacing
spn_1       16.00 ft  4.88 m     beam span
==========  ========  =========  =============


 

.. figure:: ../rvsrc/image/beam1.png
   :width: 60%
   :align: center

   **Fig. 3.1** - Beam Diagram   
    


 

.. rst-class:: align-center

**Uniform Distributed Loads**



|


**Eq. 3.1:**  Dead load [ASCE7-05 2.3.2]

.. code-block:: text 

           dl₁ = 1.2⋅(D₄ + spc₁⋅(D₁ + D₂ + D₃))

           dl₁ = 3.64 kip_ft     [dl₁] = 53.09 kN_m   | Dead load [ASCE7-05 2.3.2]

           spc₁          D₄                  D₃             D₁            D₂
           ————————————  ——————————————————  —————————————  ————————————  ————————————
           2.00 ft       3.00 kip_ft         10.00 lbf_ft2  3.80 lbf_ft2  2.10 lbf_ft2
           —————         —————               —————          —————         —————
           beam spacing  fixed machinery DL  partitions DL  joists DL     plywood DL
           ————————————  ——————————————————  —————————————  ————————————  ————————————


 


|


**Eq. 3.2:**  Live load [ASCE7-05 2.3.2]

.. code-block:: text 

           ll₁ = 1.6⋅L₁⋅spc₁

           ll₁ = 0.13 kip_ft     [ll₁] = 1.87 kN_m   | Live load [ASCE7-05 2.3.2]

           L₁             spc₁
           —————————————  ————————————
           40.00 lbf_ft2  2.00 ft
           —————          —————
           ASCE7-O5 LL    beam spacing
           —————————————  ————————————


 


|


**Eq. 3.3:**  Total load [ASCE7-05 2.3.2]

.. code-block:: text 

           ω₁ = dl₁ + ll₁

           ω₁ = 3.77 kip_ft     [ω₁] = 54.96 kN_m   | Total load [ASCE7-05 2.3.2]

           ll₁                  dl₁
           ———————————————————  ———————————————————
           128.00 ft·lbf_ft2    3.64 kip_ft
           —————                —————
           Live load [ASCE7-05  Dead load [ASCE7-05
           2.3.2]               2.3.2]
           ———————————————————  ———————————————————


 


-------------------------



.. _[0.1.4]:

**0.1-4** | Beam Response
--------------------------------------------------------------------------------
 
The following lines import the beam geometry from an external file, 
calculate section properties from imported functions and calculate 
the maximum moment, bending stress and mid-span deflection. 
 

**Table 4.1**: Beam functions (sectprop.py)


==========================  ============================================
Function                    Docstring
==========================  ============================================
rectsect(b, d)              section modulus of rectangle
rectinertia(b, d)           moment of inertia of rectangle
midspan_delta(ln, w, e, i)  mid-span deflection of simply supported beam
                            with UDL
==========================  ============================================

 


|


**Eq. 4.2:**  rectangle - S (sectprop.py)

.. code-block:: text 

           section₁ = rectsect(b₁, h₁)

           section₁ = 540.00 in3     [section₁] = 8849.01 cm3   | rectangle - S (sectprop.py)

           b₁          h₁
           ——————————  ——————————
           10.00 inch  18.00 inch
           —————       —————
           beam width  beam depth
           ——————————  ——————————


 


|


**Eq. 4.3:**  rectangle - I (sectprop.py)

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

          **Fig. 4.1 -** Moment diagram 
      - .. figure:: ../rvsrc/image/ss-beam1.png
          :width: 100%
            
          **Fig. 4.2 -** Deflection diagram 

                     

 
**Maximum bending stress formula**


 

|

**Eq.4.4:**  

.. code-block:: text 

                M₁
           σ₁ = ──
                S₁




 


|


**Eq. 4.4:**  Mid-span UDL moment

.. code-block:: text 

                       2
                ω₁⋅spn₁ 
           m₁ = ────────
                   8    

           m₁ = 120.52 ftkips     [m₁] = 163.40 mkN   | Mid-span UDL moment

           ω₁                    spn₁
           ————————————————————  —————————
           3.77 kip_ft           16.00 ft
           —————                 —————
           Total load [ASCE7-05  beam span
           2.3.2]                -
           ————————————————————  —————————


 


|


**Eq. 4.5:**  Bending stress

.. code-block:: text 

                    m₁   
           fb₁ = ────────
                 section₁

           fb₁ = 2678.2 lbf_in2     [fb₁] = 18.5 MPA   | Bending stress

           m₁                   section₁
           ———————————————————  —————————————
           120.5 ft2·kip_ft     540.0 inch3
           —————                —————
           Mid-span UDL moment  rectangle - S
           -                    (sectprop.py)
           ———————————————————  —————————————


 

|
|

**Eq.4.7:** Stress ratio

.. code-block:: text 

  ▮ fb₁ < Fb₁
  ▮
  ▮ [1] fb₁       [2] Fb₁        ratio [1]/[2]    check    reference
  ▮ ————————————  —————————————  ———————————————  ———————  ————————————
  ▮ 2.68 kip_in2  20.00 kip_in2  0.13             OK       Stress ratio
  ▮ ————————————  —————————————  ———————————————  ———————  ————————————

 


|


**Eq. 4.8:**  mid-span deflection (sectprop.py)

.. code-block:: text 

           δ₁ = midspan_δ(spn₁, ω₁, E₁, inertia₁)

           δ₁ = 0.04 inch     [δ₁] = 1.00 mm   | mid-span deflection (sectprop.py)

           E₁                inertia₁       spn₁       ω₁
           ————————————————  —————————————  —————————  ————————————————————
           29000.00 kip_in2  4860.00 inch4  16.00 ft   3.77 kip_ft
           —————             —————          —————      —————
           modulus of        rectangle - I  beam span  Total load [ASCE7-05
           elasticity        (sectprop.py)  -          2.3.2]
           ————————————————  —————————————  —————————  ————————————————————


 

------------------------------


.. _[0.1.1]-1:

 `[0.1.1]`_\-1 
    "Euler–Bernoulli beam theory", Wikipedia, Wikimedia Foundation. [Online].https://en.wikipedia.org/wiki/Euler_Bernoulli_beam_theory.[Accessed: Jun. 15, 2026].





.. _[0.1.2]-2:

 `[0.1.2]`_\-2 
    ASCE/SEI 7-05, Minimum Design Loads for Buildings and Other Structures,American Society of Civil Engineers, 2005.




 
