# Arquitetura de bots para operar o kit

> Como montar um **time de agentes de IA** que trabalha em cima do kit de processo seletivo (`00` a `07`), para qualquer área e cargo. **Agnóstico de plataforma de agente:** funciona no Grok Bot, no OpenBot, em ChatGPT/Claude Projects, Gemini Gems, Cursor, Hermes e agentes locais, inclusive quando a plataforma só tem uma conversa por vez.

## 1. Dois modos de uso

| | Modo 1 bot | Modo time de bots |
| --- | --- | --- |
| Quando usar | Começando, pouco volume (até ~10 candidaturas/semana), plataforma com uma conversa só | Várias frentes ao mesmo tempo (vagas, LinkedIn, recrutadores, entrevistas), plataforma com vários agentes/projetos |
| Como montar | Cole `../00-INSTRUCOES-BOT-CEO-CARREIRA.md` como instrução e carregue `01` a `07` | Cada bot recebe o `protocolo-handoff-e-governanca.md` + o seu arquivo de instruções abaixo |
| Vantagem | Simples, tudo num contexto | Especialização, revisão independente, menos mistura de assuntos |
| Cuidado | O bot acumula contexto e pode "esquecer" regras: relembre as regras de ouro toda semana | Precisa de um arquivo de estado único e de um dono por tarefa |

No **modo 1 bot**, você mesmo faz o papel de revisor: antes de aprovar qualquer texto, peça *"Revise como Revisor de Qualidade: liste o que não tem fonte no meu perfil"*.

## 2. O time

| Bot | Arquivo de instruções | Responsabilidade | Usa do kit |
| --- | --- | --- | --- |
| **CEO de Carreira** (coordenador) | `bot-ceo-carreira.md` | Diagnóstico, alvos, prioridades, distribuição de tarefas, estado único, fila de aprovação | `00`, `01`, `02`, `07` |
| **Radar de Vagas e Recrutadores** | `bot-radar-vagas-e-recruiters.md` | Deepsearch, triagem e nota de encaixe, checagem de confiabilidade, mapa de pessoas, rascunhos de abordagem | `05`, `playbooks/checagem-de-confiabilidade-de-vagas.md`, `playbooks/funil-de-recrutadores.md` |
| **Currículo e Candidaturas** | `bot-curriculo-e-candidaturas.md` | CV-base por família de cargo, adaptação por vaga, formulários, pacote por vaga, registro no tracker | `03`, `modelos/` |
| **LinkedIn e Autoridade** | `bot-linkedin-e-autoridade.md` | Perfil, rotina de comentários e visibilidade, posts, métricas | `04`, `playbooks/rotina-de-comentarios-e-visibilidade.md` |
| **Entrevistas e Estudo** | `bot-entrevistas-e-estudo.md` | Dossiê por entrevista, STAR, simulados, plano de estudo, debrief | `06`, `playbooks/dossie-e-pos-entrevista.md` |
| **Revisor de Qualidade** | `bot-revisor-qualidade.md` | Confere fatos, formato, tom e privacidade antes de algo chegar a você | `protocolo-handoff-e-governanca.md` |

## 3. Fluxo ponta a ponta

```
Diagnóstico (CEO + 01/02)
   └─> Alvos e critérios de corte (CEO)
         ├─> Currículo-base por família de cargo (Currículo)
         ├─> LinkedIn reescrito + rotina de visibilidade (LinkedIn)
         └─> Radar: vagas triadas + pessoas mapeadas (Radar)
                 └─> Pacote por vaga: análise + CV adaptado + respostas + rascunho (Currículo)
                        └─> Revisão (Revisor) ─> APROVAÇÃO SUA ─> você envia/candidata
                               └─> Tracker atualizado no mesmo momento (CEO)
                                      └─> Processo avançou? Dossiê + simulado (Entrevistas)
                                             └─> Debrief e pós-entrevista (Entrevistas) ─> revisão semanal (CEO)
```

## 4. Regras de aprovação humana (valem para todos os bots)

1. **Nada sai sem o seu "sim" ao texto exato.** Candidatura, mensagem, convite, comentário, post, resposta de formulário, pretensão salarial. Se o texto mudar depois do sim, precisa de um novo sim.
2. **Aprovação dada a um bot não vale para outro.** Quem executa mostra o texto final a você.
3. **Os bots rascunham; você envia.** Se a plataforma puder enviar, só faz depois do seu sim àquele envio específico.
4. **Decisões de compromisso são suas:** aceitar proposta, informar pretensão, condições contratuais, mudança de cidade.
5. **Testes e entrevistas são feitos por você.** Os bots preparam e simulam.

## 5. Governança resumida

- **Um dono por tarefa.** Cada vaga ou entrega tem um bot responsável; os outros só ajudam se forem chamados.
- **Arquivo é a verdade.** Estado, decisões e pendências ficam em `estado/ESTADO.md` (modelo em `estado-ESTADO.template.md`), atualizado no lugar, sem versões datadas.
- **Limite de tentativas.** Mesma falha 2 vezes: pare e leve a você com as opções.
- **Sem novidade, sem mensagem.** Rotinas só avisam quando há algo para decidir.
- Detalhes, modelo de handoff e estados das tarefas: `protocolo-handoff-e-governanca.md`.

## 6. Cadência

| Frequência | O que acontece | Quem |
| --- | --- | --- |
| Diária (30–60 min seus) | 3 ações do dia, rascunhos para aprovar, respostas a recrutadores | CEO consolida |
| Semanal (60 min) | Revisão do funil, métricas do LinkedIn, 1 simulado, ajuste de alvos | CEO + LinkedIn + Entrevistas |
| Após cada entrevista (15 min) | Debrief e próximos passos | Entrevistas |

O calendário detalhado está em `../playbooks/cadencia-semanal.md`.

## 7. Instalação do time (10 a 15 minutos)

1. Crie uma pasta de trabalho `minha-busca/` com o kit e copie `estado-ESTADO.template.md` como `estado/ESTADO.md`.
2. Para cada bot, crie um agente/projeto/conversa e cole: `protocolo-handoff-e-governanca.md` + o arquivo do bot.
3. Dê a cada bot acesso de leitura aos arquivos do kit citados na tabela da seção 2.
4. No CEO, escreva: **"Comece pelo diagnóstico."**
5. Toda entrega que sai do time passa pelo Revisor e depois por você.

### 7.1 Como montar no Grok Bot e no OpenBot

O procedimento é o mesmo nas duas plataformas:

1. Crie a pasta de trabalho com o kit e copie `estado-ESTADO.template.md` como `estado/ESTADO.md`.
2. **Modo 1 bot:** crie um bot e cole `../00-INSTRUCOES-BOT-CEO-CARREIRA.md` nas instruções. Salve `03` a `06` como skills e deixe `01`, `02`, `07`, `modelos/` e `playbooks/` na pasta de trabalho.
3. **Modo time:** crie um bot por linha da tabela da seção 2. Em cada um, cole `protocolo-handoff-e-governanca.md` + o arquivo do bot, e salve como skills os arquivos do kit que ele usa (coluna "Usa do kit").
4. Dê a todos os bots acesso de leitura à pasta de trabalho, incluindo `estado/ESTADO.md`. Só o CEO edita o ESTADO; se a plataforma não permitir escrita em arquivo, peça ao bot para devolver o ESTADO atualizado e salve você.
5. No CEO, escreva: **"Comece pelo diagnóstico."**

Em outras plataformas (Claude, ChatGPT, Cursor, Gemini, Hermes, agentes locais), use os mesmos arquivos: instruções do projeto ou *system prompt* para o protocolo e o arquivo do bot, e os demais como arquivos de conhecimento ou da pasta do projeto.
