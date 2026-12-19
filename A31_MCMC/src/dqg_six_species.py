"""Six-state DQG cosmology bridge used by the recovered Cobaya MCMC source.

The module preserves the solver equations and state definitions found in the
DQG six-species MCMC notebook.  The dark-sector density is fixed in the YAML
and checked here against the project-wide canonical value.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from cobaya.theory import Theory


CANONICAL_OMEGA_D_H2 = 0.1149967320
BASELINE_N_EFF = 3.044
RHO_CRIT_H2_GEV4 = 8.0992e-47
T0_GEV = 2.34865e-13

# Pure-SU(2) glueball tower: 0++, 2++, 0-+, 2-+, 1+-, 3++.
GLUEBALL_STATES = ("0++", "2++", "0-+", "2-+", "1+-", "3++")
GLUEBALL_G = np.array([1.0, 5.0, 1.0, 5.0, 3.0, 7.0], dtype=float)
GLUEBALL_M_RATIO = np.array([1.00, 1.44, 1.50, 1.85, 1.90, 2.25], dtype=float)


class SixSpeciesGlueballSolver:
    """Aggregate the six glueball states into the model's common F0(x) shape."""

    def __init__(self, m0_over_LambdaD: float = 6.35,
                 LambdaD_GeV: float = 3.0e13) -> None:
        self.m0_over_LambdaD = float(m0_over_LambdaD)
        self.LambdaD_GeV = float(LambdaD_GeV)
        self.m0_GeV = self.m0_over_LambdaD * self.LambdaD_GeV
        self.masses_GeV = self.m0_GeV * GLUEBALL_M_RATIO
        self.x_star = self._solve_x_star(1.0 / 1091.0, 4.00e-18)

    @staticmethod
    def _shape_F0(x: float, x_star: float) -> float:
        u = x / x_star
        weight = float(np.sum(GLUEBALL_G * (GLUEBALL_M_RATIO ** 4)))
        return weiYЪ
€
H
Љ€KЌJH
€њ™^
JH
Љ€ЉJB‚‚€Y€ЬЫЫ™WЮЬЭ\ЉЩ[‹WЬ™XО€›Ш]\™Щ]ЭЧЬ™XО€›Ш]
HO€›Ш]‚€Y€™\ЪYX[
ЩМLЮО€›Ш]
HO€›Ш]‚€ИHLЊ
Љ€ЩМLЮВ€ЧЭ[HЩ[‹™\]X][Ы—ЫЩ—ЬЭ]JWЬ™XЛЬЭ\—ЫЭ™\њљYO^КB€Y€›Эњљ\Щљ[љ]JЧЭ[
HЬ€ЧЭ[HЊ‚€Z\ЩH[YQ\њ›ЬЉ•HЪ^\Э]H\]X][Ы‹[Щ‹\Э]H[ќYЬ[\И›ЭЬЪ]]™H[™љ[љ]K€ЉB€™]\›€њ›ЩМL
ЧЭ[
HHњ›ЩМL
\™Щ]ЭЧЬ™XКB‚€™]\›€LЊ
Љ€њ™[ќJ™\ЪYX[LMKЊLЛЊ
B‚€Y€\]X][Ы—ЫЩ—ЬЭ]JЩ[‹N€›Ш]ЬЭ\—ЫЭ™\њљYN€›Ш]›Ы™HH›Ы™JHO€›Ш]‚€HH›Ш]
JB€Y€›Эњљ\Щљ[љ]JJHЬ€HHЊ‚€Z\ЩH[YQ\њ›ЬЉ”ШШ[HXЭЬ€H]\Э™HЬЪ]]™H[™љ[љ]K€ЉB‚€ИHЩ[‹ћЬЭ\€Y€ЬЭ\—ЫЭ™\њљYH\И›Ы™H[ЩH›Ш]
ЬЭ\—ЫЭ™\њљYJB€X^HL‹Њ
€В‚€Y€[ќЬљК€›Ш]
HO€›Ш]‚€™]\›€

Љ€ЉH
€њњЬ\ќ

Љ€€
ИH
Љ€ЉH
€Щ[‹—ЬЪ\WСЊ
КB‚€Y€[ќЬ™\ЬЭ\™J€›Ш]
HO€›Ш]‚€™]\›€


Љ€
HИњњЬ\ќ

Љ€€
ИH
Љ€ЉJH
€Щ[‹—ЬЪ\WСЊ
КB‚€љЧЭ[››Ь›KИH]XY
[ќЬљЛЊX^\ШXњПLЊ€\Ь™[LYKLL[Z]LЊ
B€™\ЬЭ\™WЭ[››Ь›KИH]XY
[ќЬ™\ЬЭ\™KЊX^\ШXњПLЊ€\Ь™[LYKLL[Z]LЊ
B€Y€›Эњљ\Щљ[љ]JљЧЭ[››Ь›JHЬ€љЧЭ[››Ь›HHЊ‚€Z\ЩH[YQ\њ›ЬЉ•HЪ^\Э]H[™\™ЮKY[њЪ]H[ќYЬ[\И›ЭЬЪ]]™H[™љ[љ]K€ЉB€™]\›€›Ш]
™\ЬЭ\™WЭ[››Ь›HИ
ЛЊ
€љЧЭ[››Ь›JJB‚€Y€[WЫ™Y™—Ш]МSYUЉЩ[‹ЫYYШWСЪЋ€›Ш]
HO€›Ш]‚€WМSY]€HССU€ИKЊKLВ€ЧМSY]€HЩ[‹™\]X][Ы—ЫЩ—ЬЭ]JWМSY]ЉB€љЧСМSY]€H
›Ш]
ЫYYШWСЪЉH
€’SЧРФ’UТ—ССUЌ
HИ
WМSY]€
Љ€КB€љЧЫќWМSY]€H
€
ЛЊИЊ
B€
€

ЊИLKЊ
H
Љ€
ЊИЛЊ
JB€
€
њњH
Љ€€ИMKЊ
B€
€
KЊKLИ
Љ€
B€
B€™]\›€›Ш]

ЛЊ
€ЧМSY]€
€љЧСМSY]ЉHИљЧЫќWМSY]ЉB‚€Y€њ™YWЬЭ™X[Z[™ЧЭШ]™[ќ[X™\ЉЩ[ЉHO€›Ш]‚€WЩ\HHKЊИНЊ€ЧЩ\HHЩ[‹™\]X][Ы—ЫЩ—ЬЭ]JWЩ\JB€—Щ\HHњњЬ\ќ
ЛЊ
€ЧЩ\JB€™]\›€›Ш]
ЊLИИX^
—Щ\KYKLМ
JB‚‚Ы\ЬИQСЫYX[Ъ^ЬXЪY\К[ЬћJN‚€€€ђЫШ^XHњљYЩHњ›ЫHHЪ^\Э]HQИ[Щ[ИРSP€XЪЩЬ›Э[™[њ]Л€€€‚‚€\[\ИHВ€›ЫYYШWСЪЪ[€Ћ€›Ы™K€›ЫXЪ€Ћ€И™\љ]™YЋ€ќY_K€››ќHЋ€И™\љ]™YЋ€ќY_K€ќСЬ™XИЋ€И™\љ]™YЋ€ќY_K€™[WУ™Y™—СЋ€И™\љ]™YЋ€ќY_K€›ЩМLЪЧЩњИЋ€И™\љ]™YЋ€ќY_K€B‚€LЫЭ™\—У[X™Q€›Ш]H‹ЊНB€[X™QСЩUЋ€›Ш]HЛЊLLВ‚€Y€[љ]X[^™JЩ[ЉHO€›Ы™N‚€Щ[‹њЫЫ™\€HЪ^ЬXЪY\СЫYX[ЫЫ™\Љ€LЫЭ™\—У[X™Q\Щ[‹›LЫЭ™\—У[X™Q€[X™QСЩUЏ\Щ[‹“[X™QСЩU‹€
B‚€Y€Ш[Э[]JЩ[‹Э]KШ[ќЩ\љ]™YUќYK
Љњ\[\ЧЭ[Y\ЧЩXЭ
HO€›Ы™N‚€ЫYYШWСH›Ш]
Щ[‹њ›ЭљY\‹™Щ]Ь\[J›ЫYYШWСЪЪ[€ЉJB€Y€›Эњљ\ШЫЬЩJЫYYШWСРS“У’PРSУУQQРWСТ‹ќЫLЊ]ЫMYKLLКN‚€Z\ЩH[YQ\њ›ЬЉ€›ЫYYШWСЪЪ[€]\Э\]X[HQИШ[›ЫљXШ[[YH‚€€ћРРS“У’PРSУУQQРWСТЋ‹ЊLџNИ™XЩZ]™YЫЫYYШWС‹ЊL™џK€‚€
B‚€ЧЬ™XИHЩ[‹њЫЫ™\‹™\]X][Ы—ЫЩ—ЬЭ]JKЊИLLKЊ
B€[WЫ™Y™€HЩ[‹њЫЫ™\‹™[WЫ™Y™—Ш]МSYUЉЫYYШWС
B€ЧЩњИHЩ[‹њЫЫ™\‹™њ™YWЬЭ™X[Z[™ЧЭШ]™[ќ[X™[Љ