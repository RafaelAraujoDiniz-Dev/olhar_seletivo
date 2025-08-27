# Olhar Seletivo: Pipeline Completo para Detecção com YOLOv8

**Olhar Seletivo** é um projeto que fornece um pipeline completo e automatizado para treinar e utilizar modelos de detecção de objetos YOLOv8 com um "olhar" focado em classes específicas do dataset COCO.

O fluxo de trabalho abrange desde o download e preparação dos dados até o treinamento, avaliação e, finalmente, a aplicação do modelo treinado em novas imagens.

## 🚀 Funcionalidades

- **Download Automatizado**: Baixa e extrai as imagens e anotações do COCO 2017.
- **Visão Focada**: Permite a seleção de um subconjunto de classes para um treinamento especializado.
- **Conversão Otimizada**: Converte anotações do formato COCO para o formato YOLO de forma automática.
- **Treinamento Simplificado**: Script pronto para iniciar o treinamento do YOLOv8.
- **Relatório de Treino**: Gera um PDF com as métricas e resultados da etapa de validação do treinamento.
- **Script de Inferência**: Utiliza o modelo final para detectar objetos em qualquer imagem fornecida pelo usuário.

---

## 📂 Estrutura Final do Projeto

olhar-seletivo/
├── .gitignore
├── README.md
├── requirements.txt
├── input_images/
│   └── (coloque suas imagens de teste aqui)
│
├── config/
│   └── coco_custom.yaml
│
└── scripts/
├── 1_prepare_dataset.py
├── 2_train_model.py
├── 3_generate_training_report.py
└── 4_run_inference.py


---

## ⚙️ Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU_USUARIO/olhar-seletivo.git](https://github.com/SEU_USUARIO/olhar-seletivo.git)
    cd olhar-seletivo
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🏃‍♂️ Como Executar o Pipeline Completo

Siga os passos na ordem numérica para executar todo o fluxo de trabalho.

### Passo 0: Preparar Imagens para Detecção

- Crie a pasta `input_images/` na raiz do projeto.
- Coloque dentro dela as imagens `.jpg` ou `.png` nas quais você deseja testar seu modelo final.

### Passo 1: Preparar o Dataset de Treinamento

Este script irá baixar o dataset COCO, extrair os arquivos e convertê-los para o formato YOLO, salvando tudo na pasta `datasets/`.

```bash
python scripts/1_prepare_dataset.py

Passo 2: Treinar o Modelo
Após a preparação dos dados, execute este script para iniciar o treinamento do YOLOv8. O progresso, os logs e os modelos serão salvos na pasta runs/.

Bash

python scripts/2_train_model.py

Passo 3: Avaliar o Treinamento (Gerar Relatório PDF)
Este script coleta os gráficos e imagens gerados pelo processo de treino (matriz de confusão, curvas de precisão, etc.) e os compila em um PDF para documentar a performance do modelo.

Bash

python scripts/3_generate_training_report.py
O arquivo Resultados_Treinamento.pdf será gerado na raiz do projeto.

Passo 4: Executar Detecção em Novas Imagens (Inferência)
Finalmente, use o seu melhor modelo treinado para encontrar objetos nas imagens que você colocou na pasta input_images/.

Bash

python scripts/4_run_inference.py
As imagens com as detecções desenhadas serão salvas na pasta outputs/.