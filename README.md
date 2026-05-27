# Mission Control AI

Sistema de monitoramento inteligente de missão espacial desenvolvido em Python.
Simula ciclos de operação e analisa automaticamente temperatura, comunicação, bateria, oxigênio e estabilidade, gerando alertas e um relatório final da missão.


## Instalação

Nenhuma biblioteca externa necessária. Basta ter o Python 3 instalado.

## Como usar


O programa exibe no terminal a análise de cada ciclo e o relatório final da missão.


## Funcionalidades

- Análise de 6 ciclos de monitoramento com 5 sensores cada
- Classificação automática de cada sensor: `NORMAL`, `ATENÇÃO` ou `CRÍTICO`
- Cálculo de pontuação de risco por ciclo
- Classificação do ciclo: `MISSÃO ESTÁVEL`, `EM ATENÇÃO` ou `CRÍTICA`
- Recomendações automáticas baseadas nos alertas gerados
- Identificação da tendência geral da missão (melhora, piora ou estável)
- Identificação da área mais afetada ao longo da missão
- Relatório final consolidado com médias e estatísticas


## Regras de alerta

| Sensor        | NORMAL          | ATENÇÃO              | CRÍTICO       |
|                                                                        |
| Temperatura   | 18 °C a 30 °C   | < 18 °C ou 30–35 °C  | > 35 °C       |
| Comunicação   | ≥ 60%           | 30% a 59%            | < 30%         |
| Bateria       | ≥ 50%           | 20% a 49%            | < 20%         |
| Oxigênio      | ≥ 90%           | 80% a 89%            | < 80%         |
| Estabilidade  | ≥ 70%           | 40% a 69%            | < 40%         |

Pontuação: NORMAL = 0 | ATENÇÃO = 1 | CRÍTICO = 2  
Pontuação máxima por ciclo: **10 pontos**

## Tecnologias

- Python 3
- Apenas recursos nativos da linguagem (sem bibliotecas externas)

## Estrutura do projeto

```
mission-control-ai/
├── README.md
└── mission_control.py
```
