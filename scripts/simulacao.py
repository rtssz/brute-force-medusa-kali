"""Simulador offline de autenticação, apenas para fins educacionais."""
import json
from pathlib import Path

SENHAS = {"aluno": "Treino#42", "ana": "Unica#Ana", "bruno": "lab2026", "carla": "Unica#Carla"}


def autenticar(usuario, senha):
    return SENHAS.get(usuario) == senha


def executar():
    ftp = []
    for senha in ("senha123", "lab2026", "Treino#42"):
        ok = autenticar("aluno", senha)
        ftp.append({"usuario": "aluno", "senha_testada": "[REDACTED]", "resultado": "sucesso" if ok else "falha"})
        if ok:
            break

    web = []
    falhas = 0
    for senha in ("senha123", "lab2026", "Treino#42"):
        if falhas >= 2:
            resultado = "bloqueado"
        else:
            ok = autenticar("aluno", senha)
            resultado = "sucesso" if ok else "falha"
            if not ok:
                falhas += 1
        web.append({"usuario": "aluno", "senha_testada": "[REDACTED]", "resultado": resultado})

    smb = []
    for usuario in ("ana", "bruno", "carla"):
        ok = autenticar(usuario, "lab2026")
        smb.append({"usuario": usuario, "senha_testada": "[REDACTED]", "resultado": "sucesso" if ok else "falha"})

    return {"tipo": "simulacao_offline", "servicos_reais": False,
            "cenarios": {"ftp_modelo": ftp, "web_modelo": web, "smb_modelo": smb},
            "resumo": {nome: {"tentativas": len(eventos), "sucessos": sum(e["resultado"] == "sucesso" for e in eventos), "bloqueios": sum(e["resultado"] == "bloqueado" for e in eventos)} for nome, eventos in (("ftp_modelo", ftp), ("web_modelo", web), ("smb_modelo", smb))}}


if __name__ == "__main__":
    resultado = executar()
    destino = Path(__file__).resolve().parents[1] / "resultados" / "execucao.json"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(resultado["resumo"], ensure_ascii=False, indent=2))
