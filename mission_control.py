nome_missao = "Desbravadores da galáxia"
nome_equipe = "Equipe Supernova"

TEMPERATURA  = 0
COMUNICACAO  = 1
BATERIA      = 2
OXIGENIO     = 3
ESTABILIDADE = 4

dados_missao = [
    [15, 86, 93, 94, 79],
    [36, 62, 75, 83, 87],
    [21, 99, 51, 95, 90],
    [30, 45, 88, 47, 60],
    [10, 100, 99, 97, 94],
    [ 7, 56, 67, 77, 73],
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional",
]


def analisar_temperatura(valor):
    if valor < 18:
        return "ATENÇÃO", 1, "Temperatura abaixo do ideal"
    elif valor <= 30:
        return "NORMAL", 0, "Temperatura estável"
    elif valor <= 35:
        return "ATENÇÃO", 1, "Temperatura elevada"
    else:
        return "CRÍTICO", 2, "Risco de superaquecimento"


def analisar_comunicacao(valor):
    if valor < 30:
        return "CRÍTICO", 2, "Comunicação com a base em nível crítico"
    elif valor <= 59:
        return "ATENÇÃO", 1, "Comunicação instável"
    else:
        return "NORMAL", 0, "Comunicação estável"


def analisar_bateria(valor):
    if valor < 20:
        return "CRÍTICO", 2, "Bateria em nível crítico"
    elif valor <= 49:
        return "ATENÇÃO", 1, "Bateria abaixo do recomendado"
    else:
        return "NORMAL", 0, "Energia estável"


def analisar_oxigenio(valor):
    if valor < 80:
        return "CRÍTICO", 2, "Oxigênio em nível crítico"
    elif valor <= 89:
        return "ATENÇÃO", 1, "Oxigênio abaixo do ideal"
    else:
        return "NORMAL", 0, "Oxigênio adequado"


def analisar_estabilidade(valor):
    if valor < 40:
        return "CRÍTICO", 2, "Estabilidade operacional crítica"
    elif valor <= 69:
        return "ATENÇÃO", 1, "Estabilidade operacional reduzida"
    else:
        return "NORMAL", 0, "Estabilidade operacional adequada"


def classificar_ciclo(pontuacao):
    if pontuacao <= 2:
        return "MISSÃO ESTÁVEL"
    elif pontuacao <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"


def gerar_recomendacao(resultados):
    criticos = []
    if resultados[TEMPERATURA]  == "CRÍTICO": criticos.append("temperatura")
    if resultados[COMUNICACAO]  == "CRÍTICO": criticos.append("comunicação")
    if resultados[BATERIA]      == "CRÍTICO": criticos.append("bateria")
    if resultados[OXIGENIO]     == "CRÍTICO": criticos.append("oxigênio")
    if resultados[ESTABILIDADE] == "CRÍTICO": criticos.append("estabilidade")

    if not criticos:
        if any(r == "ATENÇÃO" for r in resultados):
            return "Monitorar sistemas em atenção e preparar plano de contingência."
        return "Manter operação normal e continuar monitoramento."

    mensagens = {
        "temperatura":  "verificar controle térmico da missão",
        "comunicação":  "tentar restabelecer contato com a base",
        "bateria":      "ativar modo de economia de energia",
        "oxigênio":     "acionar protocolo de suporte à vida",
        "estabilidade": "reduzir operações não essenciais",
    }

    if len(criticos) >= 3:
        return "Ativar modo de segurança e priorizar suporte à vida, energia e comunicação."

    return "; ".join(mensagens[c].capitalize() for c in criticos) + "."


def analisar_tendencia(riscos):
    if riscos[-1] > riscos[0]:
        return "A missão apresentou tendência de piora."
    elif riscos[-1] < riscos[0]:
        return "A missão apresentou tendência de melhora."
    else:
        return "A missão permaneceu estável em relação ao início."


def identificar_area_mais_afetada(pontuacao_areas):
    maior_idx = 0
    for i in range(1, len(pontuacao_areas)):
        if pontuacao_areas[i] > pontuacao_areas[maior_idx]:
            maior_idx = i
    return areas_monitoradas[maior_idx]


def gerar_relatorio_final(riscos_por_ciclo, pontuacao_areas):
    total_ciclos = len(dados_missao)
    media_temp   = sum(c[TEMPERATURA]  for c in dados_missao) / total_ciclos
    media_com    = sum(c[COMUNICACAO]  for c in dados_missao) / total_ciclos
    media_bat    = sum(c[BATERIA]      for c in dados_missao) / total_ciclos
    media_oxi    = sum(c[OXIGENIO]     for c in dados_missao) / total_ciclos
    media_est    = sum(c[ESTABILIDADE] for c in dados_missao) / total_ciclos

    ciclo_critico       = riscos_por_ciclo.index(max(riscos_por_ciclo)) + 1
    maior_risco         = max(riscos_por_ciclo)
    risco_medio         = sum(riscos_por_ciclo) / total_ciclos
    qtd_criticos        = sum(1 for r in riscos_por_ciclo if r >= 6)
    tendencia           = analisar_tendencia(riscos_por_ciclo)
    area_afetada        = identificar_area_mais_afetada(pontuacao_areas)
    classificacao_final = classificar_ciclo(round(risco_medio))

    print("\n" + "=" * 60)
    print("RELATÓRIO FINAL DA MISSÃO")
    print("=" * 60)
    print(f"Missão: {nome_missao}")
    print(f"Equipe: {nome_equipe}")
    print(f"Quantidade de ciclos analisados: {total_ciclos}")
    print()
    print(f"Média de temperatura:   {media_temp:.2f} °C")
    print(f"Média de comunicação:   {media_com:.2f}%")
    print(f"Média de bateria:       {media_bat:.2f}%")
    print(f"Média de oxigênio:      {media_oxi:.2f}%")
    print(f"Média de estabilidade:  {media_est:.2f}%")
    print()
    print(f"Ciclo mais crítico:            Ciclo {ciclo_critico}")
    print(f"Maior pontuação de risco:      {maior_risco}")
    print(f"Risco médio da missão:         {risco_medio:.2f}")
    print(f"Quantidade de ciclos críticos: {qtd_criticos}")
    print()
    print(f"Tendência da missão:  {tendencia}")
    print()
    print("Pontuação acumulada por área:")
    for i, area in enumerate(areas_monitoradas):
        print(f"  {area}: {pontuacao_areas[i]} pontos")
    print()
    print(f"Área mais afetada:            {area_afetada}")
    print(f"Classificação final da missão: {classificacao_final}")
    print("=" * 60)


print("=" * 60)
print("MISSION CONTROL AI")
print("=" * 60)
print(f"Missão: {nome_missao}")
print(f"Equipe: {nome_equipe}")
print(f"Quantidade de ciclos analisados: {len(dados_missao)}")
print("=" * 60)

riscos_por_ciclo = []
pontuacao_areas  = [0, 0, 0, 0, 0]

rotulos  = ["Temperatura", "Comunicação", "Bateria", "Oxigênio", "Estabilidade"]
unidades = ["°C", "%", "%", "%", "%"]

for i in range(len(dados_missao)):
    ciclo = dados_missao[i]
    print(f"\nCICLO {i + 1}")
    print("-" * 60)

    analises = [
        analisar_temperatura (ciclo[TEMPERATURA]),
        analisar_comunicacao (ciclo[COMUNICACAO]),
        analisar_bateria     (ciclo[BATERIA]),
        analisar_oxigenio    (ciclo[OXIGENIO]),
        analisar_estabilidade(ciclo[ESTABILIDADE]),
    ]

    pontos_ciclo = 0
    status_ciclo = []

    for j, (status, pts, descricao) in enumerate(analises):
        print(f"{rotulos[j]}: {ciclo[j]} {unidades[j]} | {status} | {descricao}")
        pontos_ciclo       += pts
        pontuacao_areas[j] += pts
        status_ciclo.append(status)

    print(f"\nPontuação de risco do ciclo: {pontos_ciclo}")
    print(f"Classificação do ciclo: {classificar_ciclo(pontos_ciclo)}")
    print(f"Recomendação: {gerar_recomendacao(status_ciclo)}")

    riscos_por_ciclo.append(pontos_ciclo)

gerar_relatorio_final(riscos_por_ciclo, pontuacao_areas)