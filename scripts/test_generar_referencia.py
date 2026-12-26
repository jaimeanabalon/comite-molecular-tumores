import unittest

from generar_referencia import RAIZ, guias, leer_nota


class Referencia(unittest.TestCase):
    def test_lee_datos_y_cuerpo(self):
        datos, cuerpo = leer_nota('---\ntitulo: "MET: exón 14"\ntipo: apunte\nbiomarcadores: [MET, "EGFR"]\ntumores: []\nrevisado:\n---\n\n# Hola\n')
        self.assertEqual(datos["titulo"], "MET: exón 14")
        self.assertEqual(datos["biomarcadores"], ["MET", "EGFR"])
        self.assertEqual((datos["tumores"], datos["revisado"], cuerpo), ([], "", "# Hola"))

    def test_rechaza_notas_mal_formadas(self):
        for texto in ("# Sin datos", "---\ntipo: otro\n---\n", "---\ntipo: apunte\ntumores: pulmón\n---\n"):
            with self.assertRaises(ValueError):
                leer_nota(texto)

    def test_plantillas_se_leen(self):
        plantillas = list((RAIZ / "manual-oncologia-molecular").glob("*/plantilla.md"))
        self.assertEqual(len(plantillas), 4)
        for ruta in plantillas:
            leer_nota(ruta.read_text(encoding="utf-8"))

    def test_guias_completas(self):
        self.assertEqual(len(guias()), 12)


if __name__ == "__main__":
    unittest.main()
