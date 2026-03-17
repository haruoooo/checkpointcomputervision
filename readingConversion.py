import cv2
import matplotlib.pyplot as plt

# Lê a imagem colorida a partir do caminho informado.
def carregar_imagem(caminho_imagem): 
    imagem = cv2.imread(caminho_imagem)

    if imagem is None:
        raise FileNotFoundError(f"Não foi possível carregar a imagem: {caminho_imagem}")

    return imagem

# Converte a imagem colorida para escala de cinza.
def converter_para_cinza(imagem):
    imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    return imagem_cinza

# Exibe uma imagem usando matplotlib.
def mostrar_imagem(titulo, imagem, cmap=None):
    plt.figure(figsize=(8, 6))

    if cmap is not None:
        plt.imshow(imagem, cmap=cmap)
    else:
        # OpenCV lê em BGR, então convertemos para RGB para exibir corretamente no matplotlib.
        plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))

    plt.title(titulo)
    plt.axis("off")
    plt.show()

#  Exibe o histograma da imagem em escala de cinza.
def mostrar_histograma(imagem_cinza):
    plt.figure(figsize=(8, 5))
    plt.hist(imagem_cinza.ravel(), bins=256, range=[0, 256])
    plt.title("Histograma da Imagem em Escala de Cinza")
    plt.xlabel("Intensidade dos pixels")
    plt.ylabel("Quantidade de pixels")
    plt.show()

# Aplica segmentação por threshold automático de Otsu. Retorna o valor do threshold e a imagem binária.
def segmentar_otsu(imagem_cinza):
   
    valor_threshold, imagem_binaria = cv2.threshold(
        imagem_cinza,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return valor_threshold, imagem_binaria

# Aplica uma operação morfológica para melhorar a segmentação. Aqui foi usado opening para reduzir pequenos ruídos, eliminar pixels isolados e deixar os objetos mais limpos para detectar contornos.
def aplicar_morfologia(imagem_binaria):
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    imagem_morfologica = cv2.morphologyEx(imagem_binaria, cv2.MORPH_OPEN, kernel)

    return imagem_morfologica

# Detecta contornos na imagem processada, desenha contornos, bounding boxes e conta os objetos válidos. 
# Aqui também integramos o filtro de área mínima para ignorar pequenos ruídos (bônus).
def detectar_objetos(imagem_original, imagem_processada, area_minima):
    contornos, _ = cv2.findContours(
        imagem_processada,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    imagem_contornos = imagem_original.copy()
    imagem_bounding = imagem_original.copy()

    quantidade_objetos = 0

    for contorno in contornos:

        area = cv2.contourArea(contorno)

        if area >= area_minima:

            # Desenha os contorno
            cv2.drawContours(imagem_contornos, [contorno], -1, (255, 0, 0), 2)

            # Criar as bounding box
            x, y, w, h = cv2.boundingRect(contorno)

            cv2.rectangle(
                imagem_bounding,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )
 
            # Exibe as áreas
            cv2.putText(
                imagem_bounding,
                f"{int(area)} px",
                (x, y - 10),  
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                1
            )

            quantidade_objetos += 1

    return imagem_contornos, imagem_bounding, quantidade_objetos