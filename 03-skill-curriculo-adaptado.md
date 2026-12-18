# 03 — Skill: Currículo ATS + Adaptação por Vaga

> Use quando o usuário precisar de um CV-base, adaptar o CV para uma vaga específica ou responder formulários de candidatura.

## Princípios
1. **Nada inventado.** Só o que está no `perfil-cliente.yaml` ou foi confirmado agora.
2. **Poucas versões-base.** Uma por família de cargo (no máximo 3). A adaptação por vaga é rápida (15–20 min), não uma reescrita.
3. **Legível por máquina e por gente.** O ATS (Gupy, Kenoby, Greenhouse, Workday, etc.) lê texto, não design.

## Parte 1 — CV-base (modelo ATS)
**Formato**
- 1 página até ~8 anos de experiência; 2 no máximo.
- Sem tabelas, colunas, ícones, fotos, gráficos de "nível de habilidade" ou texto dentro de imagem.
- Fonte padrão (Arial, Calibri, Helvetica), 10–11 pt. Exportar em PDF com texto selecionável (e .docx se o site pedir).
- Nome do arquivo: `CV_Nome_Sobrenome_Cargo.pdf`.

**Seções, nesta ordem**
1. **Nome + Título-alvo** (ex.: "Analista Financeira Sênior | FP&A e Controladoria") — alinhado ao cargo buscado, sem mentir o cargo ocupado.
2. **Contato:** cidade/UF, e-mail profissional, telefone, LinkedIn. (Sem endereço completo, foto, estado civil ou documentos.)
3. **Resumo (3–4 linhas):** anos de experiência + especialidade + 2 resultados fortes + o que busca.
4. **Competências:** 8–14 palavras-chave reais, agrupadas (ex.: Técnicas | Ferramentas | Idiomas).
5. **Experiência:** cargo, empresa, cidade, mês/ano–mês/ano. 3–5 bullets por cargo recente, 1–2 nos antigos.
6. **Formação e certificações.**
7. **Idiomas** (nível honesto).

**Fórmula do bullet:** *Verbo de ação + o que fez + como/ferramenta + resultado (número real).*
- Fraco: "Responsável pelo fechamento contábil."
- Forte: "Reestruturei o fechamento contábil mensal com conciliações automatizadas em Excel/Power Query, reduzindo o prazo de 8 para 5 dias úteis."

## Parte 2 — Adaptação por vaga (passo a passo)
1. **Ler a vaga inteira.** Registrar: link, idioma, modelo/local, senioridade, requisitos obrigatórios, diferenciais, palavras repetidas.
2. **Checar bloqueios** contra `condicoes` do perfil (presencial, cidade, regime, idioma). Bloqueio → avisar e não seguir sem decisão do usuário.
3. **Tabela de encaixe** requisito × evidência (forte / parcial / falta). Nota de 0 a 10 e as 2–3 lacunas principais.
   - Nota < 5: recomendar não aplicar (ou aplicar só se o usuário quiser).
4. **Escolher o CV-base** mais próximo.
5. **Ajustar:** título, resumo e competências com as palavras-chave da vaga **que o usuário domina**; reordenar bullets para colocar a evidência mais relevante primeiro; usar os mesmos termos da vaga (se a vaga diz "FP&A", não escreva só "planejamento").
6. **Idioma do CV = idioma da vaga.**
7. **Conferir** datas, cargos e nomes contra o perfil e o LinkedIn.
8. **Entregar** o texto do CV + a tabela de encaixe + 3 pontos para usar na entrevista.
9. **Registrar** no tracker (`07`) e acionar a skill `06` para a vaga.

## Formulários de candidatura
- Responder só com dados do perfil. Pergunta nova e sensível (pretensão, disponibilidade, motivo de saída, deficiência, etc.): parar e perguntar ao usuário.
- Respostas abertas ("Por que você quer trabalhar aqui?"): 3–5 frases, específicas da empresa, ligando 1 conquista real ao desafio da vaga.

## Exemplos em 3 áreas (fictícios)

### A) Financeiro — Analista de FP&A Sênior
**Vaga pede:** orçamento anual, forecast, análise de variação, Power BI, inglês intermediário.
**Resumo adaptado:** "Analista financeira com 7 anos em controladoria e FP&A no varejo. Conduzi o orçamento anual de uma operação com 40 lojas e implantei o forecast mensal com Power BI, reduzindo o desvio de previsão de 12% para 5%. Busco posição sênior de FP&A em empresa de consumo."
**Bullets:**
- Conduzi o ciclo de orçamento anual (OPEX e CAPEX) de 40 unidades, consolidando premissas de 9 áreas.
- Implantei o forecast rolling mensal com Power BI, reduzindo o desvio médio de previsão de 12% para 5% em 2 trimestres.
- Criei a análise de variação orçado × realizado apresentada mensalmente à diretoria, identificando economia de R$ 1,2 mi em despesas.

### B) Marketing — Coordenador(a) de Marketing de Performance
**Vaga pede:** mídia paga, CAC, ROAS, CRM, gestão de agência, liderança.
**Resumo adaptado:** "Profissional de marketing de performance com 6 anos em e-commerce. Gerenciei verba mensal de R$ 300 mil em Google e Meta Ads, elevando o ROAS de 3,1 para 4,6, e liderei time de 3 analistas. Busco coordenação de growth/performance."
**Bullets:**
- Gerenciei verba mensal de R$ 300 mil em Google Ads e Meta Ads, elevando o ROAS de 3,1 para 4,6 em 6 meses.
- Reestruturei a régua de e-mail e CRM, aumentando a recompra em 90 dias de 18% para 24%.
- Liderei 3 analistas e 1 agência, com rituais semanais de teste A/B (40+ testes por semestre).

### C) Operações/Saúde — Supervisor(a) de Enfermagem / Operações Hospitalares
**Vaga pede:** gestão de equipe, indicadores assistenciais, acreditação (ONA), escala, redução de eventos adversos.
**Resumo adaptado:** "Enfermeira com 9 anos em hospital de grande porte, 4 deles em supervisão de equipes de 25+ profissionais. Participei da preparação para acreditação ONA nível 2 e reduzi o tempo médio de espera na triagem de 38 para 22 minutos. Busco supervisão ou coordenação assistencial."
**Bullets:**
- Supervisionei equipe de 28 profissionais em 3 turnos, com escala otimizada que reduziu horas extras em 15%.
- Implantei protocolo de classificação de risco revisado, reduzindo o tempo médio de espera na triagem de 38 para 22 minutos.
- Atuei no comitê de qualidade na preparação para acreditação ONA nível 2, com 100% dos protocolos de segurança do paciente auditados.

> Os números acima são **exemplos fictícios** para ilustrar a forma. No seu CV, use apenas os seus números reais.

## Checklist final do CV
- [ ] Título alinhado à vaga  - [ ] Resumo com 2 resultados reais  - [ ] Palavras-chave da vaga que você domina
- [ ] Bullets com verbo + resultado  - [ ] Sem tabelas/colunas/ícones  - [ ] Datas conferidas  - [ ] PDF com texto selecionável  - [ ] Idioma da vaga
