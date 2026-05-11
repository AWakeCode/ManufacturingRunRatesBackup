                              OLS Regression Results                              
==================================================================================
Dep. Variable:     adjusted_cycle_minutes   R-squared:                       0.382
Model:                                OLS   Adj. R-squared:                  0.376
Method:                     Least Squares   F-statistic:                     57.15
Date:                    Fri, 08 May 2026   Prob (F-statistic):               0.00
Time:                            12:06:49   Log-Likelihood:                -51459.
No. Observations:                    8122   AIC:                         1.031e+05
Df Residuals:                        8034   BIC:                         1.037e+05
Df Model:                              87                                         
Covariance Type:                nonrobust                                         
=====================================================================================================================================
                                                                        coef    std err          t      P>|t|      [0.025      0.975]
-------------------------------------------------------------------------------------------------------------------------------------
Intercept                                                           -64.0836      8.766     -7.310      0.000     -81.268     -46.900
C(Category, Treatment(reference='TEAS'))[T.ALOE]                    190.2743     44.653      4.261      0.000     102.742     277.806
C(Category, Treatment(reference='TEAS'))[T.Bev Enhancer]            -21.3674     17.362     -1.231      0.218     -55.402      12.667
C(Category, Treatment(reference='TEAS'))[T.PREMIX]                    9.7221     11.761      0.827      0.408     -13.332      32.776
C(Category, Treatment(reference='TEAS'))[T.PWDR]                      5.0290      9.627      0.522      0.601     -13.842      23.900
C(Category, Treatment(reference='TEAS'))[T.SACHET]                   -4.3860     47.052     -0.093      0.926     -96.621      87.849
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.LBR1]                 190.2743     44.653      4.261      0.000     102.742     277.806
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.LBR2]                 -12.9497     45.367     -0.285      0.775    -101.881      75.981
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB1]                  18.9121     15.063      1.256      0.209     -10.614      48.439
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB2]                  34.1247     15.143      2.253      0.024       4.440      63.809
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB3]                  21.4737     15.221      1.411      0.158      -8.364      51.312
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB4]                  20.2472     14.737      1.374      0.169      -8.640      49.135
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB5]                  32.4621     15.442      2.102      0.036       2.193      62.732
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB6]                  35.8763     14.990      2.393      0.017       6.492      65.260
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB7]                  65.1222     16.251      4.007      0.000      33.265      96.979
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.PWB8]                  96.5282     22.474      4.295      0.000      52.473     140.583
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.TWB2]                  -1.2613      6.909     -0.183      0.855     -14.804      12.282
C(ROOM_NUMBER, Treatment(reference='TWB1'))[T.TWB3]                   8.5569      6.411      1.335      0.182      -4.010      21.124
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.ADRONH]         137.0227     48.092      2.849      0.004      42.750     231.296
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.AMERICAM]       -56.1733     96.668     -0.581      0.561    -245.668     133.321
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.ANGELAPI]        87.8715     16.418      5.352      0.000      55.689     120.054
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.ANGELARE]         5.3834     15.536      0.347      0.729     -25.071      35.838
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.BELINIDEB-C]     -2.0762     68.948     -0.030      0.976    -137.231     133.079
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.BRENDAREC]     -217.4666     93.897     -2.316      0.021    -401.529     -33.405
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.BRIANNAHL-C]      5.5757     17.916      0.311      0.756     -29.545      40.696
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.CHASEK]         318.7474     98.120      3.249      0.001     126.406     511.089
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.CJH]            -64.5088     97.915     -0.659      0.510    -256.447     127.430
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.DAVIDSL]        -52.3854     97.925     -0.535      0.593    -244.343     139.573
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.DEBORAHSI]       -2.0999     13.269     -0.158      0.874     -28.111      23.912
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.DELORESJ]        -8.6733      8.389     -1.034      0.301     -25.118       7.771
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.ESTRELLARM]    -231.9602    132.017     -1.757      0.079    -490.748      26.828
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.FORRESTH]        -0.8520    137.960     -0.006      0.995    -271.290     269.586
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.FRANKIEW]        51.7068     97.983      0.528      0.598    -140.366     243.780
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.GEORGEBE]       -80.0878    139.362     -0.575      0.566    -353.274     193.098
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.HAROLDY]         22.7443     62.854      0.362      0.717    -100.465     145.954
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.HEATHERR]         9.5862     79.558      0.120      0.904    -146.368     165.540
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.JAIMELO]        -62.2550     94.552     -0.658      0.510    -247.601     123.091
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.JENNIFERCO]     -14.1611     13.540     -1.046      0.296     -40.702      12.380
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.JORDAND]        -18.7742    137.476     -0.137      0.891    -288.263     250.714
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.JORDANP]         49.4523     69.891      0.708      0.479     -87.552     186.457
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.KABU]           408.2719     98.301      4.153      0.000     215.577     600.967
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.KEMIE]           70.0558     15.276      4.586      0.000      40.111     100.000
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.KENECIAB]       -39.9926    138.278     -0.289      0.772    -311.053     231.067
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.KIMBERLYBU]      -3.6364      8.120     -0.448      0.654     -19.554      12.281
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.KYLEW]           14.2227     34.553      0.412      0.681     -53.510      81.955
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LAKESHIAJ-C]     52.1709     21.238      2.457      0.014      10.539      93.802
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LAKESHIAL]      118.2858     32.822      3.604      0.000      53.946     182.626
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LAKEYSHAW]       74.4403     16.032      4.643      0.000      43.013     105.867
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LARISSAP]      -133.9712     95.425     -1.404      0.160    -321.029      53.087
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LETICIAON]       -5.9436    137.896     -0.043      0.966    -276.256     264.369
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LINDAMEA]        11.0092    137.471      0.080      0.936    -258.469     280.488
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LOANNYG-C]       39.2604     69.113      0.568      0.570     -96.220     174.740
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.LYNNMO]          52.9091     13.757      3.846      0.000      25.943      79.875
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARGARETPO]     554.1090     97.303      5.695      0.000     363.370     744.848
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARIEFU]        -18.2518    137.475     -0.133      0.894    -287.738     251.234
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARISELAG-C]     45.9833     18.173      2.530      0.011      10.359      81.607
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARISELAGA]      30.0283     15.707      1.912      0.056      -0.762      60.818
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARQUITAJ]       24.5763     17.784      1.382      0.167     -10.285      59.437
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MARQUITAJ-C]     86.0181     19.498      4.412      0.000      47.797     124.239
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MATTIEB]         32.1857      8.258      3.898      0.000      15.999      48.373
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MAURICEPAR]       6.7404     17.896      0.377      0.706     -28.341      41.822
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MIGUELTOR]      -24.0532    137.449     -0.175      0.861    -293.489     245.383
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.MUGISAA]         30.2817     47.597      0.636      0.525     -63.021     123.584
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.NEMISM]          -9.7611     52.346     -0.186      0.852    -112.372      92.850
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.NIKKIK]          79.3038     97.248      0.815      0.415    -111.327     269.935
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.NORAAR]          52.8700     13.469      3.925      0.000      26.468      79.272
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.OFELIANNIM-C]   -14.0847     18.812     -0.749      0.454     -50.961      22.791
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.PAHOLAA]         73.5967     17.016      4.325      0.000      40.241     106.952
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.PATRICIACA-C]    -4.6365     15.253     -0.304      0.761     -34.537      25.264
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.PATRICIACAST]    44.1020     48.856      0.903      0.367     -51.669     139.873
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.RHONDAG]        -12.7263      8.032     -1.584      0.113     -28.471       3.019
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.RONZAHAN]        36.5656      9.778      3.740      0.000      17.399      55.732
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.ROSALINDH]       88.4855     14.940      5.923      0.000      59.199     117.772
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SARAHF-C]        36.8690     16.808      2.194      0.028       3.921      69.817
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SARAHFA]         35.7174     19.529      1.829      0.067      -2.564      73.999
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SHAKIRAT-C]       5.5523     17.026      0.326      0.744     -27.822      38.927
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SHARONCA]        11.3894      8.397      1.356      0.175      -5.072      27.851
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SHARONG]         41.6051     97.341      0.427      0.669    -149.209     232.419
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.SINDYBE]         35.0925     14.533      2.415      0.016       6.604      63.581
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.STEPHANIERI]    -17.4030    137.478     -0.127      0.899    -286.896     252.090
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.TAMMYB]         136.7511     40.834      3.349      0.001      56.707     216.795
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.TAWANNAT]       -51.4228    137.480     -0.374      0.708    -320.920     218.074
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.TAYANNAG-C]     264.8134     80.236      3.300      0.001     107.529     422.097
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.TONYAB-C]        46.1965     53.522      0.863      0.388     -58.721     151.114
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.VERONDAH]       118.9367     42.989      2.767      0.006      34.667     203.206
C(INSPECTED_BY, Treatment(reference='SHARONMOR'))[T.YULIANAARE]     -43.4691     57.299     -0.759      0.448    -155.789      68.851
ingredient_count                                                     18.3676      0.499     36.819      0.000      17.390      19.345
kg_per_blend                                                          0.2018      0.032      6.304      0.000       0.139       0.265
campaign_size                                                       -10.1497      1.036     -9.793      0.000     -12.181      -8.118
==============================================================================
Omnibus:                     6719.728   Durbin-Watson:                   1.756
Prob(Omnibus):                  0.000   Jarque-Bera (JB):           185811.598
Skew:                           3.894   Prob(JB):                         0.00
Kurtosis:                      25.100   Cond. No.                     2.25e+15
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
[2] The smallest eigenvalue is 1.27e-23. This might indicate that there are
strong multicollinearity problems or that the design matrix is singular.