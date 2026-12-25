# Vision AI Project

**Projeto de estudo de visão computacional com Python, YOLO e OpenCV.**

> 🚧 **Em desenvolvimento — primeiros passos.** Hoje o projeto faz detecção de
> objetos em uma imagem estática. Reconhecimento de gestos, vídeo e tempo real
> são as próximas etapas do roadmap, ainda não implementadas.

A ideia é aprender visão computacional na prática, construindo por etapas um
sistema capaz de identificar objetos, interpretar gestos e analisar imagens e
vídeos com inteligência artificial.

## O que já funciona

- Carregamento do modelo YOLO pré-treinado (`yolo26n.pt`, baixado
  automaticamente na primeira execução)
- Detecção de objetos em imagem, rodando em CPU
- Listagem das classes identificadas com a pontuação de confiança
- Geração da imagem anotada com as caixas de detecção

## Tecnologias

- **Python** — linguagem principal
- **YOLO (Ultralytics)** — detecção de objetos com modelo pré-treinado
- **OpenCV** — leitura e escrita das imagens
- **PyTorch** — infraestrutura de aprendizado profundo (via Ultralytics)

## Roadmap

### Etapa 1 — Detecção de objetos

- [x] Configuração do ambiente Python
- [x] Instalação do YOLO e do OpenCV
- [x] Carregamento do modelo YOLO
- [x] Detecção de objetos em imagens
- [x] Identificação das classes e pontuações de confiança
- [x] Geração de imagens com caixas de detecção
- [ ] Testes com diferentes imagens

### Etapa 2 — Reconhecimento de gestos

- [ ] Integração com MediaPipe
- [ ] Identificação das mãos
- [ ] Reconhecimento de gestos
- [ ] Interpretação de comandos por gestos

### Etapa 3 — Vídeos e processamento em tempo real

- [ ] Processamento de vídeos
- [ ] Rastreamento de objetos
- [ ] Integração com câmera de celular
- [ ] Detecção em tempo real

## Estrutura do projeto

```text
vision-ai-project/
├── exemplos/          # Imagens de exemplo e resultados para o README
├── imagens/           # Suas imagens de teste (não versionadas)
├── resultados/        # Imagens anotadas geradas (não versionadas)
├── main.py            # Programa principal
├── requirements.txt   # Dependências
├── .gitignore
└── README.md
```

## Instalação

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/IagoMontanhini/vision-ai-project.git
cd vision-ai-project
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução

Coloque uma imagem de teste em `imagens/teste.jpg` e execute:

```bash
python main.py
```

Ou analise qualquer outra imagem passando o caminho:

```bash
python main.py caminho/da/foto.jpg
python main.py caminho/da/foto.jpg --confianca 0.5
```

O programa lista os objetos identificados no terminal e salva a imagem com as
caixas de detecção em `resultados/deteccao.jpg`. Na primeira execução, o YOLO
baixa automaticamente os pesos do modelo.

## Licença e créditos

Este projeto usa a biblioteca [Ultralytics YOLO](https://github.com/ultralytics/ultralytics),
distribuída sob a licença AGPL-3.0. Por isso, este repositório também é
licenciado sob a **AGPL-3.0** (arquivo `LICENSE`).

Projeto com finalidade de aprendizado e experimentação em visão computacional.
