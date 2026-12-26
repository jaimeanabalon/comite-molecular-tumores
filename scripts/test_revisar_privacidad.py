import unittest

from revisar_privacidad import revisar


class Revision(unittest.TestCase):
    # Los RUT de prueba son inventados y se arman por partes.
    def test_rut(self):
        for rut in ("11.111.111" + "-1", "11111111" + "-1", "1111" + "11111"):
            self.assertTrue(revisar("a.md", f"dato {rut} fin"), rut)

    def test_campo_lleno_y_vacio(self):
        self.assertTrue(revisar("a.md", "- **Nombre del paciente:** Ejemplo"))
        self.assertFalse(revisar("a.md", "- **Nombre del paciente:**\n- **RUT:**\n- Edad: 50"))

    def test_fecha_solo_en_casos(self):
        self.assertTrue(revisar("casos/CMT-0001.md", "control 2026-01-02"))
        self.assertFalse(revisar("agenda/x.md", "sesión 2026-01-02"))

    def test_tipo_de_archivo(self):
        for ruta in ("x.pdf", "x.xlsx", "x.docx", "x.db", "x.png"):
            self.assertTrue(revisar(ruta, ""), ruta)

    def test_doi_y_pmid_no_son_rut(self):
        fila = "10.1016/j.jtho.2025.07.009,4063" + "3839,PMC11965449"
        self.assertFalse(revisar("literatura/indice.csv", fila))


if __name__ == "__main__":
    unittest.main()
