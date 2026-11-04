#!/usr/bin/env python3
"""Tests de non-régression des fenêtres de l'analyste (4/11) : seuls les relevés dans H+24 ± 8 h / H+72 ± 12 h sont admis,
les autres sont comptés (exclus / pas encore à l'âge), jamais perdus en silence.

  python3 tools/test_analyste.py        # code 0 si tout passe (0 token, 0 réseau)"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyste


def l(ep, h, plat="instagram", vues="100"):
    return {"episode": ep, "plateforme": plat, "heures": str(h), "vues": vues}


def main():
    lignes = [l("a", 23), l("a", 30), l("b", 143), l("c", 2), l("c", 10), l("d", 44), l("d", 70),
              l("e", 15), l("f", 20, plat="facebook"), l("g", 33, vues="")]
    ok = True

    def verifie(nom, cond):
        nonlocal ok
        print(("ok    " if cond else "ÉCHEC ") + nom)
        ok &= bool(cond)

    admis, hors = analyste.releves(24, lignes=lignes)
    verifie("H+24 : le plus proche admis (a → 23)", admis.get("a", {}).get("heures") == "23")
    verifie("H+24 : H+143 exclu et nommé", hors.get("b") == (143.0, "exclus"))
    verifie("H+24 : H+44 exclu (hors ± 8 h)", hors.get("d") == (44.0, "exclus"))
    verifie("H+24 : H+10 seul = pas encore à l'âge", hors.get("c") == (10.0, "pas encore à l'âge"))
    verifie("H+24 : bord de fenêtre H+16 admis, H+15 non", "e" not in admis and analyste.releves(24, lignes=[l("e", 16)])[0])
    verifie("H+24 : Facebook et vues vides ignorés", "f" not in admis and "f" not in hors and "g" not in admis and "g" not in hors)
    verifie("H+24 : aucun épisode perdu (admis + hors = tous les épisodes IG ≥ H+6)",
            set(admis) | set(hors) == {"a", "b", "c", "d", "e"})
    admis72, hors72 = analyste.releves(72, lignes=lignes)
    verifie("H+72 : tolérance 12 h (d → 70 admis)", admis72.get("d", {}).get("heures") == "70")
    verifie("H+72 : H+30 seul = pas encore à l'âge si l'épisode n'a pas atteint H+60", hors72.get("a") == (30.0, "pas encore à l'âge"))
    verifie("H+72 : H+143 exclu", hors72.get("b") == (143.0, "exclus"))
    verifie("tolérance par défaut 8 / 12 h", analyste.tolerance(24) == 8 and analyste.tolerance(72) == 12)
    verifie("tolérance forcée", "d" in analyste.releves(24, tol=20, lignes=lignes)[0])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
