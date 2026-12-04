## General Disclaimer

##### One or more of the Following Statements may affect this Document

- This document has been reproduced from the best copy furnished by the organizational source. It is being released in the interest of making available as much information as possible.
- This document may contain data, which exceeds the sheet parameters. It was furnished in this condition by the organizational source and is the best copy available.
- This document may contain tone-on-tone or color graphs, charts and/or pictures, which have been reproduced in black and white.
- This document is paginated as submitted by the original source.
- Portions of this document are not fully legible due to the historical nature of some of the material. However, it is the best reproduction available from the original submission.

Produced by the NASA Center for Aerospace Information (CASI)

s

Q

###### NASA GENERAL WORKING PAPER NO. 10 054

###### CO J  AN

###### AERODYNAMICS OF GENERAL BODIES APPROXIMATED BY FLAT PLATES

FACILITY FORM 602

N70-3561

(ACCESSION NUMBER)

<!-- image -->

(PAGES)

26

(NASA CR OR TMX OR AD NUMBER)

<!-- image -->

<!-- image -->

01

(CODE)

(CATEGORY)

<!-- image -->

NATIONAL AERONAUTICS AND SPACE ADMINISTRATION MANNED SPACECRAFT CENTER HOUSTON, TEXAS Augyst 11, 1965

<!-- image -->

<!-- image -->

###### NASA GENERAL WORKING PAPER NO. 10 054

###### COMPUTER PROGRAM TO PREDICT THE NEWTONIAN AERODYNAMICS OF GENERAL BODIES AFPROXIMATED BY FLAT PLATES

Prepared by:

Ralpt E Ifraham

Ralph E. Graham AST, Aerodynamics Branch

<!-- image -->

Robert H. Lamb AST, Aerodynamics Branch

<!-- image -->

Paul 0. Romere AST, Aerodynamics Branch

<!-- image -->

Authorized for Distribution:

Assistant Director for Engineering and Development

<!-- image -->

NATIONAL AERONAUTICS AND SPACE ADMINISTRATION MANNED SPACECRAFT CENTER HOUSTON, TEXAS

###### CONTENTS

| Section                 |     |     |       |     |       |     |     |      |         |       |     |    |    |     |     |     |   Page |
|-------------------------|-----|-----|-------|-----|-------|-----|-----|------|---------|-------|-----|----|----|-----|-----|-----|--------|
| . . . . SUMMARY.        | .   | . . | . . . |     | . . c | . . | - - |      | . .     | . .   | . . |    | -  |     |     | -   |      1 |
|                         | .   | .   |       |     |       |     |     |      |         | . .   | .   |    |    | .   |     | .   |      1 |
| . . . INTRODUCTION      |     | . . | . . . |     | . . . | . . | .   |      | . .     |       | .   | .  | .  | . . | . . |     |        |
| . . . . . . . SYMBOLS   | .   | .   | . . . | .   | . . . | .   | . . | 2    | . . . . | . . . | .   |    | .  | .   |     | . . |      4 |
| DERIVATION OF EQUATIONS | .   |     | . . . |     | . . . | .   | . . |      | .       | .     | .   |    | .  | .   |     | .   |      7 |
| . APPLICATION OF THEORY |     |     | . .   |     | . .   | .   | .   |      | .       |       | .   |    |    |     |     |     |        |
| . . . . . EXAMPLE..     | .   | . . | . . . | .   | . . . | .   | . . |      | . .     | .     |     |    |    | .   |     | .   |      8 |
| . . . . . . APPENDIX    | .   | . . | . . . | .   | . . . | .   | . . |      | . .     | .     | .   |    |    | .   |     | .   |      9 |
|                         |     |     | .     | .   |       |     |     |      |         |       |     |    |    |     |     |     |        |
|                         | .   |     | .     | .   |       |     | .   |      |         |       |     |    |    |     |     |     |        |
| Program Description     |     |     | .     |     | . .   |     | .   | .    | . . .   | .     | .   |    |    | .   |     |     |      9 |
| . Program Input         | . . | . . | . . . | . . | . . . | .   | . . | . 10 | . .     |       |     |    |    | .   |     |     |        |

4

i

###### LIST OF TABLES

| Table                                                      | Page                                         |
|------------------------------------------------------------|----------------------------------------------|
| I                                                          | EXAMPLE OF 25° CONFIGURATION ............ 14 |
| II HYPERSONIC AERODYNAMIC COEFFICIENTS FOR GENERAL BODY... | . . . . . . . . . . :. 15                    |

###### FIGURES

|   Figure |                                                                                                                                           | Page       |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------|------------|
|        1 | . . . . . . . . . . . . . . Orientation of a unit normal vector of a flat plate segment to the principal axes and principal. planes       | . . . . 16 |
|        2 | . . . . . . . . . . . . . . Signs of the direction cosines of a unit normal directed towards the origin as a function of octant location. | . . . . 17 |
|        3 | . . . . . . . . . . . . . . . . Orientation of unit velocity vector to body axes system.                                                  | . . . . 18 |
|        4 | . . . . . . . . . Coefficient sign convention                                                                                             | . . . . 19 |
|        5 | . . . . . . . . . . . . Example configuration                                                                                             | . . . . 20 |
|        6 | Predicted aerodynamics for example configuration ..                                                                                       | 21         |

-

###### COMPUTER PROGRAM TO PREDICT THE NEWTONIAN

###### AERODYNAMICS OF GENERAL BODIES APPROXIMATED BY FLAT PLATES

By Ralph E. Graham, Robert H. Lamb, and Paul O. Romere

###### SUMMARY

Equations for computing the Newtonian aerodynamics of a body composed of flat plate segments have been derived and incorporated into a digital computer program. A complete description of the computer program is included, and the use of the program is demonstrated by predicting the Newtonian aerodynamics of an example configuration consisting of four flat plates.

###### INTRODUCTION

The hypersonic aerodynamics cf a three-dimensional shape can be

ap          a sufficient number of flat plates. The purpose of this report is to pre e  dr     n tro dymamics of a general body composed of flat plate segments and to present a digital computer program which utilizes these equations. No attempt Is t t n    t    t t  the presence of an upstream segment.

a

i

2

###### SYMBOLS

- angles between the unit normal and the X-, Y-,
- a,b,c and Z-axis, respectively
- A,B,C cosine of angles a, b, and c, respectively

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- d,e,f angles between the projection of the unit normal into the YZ plane and the Y axis, the XY lane and the X axis, and the XZ plane and the X axis respectively measured from the axis to the projection
- D reference length

Dx, Dy, Dz cosine of angles a, b, and c, respectively

<!-- formula-not-decoded -->

r

<!-- image -->

<!-- image -->

| FD         | drag force                                                                              |
|------------|-----------------------------------------------------------------------------------------|
| lift EL    | lift force                                                                              |
| Fx         | force along X-axis                                                                      |
| FY         | force along Y-axis                                                                      |
| F2         | force along Z-axis                                                                      |
| -^ i, j, k | unit coordinate vectors                                                                 |
| J,K,L      | projection of the unit normal into the XY, XZ, and ZY planes, respectively              |
| L/D        | lift-drag ratio, C_/CD                                                                  |
| Mx         | rolling moment                                                                          |
| MY         | pitching moment                                                                         |
| MZ         | yawing moment                                                                           |
| .I n n     | inward directed unit vector normal to surface                                           |
| p          | local pressure                                                                          |
| P∞         | free-stream pressure                                                                    |
| q S        | free-stream dynamic pressure area                                                       |
| V          | unit wind vector                                                                        |
| I V        |                                                                                         |
| X,Y,Z      | Cartesian body coordinate axes △X, △Y, △Z transfer distances along X-, Y-, and Z- axis, |
|            | respectively angle of attack, deg                                                       |
| a          |                                                                                         |
| β          | angle of sideslip, deg                                                                  |

η

Q

angle between unit normal and unit wind vectors, deg

angle of roll, deg

###### Subscripts:

loc

ref local area of each flat plate

reference area

###### DERIVATION OF EQUATIONS

In order to determine the Newtonian aerodynamics of a flat plate

segment, the angle η between the normal to the segment and the relative wind must be established. It has been fcund that the best way to determine this orientation is to use the angles which the normal to the segment makes in the principal planes (XY, XZ, and YZ planes). Figure l presents a unit normal vector at arbitrary angles to the principal axes and principal planes.

From a three view drawing of a flat plate segment any two of the

three angles d, e, and f may always be determined. From figure l, C B C since tan d = tan e = and tan f = then: A

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Thus, knowing any two angles, the third angle may be determined.

The vector equation of the unit normal may be written

= Dxi + Dyj+ Dzk where Dx, Dy, and Dz are the direction cosines. n n

Frn n t on  o   t  o ine

<!-- image -->

of r, and Dz the cosine of angle c. It now remains to determine angles a, b, and c knowing angles d, e, and f. Again from figure l

or

+

therefore

but since

or

also since

similarly

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

A = sin c cos e

<!-- formula-not-decoded -->

B

tan e

= sin c cos e

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Thus all the direction cosines have been determined in terms of the angles the projections of the unit normal into the three principal planes make with the principel axes. It should be noted that the above

5

relations are valid only for angles lss than or equal to 90°. If the

unit normal lies in other octants, the correct signs must be given to the cosine of angles a, b, and c. Figure 2 shows the numbering of the octants along with the proper signs for the direction cosines of a        t    .

The vector equation of the relative wind at the Euler angles of

α, β, and  to the axes system may be written af'ter inspection of figure 3.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The normal force coefficient of a flat plate is defined by New-

tonian theory as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The angle η may be found by taking the dot product between the unit normal vector and the unit velocity vector

<!-- formula-not-decoded -->

Thus Thus

cos η = Dx(-ccs α cos β) - Dy(sin α cos β sin  + sin β cos )

<!-- formula-not-decoded -->

oel  no t t         ecan be expressed as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

ref area. (See figure 4 for coefficient sign convention.) Although the CA and C of a flat plate are zero in Newtonian theory, the fiat plate

nt    efs        s.

r

and

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The moment coefficients may be written:

<!-- formula-not-decoded -->

where the signs of the transfer distances (∆X, ∆Y, and Z) are taken

as positive when the direction from the body moment reference center to the segment centroid is in the positive axis direction. The reference length is D.

###### APPLICATION OF THEORY

In applying the theory, consideration must be given to the nroblem a straight path; there is no curvature of the flow around a body. Thus,

of shading. In Newtonian theory', it is assumed that the flow travels it is possible for a body segment to partially or completely shield or shade a down stream body segment from the flow, resulting in zero force on the shielded segment. Since no provision has been made in the previous relations to account for this shading, each segment must be considered in the presence of the total body for each attitude the body makes with the wind to determine if shading cccurs.

In approximating the surface of the desired body by using flat plate segments, an important aspect to be cousidered is the local curvature of the surface. If the direction of the normal to the given surface segment to be replaced by a flat plate varies a great deal then the aerodynamics can be very incorrect. One example of the former is an attempt to replace a spherical segment by pie-shaped flat plates. The direction of the normal to the spherical segment pie-shaped wedge varies considerably across the shape. The unit normal for the flat plate wedge yields a poor approximation to the actual aerodynamics. The correct ap t t o    t t  t t no large change in Lormal direction will occur.

###### EXAMPLE

An example configuration consisting of four flat plates is pre-

sented in figure 5 to demonstrate the program's use. Included in the figure are the unit normal projections for one of the flat plate segments to illustrate the methods of measuring the angles d, e, and f, The predicted aerodynamics of the example configuration are presented in figure 6.

-'

## APPENDIX

###### Program Description

The method set forth on the previous pages has been programed for a digital computer so that the Newtonian aerodynamics of a flat plate or a group of flat plates which approximate a general configuration may be computed. The shading or flow - see boundary due to Newtonian theory is calculated internally by the program. This is accomplished by testing the value of cos η for each flat plate. If this quantity is zero or negative, the coefficients for this flat plate are set equal to zero since the plate is shaded. Shading caused by upstream portions of the body must be handled externally to the program; that is, the section of the body which would be shaded by a protuberance is not read into the program. It should be noted that as either a, β, or  change, this shading effect will be different.

For the convenience of the user, several options or unique features are provided and are as follcws:

- l The user may either obtain the aerodynamics for each flat plate as well as for the total vehicle or may obtain the aerodynamics of only the total vehicle.
2. The user may vary the angles of attack, sideslip, or roll with-
- cut restriction. There is no limit to the number of combinations that may be used.
3. The user may make configuration changes to the configuration
- without having to run a new case. An example of such a feature would be a configuration having flaps. The configuration could be run with one deflection through α, β,  combinations; then the flap could be deflected to a new angle and the resulting configuration could be run back through all the same a, β,  combinations.
4. The program also calculates six component derivatives with
- re     er     er α or β 1° and assui. linearity.
5. If the vehicle is symmetrical about the XZ plane and is at zero angles of sideslip and roll, only half of the vehicle need be read in. The program will calculate values for the total vehicle.

###### Program Input

The following is a detailed description of the input cards and the options that may be used. Presented in table I is an example case

of input for the configuration presented in figure 5.

###### Step l Title card

This is a hollerith card which may contain from l to 50 characters

which describe the configuration being run.

Step 2 SREF, DX.. . .Format 2Fl0.0

SREF = Reference area of configuration DX = Reference length of configuration

Step 3 STPCO. ..Format Fl0.0

STPCO = Pressure coefficient

Step 4J,JS,JL,JA,JB.. ...Format 514

J = Total number of flat plate segments

JS Allows segment printout if l Allows only total configuration printout if 0

JL = Number of configuration changes desired

JA = Number of cards contained in step 6

JB If l, it is a symmetrical body and only half of the configuration is read in,but the total aerodynamics are calculated If blank, total body is read in

NOTE: If JB is set equal to 1, β and  must equal 0

###### Step 5

| E(1)D(1)F(1)X(1)Y(1)Z(1)SLOC(1)KK(1)   |        |
|----------------------------------------|--------|
| E(J)D(J)F(J)x(J)Y(J)z(J)SLOC(J)        | KKK(J) |

- E(I) - Angle measured in the XY plane from the X axis toward the Y axis
- D(I) - Angle measured in the YZ plane from the Y axis toward the Z axis

I

- F(I) - Angle measured in the XZ plane from the X axis toward the Z axis
- X(I) - X transfer distance
- Y(I) - Y transrer distance
- Z(I) - Z transfer distance

NOTE:  The sign of the transfer distance is taken as positive

when the direction from the body moment reference center to the segment centroid is in the positive axis direction

- SLOC(I) - Local reference area of the segment
- KKK(I) - This is the value of the octant in which the unit
- normal lies and ranges from l - 8.

The following should be noted:

1. Angles E(I), D(I), and F(I) must be between 0° and 90°. It should be roted that only 2 of the 3 angles are needed. If one cannot be determined, set that angle equal to 400.0° and the program will calculate the value internally.
2. Format - (7F10.0;I2)
3. The octant of the unit normal may be defined as follows:

Octant = l if uni'. normal lies in +X, +Y, +Z

Octant = 2 if unit normal lies in -X, +Y, +Z

Octant = 3 if upit normal lies in -X, -Y, +Z

Octant = 4 if unt normal lies in +X, -Y, +Z

Octant = 5 if unit normal lies in +X, +Y, -Z

Octant = 6 if unit normal lies in -X, +Y, -Z

Octant = 7 if unit normal lies in -X, -Y, -Z

Octant = 8 if unit normal lies in +X, -Y, -Z

Step 6 ALPHT, BETAT, PHIT ....

., Format 3Fl0.0

ALPHT = α at which aerodynamics are desired

BETAT = β at which aerodynamics are desired

PHIT =  at which aerodynamics are desired

It should be noted that each card counts as one toward calculating

JA in step 4.

If JL equals zero, this ends the input; however, if JL has a value,

the following steps are needed:

Step 7 KK, Jl, J2, J3, J4, J5, J6 ... . . . . . Format 7I4

KK equals 0 if only six or less segments are being changed equals l if more than six segments are being changed

Jl - identification number of first segment being changed

J2 - identification number of second segment being changed

J3 - identification number of third segment being changed

J4 - identification number of fourth segment being changed

J5 - identification number of fifth segment being changed

J6 - identification rumber of sixth segment being changed

In step 5, the first flat plate read in is given an internal

identification number of l and each succeeding plate an identification number one greater until all values are read in. Therefore, to find the correct identification for this step, the user need only go to step 5 and determine what plate is being changed and its identification mumber.

NOTE: If only one segment is being changed, J2 through J6 are left blank.

###### Step 8

E(J1)D(J1)F(J1)X(J1)Y(J1)Z(J1)SLOC(J1)KKK(J1)

E(J6)D(J6)F(J6)X(J6)Y(J6)Z(J6)SL0C(J6)KKK(J6)

NOTE: If, for example, only two changes are made only 2 cards would be read in in this step.

#### Step 9

If KK = 0 this ends input

If KK = 1 repeat steps 7 and 8

It should be noted that for all changes which have been made in steps 7 and 8, the program will then repeat all α, β, and  variations

that were input in step 6.

An example output is shown in table II. The first portion of the output corsists of the title of the case and is followed by the calculated

~f direction cosines and the input quantities for each segment, the transfer distances, the segment area, and the angles which the normal to the segmnn             u. The calculated aerodynamic coefficients consisting of the force coefand C m' n are presented as CA, Cy, CN, and C-ROLL, C-PITCH, and C-YAW. Also presented are the aerodynamic force and moment derivatives with respect to sideslip (β) and angle of attack (α).

9&amp;

i

a

^

1 f

a

s

### CONFIGURATION TABLE I.- EXAMPLE OF 25°

| 5                  |     1 |     4 | 8     |     |     |      |      |            |         |      |
|--------------------|-------|-------|-------|-----|-----|------|------|------------|---------|------|
| 61.74              | 62.74 | 61.74 | 61.74 |     |     |      |      |            |         |      |
| -1°45              |  1.45 |  1.45 | -1.45 |     |     |      |      |            |         |      |
| 1.5                |   1.5 |  -1.5 | -1°.5 |     |     |      |      |            |         |      |
| -4.13              | -4.13 | -4.13 | -4.13 |     |     |      |      |            |         |      |
| 0°007              | 400.0 | 400.0 | 400.0 |     |     |      |      | i          |         |      |
| 16.667 8 650 0     |  65.0 |  65.0 | 650   | 0.0 | 0.0 |  0.0 |  0.0 | I 0.0 -°50 | 5.0     | 10.0 |
| 1 167.5 2.0 4 75.0 |  75.0 |   750 | 75.0  | 0.0 | 5.0 | 10.0 | 15.0 | 20.0       | 0°0 0°0 | 0°0  |

^e

1

A

## TABLE II.- HYPERSONIC AERODYNAMIC COEFFICIENTS FOR GENERAL BODY

THOS  M S OS

DERIVATIVES ARE IN DEGREES FOR THE TOTAL VEHICLE EXAIIG G G ION

0.200000E 01

PRESSURE CDEF.

0.166670E 02

O.167500E 03 REFERENCE LENGTH

REFERENCE AREA

| 0.617400E 02  0.617400E 02  2  0.617400E 02  0.617400E  SLOC  -0.145000E 01  0.145000E 01  10  -0.145000E 01  0.102619E-01  0.145000E  03  03  03  0.400000E 03  -0.  ANGLE F  0.400000E  0.400000E  3000000  0.150000E 01  1  -0.150000E 01  10  IHd  0  0.150000E  -0.150000E  Y  -0.413000E 01  1  01  0.460072E-01  -0.413000E  -0.413000E  -0.413000E  ×  ANGLE D  0.650000E 02  0.650000E 02  002  02  0.650C00E  0.650000E  ·o  BETA =  1  0.900552E 00  -0.900552E 00  00  0.900552E 00  CL  -0.900552E  DCZ  -0.419934E-00  -0.419934E-00  0.419934E-00  0.419934E-00  10 3000000  0.448332E 01  02  0.750000E 02  0.750000E 02  0.750000E 02  ANGLE E  0.750000E  DCY  =017  ALPHA=  -0.112521E-00  -0.112521E-00  -0.112521E-00  -0.112521E-00  xOC  1  n  n  11  II   |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

C-YAW

C-PITCH

C-ROLL

0.467265E-01

-0.181899E-11

-0.142315E-04

0.553130E-03

0.921988E-02

-0.454747E-11

0.873115E-10

-0.120865E-01

-0.203424E-02

0.368129E-05

-0.845830E-10

-0.238486E-02

0.621302E-02

0.409273E-11

0.159293E-04

-0.150990E-03

0.862092E-03

0.522959E-11

SI 3C1P

ALPHA

i^

Figure l.- Orientation of a unit normal vector of a flat plate segment to the principal axes and principal planes.

<!-- image -->

i

1

r

| DZ     |    |    |    |    | +   | +   | +   | +   |
|--------|----|----|----|----|-----|-----|-----|-----|
| `^     |  1 | 1  | +  | +  | i   | I   | +   | +   |
| R      |  1 | +  | +  | I  | I   | +   | +   | I   |
| Octant | 11 | 2  | m  | ^  | 5   | 6   | 7   | 8   |

NZ and 4 have positive negative and 8 have 6 5 Octants Octants M L^

<!-- image -->

L(

of a unit normal directed towards the origin as a function of octant location. Figure 2.- Signs of the direction cosines

system. Rie   v t   tt  tes

<!-- image -->

t

r

l

convention. Coerficient sign c - Figure 4

<!-- image -->

<!-- image -->

f

Figure 6.- Predicted aerodymamics for example contiguration.

<!-- image -->

Figure 6.- Concluded

<!-- image -->
