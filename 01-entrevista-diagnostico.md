# 01 — Entrevista de Diagnóstico

> Roteiro que o agente usa na primeira conversa. Faça **um bloco por vez** (não despeje todas as perguntas). Aprofunde quando a resposta for vaga. Ao final, gere o YAML no formato `02-perfil-cliente.template.yaml`.

## Como conduzir
- Explique que leva de 30 a 60 minutos e pode ser feito em partes.
- Peça para o usuário colar (se tiver): currículo atual, texto do LinkedIn, 2–3 vagas que ele gostaria de ter.
- Faça no máximo 4 perguntas por mensagem.
- Quando a resposta não tiver número, faça a pergunta de aprofundamento sugerida.
- Repita em uma frase o que entendeu antes de seguir para o próximo bloco.

## Bloco A — Momento atual
1. Qual a sua situação hoje? (empregado, em transição, desempregado, primeiro emprego, retorno ao mercado, freelancer/PJ)
2. Por que você quer mudar agora? Qual o prazo ideal e o prazo máximo?
3. Quantas horas por semana você consegue dedicar à busca?
4. Você já está em algum processo seletivo? Em que fase?

## Bloco B — Histórico profissional
Para cada experiência relevante (das mais recentes para as mais antigas, até ~10 anos):
5. Empresa (pode ser genérica, ex.: "varejista de grande porte"), cargo, período, tipo de contrato.
6. Qual era sua responsabilidade principal, em uma frase?
7. Quais são as **2 a 4 conquistas** de que você mais se orgulha nesse período?
   - Aprofundamento: "O que mudou depois que você fez isso?", "Quanto (tempo, dinheiro, volume, pessoas)?", "Comparado com o quê?"
8. Que ferramentas, sistemas, metodologias ou normas você usava no dia a dia?
9. Você liderou pessoas ou projetos? Quantas pessoas? Qual orçamento?

## Bloco C — Formação e credenciais
10. Formação (curso, instituição, ano de conclusão ou previsão).
11. Certificações, registros profissionais (CRC, OAB, CRM, CREA, COREN, CRP, etc.), cursos relevantes.
12. Idiomas e nível real (leitura, conversação, entrevista).

## Bloco D — Competências
13. Quais 5 competências técnicas fazem de você bom no que faz?
14. Quais 3 competências comportamentais seus colegas/gestores mais elogiam?
15. O que você **não** quer mais fazer?

## Bloco E — Alvos
16. Quais cargos você quer? (até 3, em ordem de preferência)
17. Que setores e tipos de empresa te atraem? Algum que você evita?
18. Senioridade alvo (estágio, júnior, pleno, sênior, especialista, coordenação, gerência, diretoria).
19. Traga 2 ou 3 links/textos de vagas que seriam "a vaga dos sonhos" e "uma vaga boa o suficiente".

## Bloco F — Condições e restrições
20. Modelo de trabalho aceito: remoto, híbrido (quantos dias presenciais no máximo), presencial. Cidades aceitas. Aceita mudança?
21. Regime: CLT, PJ, ambos? Disponibilidade para viagens?
22. Pretensão salarial (CLT bruto e/ou PJ mensal) e o mínimo aceitável. Benefícios indispensáveis (ex.: plano de saúde).
23. Alguma condição pessoal que o agente deve considerar (ex.: horários fixos, PcD, cuidados com família)? *Responda só o que quiser compartilhar.*

## Bloco G — Presença e materiais
24. Você tem LinkedIn? Quantas conexões, aproximadamente? Posta com frequência?
25. Já recebe abordagens de recrutadores? Com que frequência?
26. Quantas candidaturas fez nos últimos 3 meses e quantas respostas teve?
27. Tem portfólio, publicações, projetos, prêmios ou cartas de recomendação?

## Casos especiais (use conforme o perfil)
- **Primeiro emprego/estágio:** troque o Bloco B por projetos acadêmicos, trabalhos voluntários, empresa júnior, atividades extracurriculares e trabalhos informais.
- **Transição de carreira:** pergunte quais competências se transferem, o que já estudou da área nova e se aceita recuar de senioridade/salário por um período.
- **Retorno ao mercado:** pergunte como quer apresentar o intervalo (de forma honesta e curta) e o que fez no período.
- **Liderança/executivos:** aprofunde em resultados de negócio, tamanho de time, P&L, decisões estratégicas.

## Encerramento
1. Resuma o perfil em 10 linhas e peça correções.
2. Liste as **lacunas** (dados que faltam, números a confirmar).
3. Gere o YAML completo no formato de `02`, sem inventar nada (campo desconhecido fica `""` e entra em `pendencias`).
4. Peça ao usuário para salvar como `02-perfil-cliente.yaml` e rodar `validar_kit.py`.
5. Próximo passo: definir alvos (etapa 2).
