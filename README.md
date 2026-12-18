# Kit Plug-and-Play: Seu Time de Agentes para Processos Seletivos

> Um sistema de instruções, skills e modelos para você montar, em 10 minutos, um "time de IA" que conduz sua busca de emprego de ponta a ponta: diagnóstico, currículo, LinkedIn, busca de vagas, abordagem, estudo e entrevistas.
> **Agnóstico de plataforma de agente:** funciona no **Grok Bot**, no **OpenBot** e em outros agentes compatíveis com instruções, skills e arquivos (Claude, ChatGPT, Cursor, Gemini, Hermes, agentes locais etc.). Os mesmos arquivos `.md` servem em todos.
> Funciona para **qualquer área e cargo**: finanças, marketing, direito, saúde, operações, vendas, RH, engenharia, educação, tecnologia, administração, logística e o que mais você fizer.

**O que este kit é:** método + execução assistida por IA, testado numa busca real.
**O que este kit não é:** garantia de vaga. Ninguém controla a decisão de um recrutador. O kit aumenta a qualidade e o volume do seu trabalho de candidatura; o resultado depende do mercado, do seu histórico e da sua dedicação.

---

## 1. Instalação rápida (10 minutos)

### Passo 0 — Baixe o kit
Clique em **Code → Download ZIP** (ou clone o repositório) e descompacte. Estrutura:

```
kit-processo-seletivo/
├── README.md                              # este guia
├── 00-INSTRUCOES-BOT-CEO-CARREIRA.md      # instruções-mestre do agente (modo 1 bot)
├── 01-entrevista-diagnostico.md           # roteiro do diagnóstico
├── 02-perfil-cliente.template.yaml        # ficha do perfil (template)
├── 03-skill-curriculo-adaptado.md         # skill: currículo ATS e adaptação por vaga
├── 04-skill-linkedin-iman-recruiters.md   # skill: LinkedIn ímã de recrutadores
├── 05-skill-deepsearch-vagas-e-abordagem.md  # skill: busca de vagas e abordagem
├── 06-skill-estudo-e-entrevistas.md       # skill: estudo, simulação e debrief
├── 07-tracker-candidaturas.template.json  # tracker do funil (JSON)
├── 07-tracker-candidaturas.template.csv   # tracker do funil (CSV)
├── validar_kit.py                         # valida o perfil preenchido
├── exemplos/
│   └── perfil-exemplo-financeiro.yaml     # perfil FICTÍCIO preenchido
├── modelos/
│   ├── modelo-cv-ats.md                   # estrutura de CV legível por ATS
│   ├── modelo-respostas-formulario.md     # respostas aprovadas para formulários
│   └── modelo-plano-de-estudo.md          # plano de estudo por vaga
├── playbooks/
│   ├── rotina-de-comentarios-e-visibilidade.md  # comentários e posts que trazem visitas
│   ├── funil-de-recrutadores.md           # encontrar, responder, follow-up, rejeição
│   ├── checagem-de-confiabilidade-de-vagas.md   # sinais de golpe e checagem rápida
│   ├── dossie-e-pos-entrevista.md         # dossiê, checklist antes e pós-entrevista
│   └── cadencia-semanal.md                # rotina diária, semanal e por evento
└── arquitetura-bots/
    ├── README.md                          # modo 1 bot vs time de bots, fluxo, governança
    ├── protocolo-handoff-e-governanca.md  # regras comuns, handoff, estados, aprovação
    ├── bot-ceo-carreira.md                # coordenador
    ├── bot-radar-vagas-e-recruiters.md    # vagas, confiabilidade, pessoas, abordagem
    ├── bot-curriculo-e-candidaturas.md    # CVs, formulários, pacote por vaga
    ├── bot-linkedin-e-autoridade.md       # perfil, comentários, posts, métricas
    ├── bot-entrevistas-e-estudo.md        # dossiê, STAR, simulados, debrief
    ├── bot-revisor-qualidade.md           # revisão com veredito e evidência
    └── estado-ESTADO.template.md          # arquivo único de estado do time
```

Você vai usar estes arquivos:

| Arquivo | Para que serve |
| --- | --- |
| `00-INSTRUCOES-BOT-CEO-CARREIRA.md` | Instruções-mestre. É o "cérebro" do seu agente. |
| `01-entrevista-diagnostico.md` | Roteiro da entrevista inicial que o agente faz com você. |
| `02-perfil-cliente.template.yaml` | Ficha estruturada do seu perfil, preenchida depois do diagnóstico. |
| `03-skill-curriculo-adaptado.md` | Método ATS + adaptação do currículo por vaga. |
| `04-skill-linkedin-iman-recruiters.md` | Reescrita do LinkedIn para ser encontrado por recrutadores. |
| `05-skill-deepsearch-vagas-e-abordagem.md` | Busca estratégica de vagas, mapa de pessoas e mensagens éticas. |
| `06-skill-estudo-e-entrevistas.md` | Plano de estudo, banco de cases STAR, simulações e debrief. |
| `07-tracker-candidaturas.template.json` / `.csv` | Controle do funil. |
| `validar_kit.py` | Confere se o seu perfil está completo, sem campos vazios. |
| `exemplos/perfil-exemplo-financeiro.yaml` | Exemplo fictício de perfil preenchido, para ver o formato e testar o validador. |
| `modelos/modelo-cv-ats.md` | Estrutura pronta de CV legível por ATS. |
| `modelos/modelo-respostas-formulario.md` | Respostas aprovadas para formulários de candidatura. |
| `modelos/modelo-plano-de-estudo.md` | Plano de estudo por vaga para preencher. |
| `playbooks/` | Rotinas e checklists extras: comentários e visibilidade, funil de recrutadores, confiabilidade de vagas, dossiê e pós-entrevista, cadência semanal. |
| `arquitetura-bots/` | Instruções para operar o kit com um time de bots especialistas (opcional). |

### Passo 1 — Escolha sua plataforma

O kit não depende de nenhuma plataforma específica. A regra é a mesma em todas: o `00` vira a instrução do agente, os arquivos `03` a `06` entram como skills (ou como arquivos que o agente lê), e o andamento fica registrado em arquivos (`02-perfil-cliente.yaml`, tracker e, no modo time, `estado/ESTADO.md`).

**Grok Bot**
1. Crie um bot novo (ex.: "CEO de Carreira").
2. Cole o conteúdo de `00-INSTRUCOES-BOT-CEO-CARREIRA.md` nas instruções do bot.
3. Salve cada arquivo `03` a `06` como uma skill (nome = nome do arquivo sem número).
4. Envie `01`, `02` e `07` no primeiro chat e escreva: **"Comece pelo diagnóstico."**

**OpenBot**
1. Crie um Bot novo (ex.: "CEO de Carreira").
2. Cole o conteúdo de `00-INSTRUCOES-BOT-CEO-CARREIRA.md` nas instruções do Bot.
3. Suba os arquivos `03` a `06` como skills do Bot (ou deixe-os na pasta de trabalho do workspace para o Bot ler).
4. Coloque `01`, `02`, `07` e `modelos/` na pasta de trabalho do workspace e escreva: **"Comece pelo diagnóstico."**
5. Peça ao Bot para manter o andamento em arquivos (`02-perfil-cliente.yaml` e `tracker-candidaturas.csv`), para você poder levar o mesmo estado para outra plataforma.

**ChatGPT (Projects / GPTs)**
1. Crie um Projeto ("Minha busca de emprego").
2. Em "Instruções do projeto", cole `00-INSTRUCOES-BOT-CEO-CARREIRA.md`.
3. Em "Arquivos do projeto", suba `01` a `07`.
4. Abra um chat no projeto e escreva: **"Comece pelo diagnóstico."**

**Claude (Projects)**
1. Crie um Project.
2. Em "Project instructions", cole o `00`.
3. Em "Project knowledge", suba `01` a `07`.
4. Inicie uma conversa: **"Comece pelo diagnóstico."**

**Gemini (Gems), Cursor, agentes locais (Ollama, LM Studio, etc.)**
- Use o `00` como *system prompt* e deixe os demais arquivos numa pasta que o agente consiga ler (ou cole o arquivo da etapa quando chegar nela).
- No Cursor: salve o `00` como regra do projeto (`.cursor/rules/ceo-carreira.md`) e os demais na raiz do projeto.

### Passo 2 — Faça o diagnóstico (30 a 60 min, uma vez)
O agente vai te entrevistar com o roteiro `01`. Responda com calma e com números reais. No fim, ele gera o seu `perfil-cliente.yaml`.

### Passo 3 — Valide o perfil
Salve o YAML gerado como `02-perfil-cliente.yaml` na mesma pasta e rode:

```bash
pip install pyyaml        # uma vez (o script também funciona sem, em modo simplificado)
python3 validar_kit.py 02-perfil-cliente.yaml
```

Para ver o validador funcionando antes, teste com o exemplo fictício:

```bash
python3 validar_kit.py exemplos/perfil-exemplo-financeiro.yaml
```

Se aparecer "PERFIL PRONTO", siga. Se não, o script lista o que falta.

---

## 2. Mapa de pastas sugerido

```
minha-busca/
├── kit/                         # estes arquivos (não edite os originais)
├── 02-perfil-cliente.yaml       # seu perfil preenchido
├── curriculos/                  # 1 versão-base por família de cargo + adaptações
├── linkedin/                    # textos aprovados de headline, sobre, experiências
├── vagas/                       # uma nota por vaga analisada
├── mensagens/                   # rascunhos e mensagens enviadas
├── estudo/                      # plano de estudo, banco STAR, debriefs
└── tracker-candidaturas.csv     # seu funil
```

---

## 3. O fluxo completo em 7 etapas

| # | Etapa | Arquivo | Resultado esperado |
| --- | --- | --- | --- |
| 1 | Diagnóstico | `01` + `02` | Perfil completo, conquistas com números, metas e restrições claras |
| 2 | Definição de alvos | `00` (seção Alvos) | 1 a 3 famílias de cargo priorizadas, lista de empresas e critérios de corte |
| 3 | Currículo | `03` | 1 CV-base por família + adaptação rápida por vaga, legível por ATS |
| 4 | LinkedIn ímã | `04` | Perfil reescrito para aparecer nas buscas de recrutadores + rotina semanal |
| 5 | Deepsearch e abordagem | `05` | Lista priorizada de vagas e pessoas, mensagens personalizadas, follow-ups |
| 6 | Inscrições e funil | `03` + `07` | Candidaturas registradas, próximos passos com data |
| 7 | Estudo e entrevistas | `06` | Plano por vaga, banco STAR, simulações e debrief após cada conversa |

O ciclo 3 → 7 se repete toda semana. O agente usa o tracker para dizer o que fazer hoje.

---

## 4. Regras de ouro (o agente segue, você também)

1. **Nada inventado.** Nenhuma experiência, número, certificação ou idioma que você não tenha.
2. **Você aprova antes de sair.** O agente rascunha; quem envia mensagem, candidatura ou post é você.
3. **Sem spam.** Mensagens personalizadas, poucas e relevantes. Nada de disparo em massa.
4. **Seus dados ficam com você.** Não cole senhas, documentos pessoais ou dados de terceiros no chat.
5. **Consistência vence intensidade.** 30 a 60 minutos por dia rendem mais que um fim de semana heroico por mês.

---

## 5. Rotina recomendada

- **Diário (30–60 min):** o agente mostra as 3 ações do dia (ex.: 2 candidaturas adaptadas + 1 follow-up), você aprova e executa.
- **Semanal (60 min):** revisão do funil, ajustes no LinkedIn, 1 simulação de entrevista, novas buscas.
- **Após cada entrevista (15 min):** debrief com o agente (`06`).

## 6. Perguntas frequentes rápidas

- **Preciso saber programar?** Não. O `validar_kit.py` é opcional; você pode pedir ao agente para conferir o perfil manualmente.
- **Serve para primeiro emprego / transição de carreira?** Sim. O diagnóstico tem perguntas específicas para quem tem pouca experiência ou está mudando de área.
- **Serve para vagas em inglês/espanhol?** Sim. O currículo e as mensagens são gerados no idioma da vaga.
- **Qual IA é melhor?** A que você já usa. O kit é agnóstico de plataforma: é texto puro e funciona no Grok Bot, no OpenBot e em qualquer agente com suporte a instruções, skills e arquivos.

---

## 7. Modo 1 bot ou time de bots

- **Modo 1 bot (padrão):** um único agente com `00-INSTRUCOES-BOT-CEO-CARREIRA.md` e os arquivos `01` a `07`. É o caminho mais simples e está descrito no Passo 1.
- **Modo time de bots (opcional):** vários agentes especializados (CEO de Carreira, Radar de Vagas e Recrutadores, Currículo e Candidaturas, LinkedIn e Autoridade, Entrevistas e Estudo, Revisor de Qualidade) trabalhando sobre os mesmos arquivos do kit, com um arquivo de estado único e aprovação sua antes de qualquer envio. Veja `arquitetura-bots/README.md`.

Nos dois modos vale a mesma regra: os bots rascunham, **você aprova o texto exato e envia**.
