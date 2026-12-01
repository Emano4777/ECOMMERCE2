"""Cidades onde o AdSense fica desativado manualmente, independente de raio
de entrega -- pedido explicito do usuario (Rio das Pedras/SP reativado em
2026-11-19; Igaracu do Tiete/SP e Barra Bonita/SP adicionados em 2026-12-01)."""
import os
import unittest

_ENV = dict(os.environ)
import app  # noqa: E402  (o import carrega o .env; nao deixa vazar para os outros testes)
os.environ.clear()
os.environ.update(_ENV)


class AdsCidadeBloqueadaTests(unittest.TestCase):
    def test_blocked_cities_with_state(self):
        for nome in (
            "Rio das Pedras, SP",
            "Igaraçu do Tietê, SP",
            "Igaraçu do Tietê - São Paulo",
            "Barra Bonita, SP",
            "Barra Bonita - São Paulo",
        ):
            self.assertTrue(app._ads_cidade_bloqueada(nome), nome)

    def test_angelica_stays_unblocked(self):
        # Reativado em 2026-11-19 -- nao deve voltar a ser bloqueado.
        self.assertFalse(app._ads_cidade_bloqueada("Angélica, MS"))

    def test_same_name_without_state_is_not_blocked(self):
        for nome in ("Igaraçu do Tietê", "Barra Bonita"):
            self.assertFalse(app._ads_cidade_bloqueada(nome), nome)

    def test_similarly_named_city_elsewhere_is_not_confused(self):
        # Igarassu (PE) tem grafia diferente (dois "s", sem cedilha) --
        # normalizado nao deve bater com "igaracu".
        self.assertFalse(app._ads_cidade_bloqueada("Igarassu, PE"))

    def test_empty_or_none(self):
        self.assertFalse(app._ads_cidade_bloqueada(None))
        self.assertFalse(app._ads_cidade_bloqueada(""))

    def test_unrelated_city_not_blocked(self):
        self.assertFalse(app._ads_cidade_bloqueada("São Pedro, SP"))


if __name__ == "__main__":
    unittest.main()
