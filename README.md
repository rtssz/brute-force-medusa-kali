# Simulando ataques de força bruta: laboratório controlado

**Autor:** Robert dos Santos Souza  
**Trilha:** DIO | Kali Linux e Medusa  
**Natureza:** Simulação local executada com Python, sem ataques a serviços externos.

## Resumo
Este repositório documenta uma simulação **executada** de tentativas de autenticação em três modelos didáticos: FTP, formulário web semelhante ao cenário de login do DVWA e password spraying em usuários de um serviço SMB simulado. O código roda localmente, sem rede e sem credenciais reais.

## Como reproduzir
Requer Python 3.9+ e nenhuma dependência externa:

```bash
python3 scripts/simulacao.py
python3 -m unittest discover -s tests -v
```

A saída JSON é gravada em `resultados/execucao.json`. As credenciais são **fictícias**, usadas apenas no simulador.

## Ambiente e escopo
- Sistema: execução local de Python 3, sem acesso a serviços remotos.
- Alvos: funções locais de autenticação, sem portas abertas.
- Contas: `aluno`, `ana`, `bruno`, `carla`, todas fictícias.
- Wordlist: três senhas de laboratório, sem dados reais.
- Repetibilidade: sem aleatoriedade ou relógio; resultados determinísticos.

## Cenários e observações

### 1. FTP (modelo didático)
A rotina testa três senhas para a conta `aluno`. A senha correta é a terceira da lista. Resultado: **3 tentativas, 1 sucesso**. Em um serviço real, uma sequência de falhas seguida de sucesso pode indicar força bruta.

### 2. Login web (modelo didático do DVWA)
O formulário simulado permite duas falhas e bloqueia a terceira tentativa, mesmo com senha correta. Resultado: **3 tentativas, 0 sucessos, 1 bloqueio**. O bloqueio demonstra uma mitigação, não um comportamento atribuído ao DVWA real.

### 3. SMB (modelo didático de password spraying)
Uma senha comum fictícia é testada uma vez em cada uma de três contas. Resultado: **3 tentativas, 1 sucesso**. A simulação demonstra por que senhas reutilizadas e previsíveis elevam o risco.

## Evidências
- [`resultados/execucao.json`](resultados/execucao.json): saída gerada pela execução.
- [`resultados/testes.txt`](resultados/testes.txt): resultado dos testes automatizados.
- [`docs/analise.md`](docs/analise.md): interpretação e medidas de prevenção.

## Organização
- `scripts/simulacao.py`: simulador reprodutível.
- `tests/test_simulacao.py`: testes automatizados.
- `wordlists/senhas_teste.txt`: senhas fictícias.
- `resultados/`: evidências da execução.
- `docs/analise.md`: análise e conclusão.

## Conclusão
O exercício demonstra que tentativas repetidas podem revelar senhas fracas, enquanto limites de tentativas podem interromper a sequência. O password spraying distribui uma mesma senha por múltiplos usuários, exigindo monitoramento agregado, políticas de senha e autenticação multifator. A experiência é limitada a modelos locais e não comprova vulnerabilidades em implementações reais.
