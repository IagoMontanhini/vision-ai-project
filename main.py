"""Detecção de objetos em imagem com YOLO (Ultralytics) e OpenCV.

Projeto de estudo de visão computacional. Nesta primeira etapa, o programa
carrega um modelo YOLO pré-treinado, analisa uma imagem, lista os objetos
identificados com a confiança de cada detecção e salva uma cópia da imagem
com as caixas de detecção desenhadas.

Uso:
    python main.py                      # usa imagens/teste.jpg
    python main.py caminho/da/foto.jpg  # analisa outra imagem
    python main.py foto.jpg --confianca 0.5
"""

import argparse
import sys
from pathlib import Path

try:
    import cv2
    from ultralytics import YOLO
except ImportError:
    sys.exit(
        "Dependências não instaladas. Rode:\n"
        "    python -m pip install -r requirements.txt"
    )

# Pasta onde este programa está salvo
PASTA_PROJETO = Path(__file__).resolve().parent

MODELO_PADRAO = "yolo26n.pt"
IMAGEM_PADRAO = PASTA_PROJETO / "imagens" / "teste.jpg"
SAIDA_PADRAO = PASTA_PROJETO / "resultados" / "deteccao.jpg"


def analisar_imagem(caminho_imagem, caminho_modelo, confianca_minima):
    """Roda a detecção e devolve o resultado e a imagem carregada."""
    print("Carregando modelo YOLO...")
    modelo = YOLO(caminho_modelo)
    print("Modelo carregado!")

    print("Procurando imagem:", caminho_imagem)
    imagem = cv2.imread(str(caminho_imagem))
    if imagem is None:
        raise FileNotFoundError(f"Imagem não encontrada: {caminho_imagem}")

    print("Imagem carregada!")
    print(f"Resolução: {imagem.shape[1]}x{imagem.shape[0]}")

    print("\nAnalisando imagem...")
    resultados = modelo.predict(
        source=imagem,
        imgsz=640,
        conf=confianca_minima,
        device="cpu",
        verbose=False,
    )
    return resultados[0]


def mostrar_objetos(resultado):
    """Imprime cada objeto identificado e sua confiança."""
    print("\nObjetos identificados:")

    if len(resultado.boxes) == 0:
        print("Nenhum objeto identificado acima da confiança mínima.")
        return

    for caixa in resultado.boxes:
        classe_id = int(caixa.cls[0])
        confianca = float(caixa.conf[0])
        nome = resultado.names[classe_id]
        print(f"{nome}: {confianca:.1%}")


def salvar_resultado(resultado, caminho_saida):
    """Desenha as caixas na imagem e salva o arquivo de resultado."""
    imagem_anotada = resultado.plot()

    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(caminho_saida), imagem_anotada):
        raise OSError(f"Não foi possível salvar o resultado em: {caminho_saida}")

    print("\nDETECÇÃO FINALIZADA!")
    print(f"Resultado salvo em: {caminho_saida}")


def main():
    parser = argparse.ArgumentParser(
        description="Detecta objetos em uma imagem usando YOLO e OpenCV."
    )
    parser.add_argument(
        "imagem",
        nargs="?",
        type=Path,
        default=IMAGEM_PADRAO,
        help="Imagem a ser analisada (padrão: imagens/teste.jpg)",
    )
    parser.add_argument(
        "--modelo",
        default=MODELO_PADRAO,
        help=f"Modelo YOLO a utilizar (padrão: {MODELO_PADRAO})",
    )
    parser.add_argument(
        "--confianca",
        type=float,
        default=0.25,
        help="Confiança mínima da detecção, de 0 a 1 (padrão: 0.25)",
    )
    parser.add_argument(
        "--saida",
        type=Path,
        default=SAIDA_PADRAO,
        help="Arquivo da imagem anotada (padrão: resultados/deteccao.jpg)",
    )
    args = parser.parse_args()

    resultado = analisar_imagem(args.imagem, args.modelo, args.confianca)
    mostrar_objetos(resultado)
    salvar_resultado(resultado, args.saida)


if __name__ == "__main__":
    main()
