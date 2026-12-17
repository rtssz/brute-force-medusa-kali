# Análise dos cenários e recomendações

## Objetivo e método
Foi executado um simulador de autenticação em Python, sem conexões de rede. As entradas representam tentativas fictícias e os resultados foram registrados em JSON. A avaliação se limita ao comportamento definido no código.

## Cenário FTP
**Observação:** duas falhas e um sucesso na terceira tentativa. **Interpretação:** a ausência de limitação de tentativas, se reproduzida em um sistema real, facilitaria a descoberta de credenciais fracas. **Mitigação:** limitar tentativas, alertar sobre falhas consecutivas, usar senhas únicas e substituir FTP simples por SFTP quando apropriado.

## Cenário web
**Observação:** duas falhas e bloqueio da terceira tentativa. **Interpretação:** o limite local impediu o acerto posterior. **Mitigação:** limitação por conta e origem, MFA, monitoramento, mensagens de erro genéricas e recuperação segura de conta. **Trade-off:** bloqueio rígido pode permitir negação de serviço contra usuários legítimos; preferir limites progressivos e alertas.

## Cenário SMB
**Observação:** uma senha testada em três usuários, com um sucesso. **Interpretação:** o password spraying pode não gerar muitas falhas por conta, portanto controles apenas por usuário são insuficientes. **Mitigação:** MFA onde suportado, senhas exclusivas, detecção de tentativas distribuídas, revisão de contas e auditoria de logons.

## Limitações
Não houve execução de Kali Linux, Medusa, DVWA, Metasploitable 2, VirtualBox, servidor FTP nem SMB reais. O script simula decisões de autenticação, não tráfego, temporização, mecanismos reais de bloqueio, logs de sistema ou vulnerabilidades concretas. As senhas usadas são inventadas. O arquivo de evidências registra somente eventos do simulador.

## Conclusão
A simulação mostrou que controles de autenticação alteram o desfecho de sequências de tentativas e que reutilização de senhas aumenta a exposição de múltiplas contas. Em aplicações reais, a eficácia de mitigação exige configuração adequada e validação autorizada.
