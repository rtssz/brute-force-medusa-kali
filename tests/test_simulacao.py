import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from simulacao import executar

class TesteSimulacao(unittest.TestCase):
    def test_ftp(self):
        self.assertEqual(executar()["resumo"]["ftp_modelo"], {"tentativas": 3, "sucessos": 1, "bloqueios": 0})

    def test_web(self):
        self.assertEqual(executar()["resumo"]["web_modelo"], {"tentativas": 3, "sucessos": 0, "bloqueios": 1})

    def test_smb(self):
        self.assertEqual(executar()["resumo"]["smb_modelo"], {"tentativas": 3, "sucessos": 1, "bloqueios": 0})

if __name__ == "__main__":
    unittest.main()
