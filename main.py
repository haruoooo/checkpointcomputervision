from readingConversion import (
    carregar_imagem,
    converter_para_cinza,
    mostrar_imagem,
    mostrar_histograma,
    segmentar_otsu,
    aplicar_morfologia,
    detectar_objetos
)


def main():
    # Caminho da imagem.
    caminho_imagem =  "C:/Users/Matheus/Desktop/checkpointcomputervision/imagecheckpoint.jpeg"

    # 1. Carregar imagem.
    imagem_original = carregar_imagem(caminho_imagem)

    # 2. Converter para escala de cinza.
    imagem_cinza = converter_para_cinza(imagem_original)

    # 3. Exibir histograma da imagem em cinza (resultado).

    # 4. Aplicar segmentação com Otsu.
    valor_otsu, imagem_binaria = segmentar_otsu(imagem_cinza)
    print(f"Valor de threshold encontrado pelo Otsu: {valor_otsu}")

    # 5. Aplicar morfologia.
    imagem_morfologica = aplicar_morfologia(imagem_binaria)

    # 6 e 7. Detectar contornos, desenhar bounding boxes e contar objetos.
    imagem_contornos, imagem_bounding, quantidade_objetos = detectar_objetos(
      imagem_original,
      imagem_morfologica,
      area_minima=100
    )

    # 8. Exibir resultados.
    mostrar_imagem("Imagem Original", imagem_original)
    mostrar_imagem("Imagem em Escala de Cinza", imagem_cinza, cmap="gray")
    mostrar_histograma(imagem_cinza)
    mostrar_imagem("Imagem com Método de Segmentação Otsu", imagem_binaria, cmap="gray")
    mostrar_imagem("Imagem Pós-Morfologia (Opening)", imagem_morfologica, cmap="gray")
    mostrar_imagem("Imagem com Contornos", imagem_contornos)
    mostrar_imagem("Imagem Final com Bounding Boxes", imagem_bounding)

    print(f"Quantidade total de objetos detectados: {quantidade_objetos}")

if __name__ == "__main__":
    main()